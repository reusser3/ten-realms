"""Packs the six shops (fish market, butcher shop, bakery, port, garden, decor shop) with their rooms and shopkeepers into assets/homes, next to the other buildings.
Run it after pack_homes.py, pack_market.py and pack_pethouses.py, in the folder that has beans/ with shops-<realm>.json and shoprooms-<realm>.json:
    python3 pack_gameshops.py <realm>     packs one realm (they can run at the same time) and leaves its part of the index in beans/gameshops-<realm>.json
    python3 pack_gameshops.py index       puts all parts in assets/homes/index.json
The sharp files are written as differences and zipped (see squeeze), about a third of the size. The game knows them by `z`. The light version of a shop is an ordinary file."""
import sys,os,json,gzip,hashlib,subprocess,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));what=sys.argv[1];sys.argv=sys.argv[:1]+['beans']
import pack_homes as P
IDS=('fish','butcher','bakery','garden','decor','port');SHARP=(11000,14000,17000);ROOM=30000
def squeeze(name,M):
    p,m,k,_,_,I=M;o=np.lexsort((p[:,2],p[:,1]//512,p[:,0]//512,k));inv=np.empty(len(o),int);inv[o]=np.arange(len(o));p,m,k,I=p[o].astype(np.int16),m[o].astype(np.int8),k[o].astype(np.uint8),inv[I]
    r=np.argmin(I,1);I=np.stack([I[np.arange(len(I)),(r+j)%3] for j in range(3)],1);I=I[np.argsort(I[:,0],kind='stable')]
    q=(np.stack([np.diff(I[:,0],prepend=0),I[:,1]-I[:,0],I[:,2]-I[:,0]],1)&0xffff).astype(np.uint16);d=(np.diff(p.astype(np.int32),axis=0,prepend=np.zeros((1,3),np.int32))&0xffff).astype(np.uint16);e=(np.diff(m.astype(np.int16),axis=0,prepend=np.zeros((1,3),np.int16))&0xff).astype(np.uint8)
    by=lambda a:np.concatenate([(a&255).astype(np.uint8).T.ravel(),(a>>8).astype(np.uint8).T.ravel()]).tobytes()
    open(os.path.join(P.OUT,name+'.bin'),'wb').write(gzip.compress(by(q)+by(d)+e.T.tobytes()+k.tobytes(),9,mtime=0));return [0,len(p),len(I)]
def keeper(realm,k,room):   # the port has the ships of the realm in the hands of the preview; in the game they are real ships, so there only the man himself
    if k!='port':return P.read(room['crew'][0]),room['crew'][0]['slots'],room['crewc'][0]
    f=f'beans/portman-{realm}.json'
    if not os.path.exists(f):subprocess.run([sys.executable,'-c',f"import sys,json;sys.argv=['x','{realm}'];import shoprooms as S;b,who=S.MAKE['port'](1);cm,cc=S.crew([('{realm}',f,'Bald' if f!='starter' else 'Quiff',face,S.SK[0],S.SK[1],x,0,z,t,.31) for x,z,t,f,face in who]);json.dump([cm,cc],open('{f}','w'))"],check=True)
    cm,cc=json.load(open(f));return P.read(cm),cm['slots'],cc
def join(A,B,n):return [np.concatenate([A[0],B[0]]),np.concatenate([A[1],B[1]]),np.concatenate([A[2],B[2]+n]),np.concatenate([A[3],B[3]]),np.concatenate([A[4],B[4]]),np.concatenate([A[5],B[5]+len(A[0])])]
def realm(r):
    B={b['id']:b for b in json.load(open(f'beans/shops-{r}.json'))};Q={q['id']:q for q in json.load(open(f'beans/shoprooms-{r}.json'))};low=P.File();out=dict(build={},rooms={})
    for k in IDS:
        b,q=B[k],Q[k];L=[];N=[];W,ws,wc=keeper(r,k,q)
        for l,d in enumerate(b['meshes']):M=P.read(d);h=round(float((M[0][:,1]/32767*1.6).max()),2);L.append(dict(s=d['slots'],z=1,b=squeeze(f'{r}-{k}{l+1}',P.gentle(M,SHARP[l])),l=low.put(P.light(M,2200)),h=h,file=f'{r}-shops-s'))
        for l,d in enumerate(q['meshes']):M=P.gentle(P.read(d),ROOM);X=join(M,W,len(d['slots']));assert len(X[0])<65536 and len(d['slots'])+len(ws)<256;N.append(dict(s=d['slots']+['_'+s for s in ws],z=1,b=squeeze(f'{r}-in-{k}{l+1}',X),g=P.floor_map(X)))
        out['build'][k]=dict(name=b['name'],size=1,colors=b['colors'],m=L);out['rooms'][k]=dict(gable=0,colors={**q['colors'],**{'_'+s:c for s,c in wc.items()}},m=N,o=[c for p in q['plan']['outline'] for c in p],cut=q['plan']['cut']);print(r,k,[m['b'][2] for m in L],[m['b'][2] for m in N],flush=True)
    low.save(f'{r}-shops-s');json.dump(out,open(f'beans/gameshops-{r}.json','w'))
def index():
    f=P.OUT+'/index.json';J=json.load(open(f));h=hashlib.md5()
    for R in J['realms']:
        o=json.load(open(f"beans/gameshops-{R['key']}.json"));R['build'].update(o['build']);R['rooms'].update(o['rooms'])
        for n in sorted(os.listdir(P.OUT)):
            if n.startswith(R['key']) and any(f'-{k}' in n for k in IDS+('shops',)):h.update(open(P.OUT+'/'+n,'rb').read())
    J['v']=hashlib.md5((J['v'].split('.')[0]+h.hexdigest()).encode()).hexdigest()[:8];json.dump(J,open(f,'w'),separators=(',',':'))
index() if what=='index' else realm(what)
