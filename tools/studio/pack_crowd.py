"""Packs the crowd of the Arena into assets/crowd: python3 tools/studio/pack_crowd.py   (from the main folder, needs numpy and gcc)
The people are the game's own characters from assets/beans, the animals are from assets/critters and assets/pets. Everything is only made much lighter here, in two versions:
sharp (close by) and light (far away). js/island/crowd.js dresses them and puts them on the stands. Run it again after one of those three folders changed."""
import json,os,ctypes,subprocess,tempfile,hashlib,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));A=os.path.join(HERE,'..','..','assets');OUT=os.path.join(A,'crowd');os.makedirs(OUT,exist_ok=True)
so=os.path.join(tempfile.mkdtemp(),'s.so');subprocess.check_call(['gcc','-O3','-shared','-fPIC','-o',so,os.path.join(HERE,'shrink_colors.c'),'-lm']);LIB=ctypes.CDLL(so);P=ctypes.c_void_p;LIB.shrink.argtypes=[P,ctypes.c_int,P,P,ctypes.c_int,P,ctypes.c_int]
IMPORTANT={'Eyes':14,'Shine':6,'Mouth':8,'Teeth':8,'Eye':14,'Hair':1.5}
#            sharp, light
SIZE=dict(body=(620,170),head=(110,40),face=(130,34),hair=(120,40),hands=(48,16),animal=(460,150))
def shrink(p,f,lab,wt,want):
    u,inv=np.unique(np.round(p,6),axis=0,return_inverse=True);inv=inv.ravel();f=inv[f];ok=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2]);f=f[ok];lab=lab[ok]
    v=np.ascontiguousarray(u,np.float64).copy();f=np.ascontiguousarray(f,np.int32).copy();l=np.ascontiguousarray(lab,np.int32).copy();w=np.ascontiguousarray(wt,np.float64);n=LIB.shrink(v.ctypes.data,len(v),f.ctypes.data,l.ctypes.data,len(f),w.ctypes.data,want);return v,f[:n],l[:n]
def piece(p,f,slot,bone,names,want):   # -> index, points, normals, slots, bones
    lab=slot[f];lab=np.where(lab[:,1]==lab[:,2],lab[:,1],lab[:,0]);v,F,l=shrink(p,f,lab,[IMPORTANT.get(n,1) for n in names],want)
    n=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);N=np.zeros_like(v);[np.add.at(N,F[:,k],n) for k in range(3)];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    key=F*256+l[:,None];K,inv=np.unique(key.ravel(),return_inverse=True);at=K//256;X=v[at];b=np.zeros(len(at),np.uint8)
    for i in range(0,len(at),256):b[i:i+256]=bone[((X[i:i+256,None]-p[None])**2).sum(2).argmin(1)]
    return inv.reshape(-1,3),X,N[at],K%256,b
blob=bytearray()
def add(p,f,slot,bone,names,kind,q=1.6):
    r=[]
    for want in SIZE[kind]:
        I,X,N,s,b=piece(p,f,slot,bone,names,want)
        if len(blob)%2:blob.append(0)
        r.append([len(blob),len(X),len(I)]);blob.extend(I.astype('<u2').tobytes()+np.round(X/q*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+s.astype('u1').tobytes()+b.tobytes())
    return r
def bean(file,at,v,t):   # a piece of a character, the way js/island/people.js reads it
    B=open(os.path.join(A,'beans',file+'.bin'),'rb').read();o1=at+t*6;o2=o1+v*6;o3=o2+v*3;g=lambda d,o,n:np.frombuffer(B,d,n,o);w=g('u1',o3+v,v);b=g('u1',o3+v*2,v)
    return g('<i2',o1,v*3).reshape(-1,3)/32767*1.6,g('<u2',at,t*3).reshape(-1,3).astype(int),g('u1',o3,v).astype(int),np.where(w>127,b,0).astype(np.uint8)
D=json.load(open(os.path.join(A,'beans','index.json')));S=D['shared'];shared=lambda d,k:dict(s=d['s'],m=add(*bean('shared-s',*d['l']),d['s'],k))
C=dict(head=shared(S['head'],'head'),hands=shared(S['hands'],'hands'),face={k:shared(d,'face') for k,d in S['face'].items()},hair={k:shared(d,'hair') for k,d in S['hair'].items()},under={k:shared(d,'hair') for k,d in S['under'].items()},realms=[])
def animal(dir,file,d,k):
    B=open(os.path.join(A,dir,file+'.bin'),'rb').read();at,n,t=d['at'];o1=at+t*6;o2=o1+n*6;g=lambda y,o,m:np.frombuffer(B,y,m,o);names=[('Eye' if c.lower() in('#17120f','#1a1410') else str(i)) for i,c in enumerate(d['pal'])]
    return dict(id=d['id'],pal=d['pal'],q=d['q'],size=[round(x,3) for x in d['size']],m=add(g('<i2',o1,n*3).reshape(-1,3)/32767*d['q'],g('<u2',at,t*3).reshape(-1,3).astype(int),g('u1',o2+n*3,n).astype(int),np.zeros(n,np.uint8),names,'animal',d['q']))
CR={r['id']:r['list'] for r in json.load(open(os.path.join(A,'critters','index.json')))['realms']};PE={f['realm']:f for f in json.load(open(os.path.join(A,'pets','index.json')))['files']}
for r in D['realms']:
    i=r['id'];fits=[dict(id=f['id'],hat=f['hat'],hands=f.get('hands',0),colors=f['colors'],s=f['s'],m=add(*bean(f'{i}-{f["id"]}-s',0,*f['l']),f['s'],'body')) for f in r['fits']]
    C['realms'].append(dict(id=i,fits=fits,animals=[animal('critters',i,d,0) for d in CR[i][:2]]+[animal('pets',PE[i]['id'],next(q for q in PE[i]['list'] if q['id']=='baby'),1)]));print(i,len(blob),flush=True)
C['v']=hashlib.md5(bytes(blob)).hexdigest()[:8];open(os.path.join(OUT,'crowd.bin'),'wb').write(blob);json.dump(C,open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'))
