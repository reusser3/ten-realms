"""Packs the sculpted characters into assets/beans for the game. Run it after realm_*.py, in the folder that has beans/*.json.
Every piece is packed twice: sharp (for your own character) and light (for everyone else and for the market stands).
A file holds: triangles uint16, points int16 (32767 = 1.6), then per point: normal int8 x3, color slot, bend weight, bone."""
import json,base64,sys,os,re,hashlib,numpy as np,fast_simplification as fs
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
SRC=sys.argv[1] if len(sys.argv)>1 else 'beans';HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'../../assets/beans');os.makedirs(OUT,exist_ok=True)
REALMS=['mushroom','greek','china','jungle','desert','viking','pirate','volcano','sky','sea'];LIGHT=11000
A=lambda s,t:np.frombuffer(base64.b64decode(s),t)
def read(d):return A(d['p'],np.int16).reshape(-1,3),A(d['m'],np.int8).reshape(-1,3),A(d['s'],np.uint8),A(d['w'],np.uint8),A(d['b'],np.uint8),A(d['i'],np.uint16).reshape(-1,3).astype(int)
def thin(M,target):
    p,m,s,w,b,I=M
    if len(I)<=target:return M
    # weld is not needed: every piece is closed on its own. Big pieces give up more than small ones.
    n,c=connected_components(coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(len(p),len(p))),False);cnt=np.bincount(c[I[:,0]],minlength=n).astype(float)
    lo,hi=0.,1.
    keep=lambda k:np.minimum(cnt,np.maximum(np.minimum(cnt,36),cnt**.86*k*4))
    for _ in range(30):
        k=(lo+hi)/2
        if keep(k).sum()>target:hi=k
        else:lo=k
    K=keep(lo);P,N,S,W,B,J=[],[],[],[],[],[];t=0;order=np.argsort(c,kind='stable');st=np.r_[0,np.cumsum(np.bincount(c,minlength=n))];io=np.argsort(c[I[:,0]],kind='stable');it=np.r_[0,np.cumsum(cnt.astype(int))];pos=np.empty(len(p),int);pos[order]=np.arange(len(p))
    for q in range(n):
        v=order[st[q]:st[q+1]];f=pos[I[io[it[q]:it[q+1]]]]-st[q]
        if not len(f):continue
        if K[q]<len(f)*.97:
            v2,f2=fs.simplify((p[v]/32767).astype(np.float32),f.astype(np.int32),1-K[q]/len(f),agg=4)
            v2=v2.astype(float)*32767
            if len(f2)<4:v2,f2=p[v].astype(float),f
            d,j=cKDTree(p[v].astype(float)).query(v2,min(3,len(v)));j=np.atleast_2d(j);nn=m[v][j].astype(float).sum(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
            G=np.cross(v2[f2[:,1]]-v2[f2[:,0]],v2[f2[:,2]]-v2[f2[:,0]]);f2=f2[:,::-1] if (G*nn[f2[:,0]]).sum()<0 else f2
            P.append(np.round(v2).astype(np.int16));N.append((nn*127).astype(np.int8));S.append(s[v][j[:,0]]);W.append(w[v][j].mean(1).astype(np.uint8));B.append(b[v][j[:,0]]);J.append(f2+t);t+=len(v2)
        else:P.append(p[v]);N.append(m[v]);S.append(s[v]);W.append(w[v]);B.append(b[v]);J.append(f+t);t+=len(v)
    return [np.concatenate(x) for x in(P,N,S,W,B,J)]
class File:
    def __init__(s):s.b=b''
    def put(s,M):
        p,m,sl,w,b,I=M;assert len(p)<65536;s.b+=b'\0'*(-len(s.b)%4);at=len(s.b);s.b+=I.astype(np.uint16).tobytes()+p.astype(np.int16).tobytes()+m.tobytes()+sl.tobytes()+w.tobytes()+b.tobytes();return [at,len(p),len(I)]
    def save(s,name):open(os.path.join(OUT,name),'wb').write(s.b);return hashlib.md5(s.b).hexdigest()
def one(name,M):f=File();r=f.put(M);H.update(f.save(name).encode());return r[1:]     # a file with a single piece
H=hashlib.md5();index={'realms':[]};sh=json.load(open(f'{SRC}/shared.json'));low=File();S={}
for f in os.listdir(OUT):os.remove(os.path.join(OUT,f))
LOW={'head':900,'hands':900,'hair':1500,'under':900,'face':900}
def share(k,n,d):M=read(d);return {'s':d['slots'],'f':f'{k}-{n}'.lower().replace(' ','-') if n else k,'b':one((f'{k}-{n}'.lower().replace(' ','-') if n else k)+'.bin',M),'l':low.put(thin(M,LOW[k]))}
for k in('head','hands'):S[k]=share(k,'',sh[k])
for k in('hair','under','face'):S[k]={n:share(k,n,d) for n,d in sh[k].items()}
index['shared']=S;H.update(low.save('shared-s.bin').encode())
for r in REALMS:
    L=[]
    for f in json.load(open(f'{SRC}/{r}.json')):M=read(f['mesh']);L.append(dict(id=f['id'],name=f['name'],cost=f['cost'],hat=f['hat'],hands=f['hands'],colors=f['colors'],s=f['mesh']['slots'],b=one(f"{r}-{f['id']}.bin",M),l=one(f"{r}-{f['id']}-s.bin",thin(M,LIGHT))))
    index['realms'].append({'id':r,'fits':L});print(r,[(f['b'][1],f['l'][1]) for f in L])
# Names of the parts that can change color, shared with the studio page
P=re.search(r'const PART=\{(.*?)\}',open(os.path.join(HERE,'realms.html')).read()).group(1);index['parts']=dict(re.findall(r"(\w+):'([^']*)'",P));index['v']=H.hexdigest()[:8]
json.dump(index,open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'))
print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB in all, index',os.path.getsize(os.path.join(OUT,'index.json'))//1024,'KB')
