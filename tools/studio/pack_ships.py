"""Packs the sculpted ships into assets/ships for the game. Run it after ships_*.py, in the folder that has beans/ship-*.json.
Every ship is packed twice: sharp (for the ship you sail) and light (for everyone else's and for the market).
A file holds: triangles uint16, points int16 (32767 = 1.6), then per point: normal int8 x3 and color slot."""
import os,sys,json,hashlib,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));SRC=sys.argv[1] if len(sys.argv)>1 else 'beans';OUT=os.path.join(HERE,'../../assets/ships');os.makedirs(OUT,exist_ok=True)
e={'__file__':os.path.abspath(__file__)};src=open(os.path.join(HERE,'pack.py')).read();exec(src[:src.index('class File')],e)   # read() and thin()
SHARP,LIGHT=34000,9000;H=hashlib.md5();R=[]
for f in os.listdir(OUT):os.remove(os.path.join(OUT,f))
def put(name,M):p,m,s,_,_,I=M;assert len(p)<65536;b=I.astype(np.uint16).tobytes()+p.astype(np.int16).tobytes()+m.tobytes()+s.tobytes();open(os.path.join(OUT,name+'.bin'),'wb').write(b);H.update(b);return [len(p),len(I)]
for r in e['REALMS']:
    L=[]
    for f in json.load(open(f'{SRC}/ship-{r}.json')):
        M=e['read'](f['mesh']);v=M[0]/32767*1.6*f['size'];low=v[(v[:,1]<.45*f['size'])];n=f"{r}-{f['id']}"
        L.append(dict(id=f['id'],name=f['name'],about=f['about'],stats=f['stats'],size=f['size'],helm=[round(q,3) for q in f['helm']],box=[round(float(q),3) for q in(v[:,0].min(),v[:,0].max(),np.percentile(abs(low[:,2]),93),abs(v[:,2]).max(),v[:,1].max())],colors=f['colors'],s=f['mesh']['slots'],b=put(n,e['thin'](M,SHARP)),l=put(n+'-s',e['thin'](M,LIGHT))))
    R.append(L);print(r,[(q['b'][1],q['l'][1],q['box']) for q in L],flush=True)
json.dump({'realms':R,'v':H.hexdigest()[:8]},open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB')
