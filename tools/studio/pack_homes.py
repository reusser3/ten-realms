"""Packs the sculpted buildings, plants and rooms into assets/homes for the game. Run it after build_*.py, plants_*.py and rooms_*.py, in the folder that has beans/.
A piece holds: triangles uint16, points int16 (32767 = 1.6), then per point: normal int8 x3 and color slot. Several pieces can share a file, each starting at its own place.
Buildings: one sharp file for every level, and one file per realm with all light versions. Plants: a sharp and a light file per realm. Rooms: one file for every level.
A room also gets a small map of where you can stand (64 bits x 64 rows, .05 apart at half size), worked out from the furniture itself."""
import os,sys,json,base64,hashlib,importlib,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));SRC=sys.argv[1] if len(sys.argv)>1 else 'beans';OUT=os.path.join(HERE,'../../assets/homes');os.makedirs(OUT,exist_ok=True)
e={'__file__':os.path.abspath(__file__)};src=open(os.path.join(HERE,'pack.py')).read();exec(src[:src.index('class File')],e);read,thin=e['read'],e['thin']
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
SHARP=dict(hall=(16000,20000,24000),other=(11000,14000,17000));LIGHT=dict(hall=3600,other=2200);ROOM=34000;H=hashlib.md5()
def light(M,target,lo=.03):   # drops the smallest pieces until the rest can be thinned well
    p,m,s,w,b,I=M;n,c=connected_components(coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(len(p),len(p))),False);mn=np.full((n,3),1e9);mx=np.full((n,3),-1e9);np.minimum.at(mn,c,p.astype(float));np.maximum.at(mx,c,p.astype(float));d=np.sort(mx-mn,1);size=d[:,2]*d[:,1];cnt=np.bincount(c[I[:,0]],minlength=n);o=np.argsort(-size);k=np.cumsum(np.minimum(cnt[o],36));keep=np.zeros(n,bool);keep[o[k<=target*.8]]=True;keep[o[0]]=True
    v=keep[c];ix=np.cumsum(v)-1;J=ix[I[v[I[:,0]]]];return thin([p[v],m[v],s[v],w[v],b[v],J],target)
def gentle(M,target):   # flat pieces, such as rugs, keep their exact shape. Only the round ones are thinned
    p,m,s,w,b,I=M
    if len(I)<=target:return M
    n,c=connected_components(coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(len(p),len(p))),False);mn=np.full((n,3),1e9);mx=np.full((n,3),-1e9);np.minimum.at(mn,c,p.astype(float));np.maximum.at(mx,c,p.astype(float));flat=((mx-mn).min(1)<90)[c];O=[]
    for k in(flat,~flat):ix=np.cumsum(k)-1;J=ix[I[k[I[:,0]]]];O.append([p[k],m[k],s[k],w[k],b[k],J])
    if not len(O[0][5]):return thin(M,target)
    A=O[0];B=thin(O[1],max(2000,target-len(A[5])));return [np.concatenate([x,y]) for x,y in zip(A[:5],B[:5])]+[np.concatenate([A[5],B[5]+len(A[0])])]
class File:
    def __init__(s):s.b=b''
    def put(s,M):p,m,sl,_,_,I=M;assert len(p)<65536;s.b+=b'\0'*(-len(s.b)%4);at=len(s.b);s.b+=I.astype(np.uint16).tobytes()+p.astype(np.int16).tobytes()+m.tobytes()+sl.tobytes();return [at,len(p),len(I)]
    def save(s,name):open(os.path.join(OUT,name+'.bin'),'wb').write(s.b);H.update(s.b)
def one(name,M):f=File();r=f.put(M);f.save(name);return r
def floor_map(M):   # 1 = something stands here
    p,_,_,_,_,I=M;P=p/32767*1.6;A,B,C=P[I[:,0]],P[I[:,1]],P[I[:,2]];L=np.maximum(np.linalg.norm(B-A,axis=1),np.linalg.norm(C-A,axis=1));g=np.zeros((64,64),bool)
    for n in(1,2,4,8,16,32,64):
        k=(L<=.025*n)&(L>.0125*n if n>1 else True)
        if not k.any():continue
        for i in range(n+1):
            for j in range(n+1-i):
                q=A[k]*(1-(i+j)/n)+B[k]*(i/n)+C[k]*(j/n);q=q[(q[:,1]>.040)&(q[:,1]<.36)]
                x=np.floor(q[:,0]/.05+32).astype(int);z=np.floor(q[:,2]/.05+32).astype(int);o=(x>=0)&(x<64)&(z>=0)&(z<64);g[z[o],x[o]]=True
    return base64.b64encode(np.packbits(g,axis=1,bitorder='little').tobytes()).decode()
def lamp(r):   # the lamp of a realm, to stand along the paths
    m=importlib.import_module('rooms_'+r);import bean;bean.LIMIT=3000;b=m.Bag();m.R['light'](b,0,0);d=b.save();return dict(id='lamp',mesh=d,size=1.25,colors={k:v for k,v in m.N.items() if k in d['slots']})
def chest():   # a small treasure chest, hidden on every island
    m=importlib.import_module('rooms_mushroom');import bean;bean.LIMIT=3000;b=m.Bag();m.chest2(b,0,0,1);d=b.save();return d
if __name__=='__main__':
    for f in os.listdir(OUT):os.remove(os.path.join(OUT,f))
    R=[]
    for r in e['REALMS']:
        B,low={},File()
        for f in json.load(open(f'{SRC}/build-{r}.json')):
            if f['id']=='plants':continue
            k=f['id'];q='hall' if k=='hall' else 'other';L=[]
            for l,d in enumerate(f['meshes']):M=read(d);v=M[0]/32767*1.6*f['size'];L.append(dict(s=d['slots'],b=one(f'{r}-{k}{l+1}',gentle(M,SHARP[q][l])),l=low.put(light(M,LIGHT[q])),h=round(float(v[:,1].max()),2)))
            B[k]=dict(name=f['name'],size=f['size'],colors=f['colors'],m=L)
        low.save(r+'-s');hi,lo,P=File(),File(),[]
        for f in json.load(open(f'{SRC}/plants-{r}.json'))+[lamp(r)]:
            M=read(f['mesh']);big=f['size']>1.8;P.append(dict(id=f['id'],size=f['size'],where=f.get('where'),block=f.get('block',.06),lo=f.get('lo',1),hi=f.get('hi',1),colors=f['colors'],s=f['mesh']['slots'],b=hi.put(thin(M,5000 if big else 2400)),l=lo.put(light(M,700 if big else 260))))
        hi.save(r+'-plants');lo.save(r+'-plants-s');Q={}
        for f in json.load(open(f'{SRC}/room-{r}.json')):
            L=[]
            for l,d in enumerate(f['meshes']):M=read(d);L.append(dict(s=d['slots'],b=one(f"{r}-in-{f['id']}{l+1}",gentle(M,ROOM)),g=floor_map(M)))
            q=f['plan'];sh=importlib.import_module('rooms_'+r).SHAPE[f['id']];Q[f['id']]=dict(gable=sh.get('gable',0),colors=f['colors'],m=L,o=[c for p in q['outline'] for c in p],cut=q['cut'],**{k:q[k] for k in('throne','bed','closet','stands') if k in q})
        R.append(dict(key=r,build=B,plants=P,rooms=Q));print(r,[(k,[(m['b'][2],m['l'][2],m['h']) for m in v['m']]) for k,v in B.items()],[(p['id'],p['b'][2],p['l'][2]) for p in P],[(k,[m['b'][2] for m in v['m']]) for k,v in Q.items()],flush=True)
    d=chest();shared=dict(chest=dict(s=d['slots'],size=1.5,colors=dict(Wood='#8a5a34',Gold='#f2c04a',Teal='#4fd0c0'),b=one('chest',thin(read(d),2000))))
    json.dump(dict(realms=R,shared=shared,v=H.hexdigest()[:8]),open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB, index',os.path.getsize(os.path.join(OUT,'index.json'))//1024,'KB',[(f,os.path.getsize(os.path.join(OUT,f))//1024) for f in sorted(os.listdir(OUT)) if f.startswith('sky')])
