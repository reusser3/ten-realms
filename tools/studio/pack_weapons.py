"""Packs the sculpted weapons into assets/weapons for the game. Run it after weapons_*.py, in the folder that has beans/weapon-*.json.
Every weapon is packed twice: sharp (the one you hold, a file of its own) and light (racks and other players, one file for each realm).
A piece holds: triangles uint16, points int16 (32767 = 1.6), then per point: normal int8 x3 and color slot. Slots that start with ~ are a loose arrow."""
import os,sys,json,hashlib,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));SRC=sys.argv[1] if len(sys.argv)>1 else 'beans';OUT=os.path.join(HERE,'../../assets/weapons');os.makedirs(OUT,exist_ok=True)
e={'__file__':os.path.abspath(__file__)};src=open(os.path.join(HERE,'pack.py')).read();exec(src[:src.index('class File')],e)   # read() and thin()
SHARP,LIGHT=9000,2400;H=hashlib.md5();R=[]
for f in os.listdir(OUT):os.remove(os.path.join(OUT,f))
def raw(M):
    p,m,s,_,_,I=M;assert len(p)<65536;b=I.astype(np.uint16).tobytes()+p.astype(np.int16).tobytes()+m.tobytes()+s.tobytes();b+=b'\0'*(-len(b)%4);return b,[len(p),len(I)]
for r in e['REALMS']:
    L=[];low=b''
    for f in json.load(open(f'{SRC}/weapon-{r}.json')):
        M=e['read'](f['mesh']);b,n=raw(e['thin'](M,SHARP));open(os.path.join(OUT,f"{r}-{f['id']}.bin"),'wb').write(b);H.update(b);c,k=raw(e['thin'](M,LIGHT))
        q=dict(id=f['id'],name=f['name'],about=f['about'],far=int(f['weapon']=='far'),tier=f['cost'],stats=f['stats'],hold=f['hold'],size=f['size'],mid=f['mid'],big=f['big'],colors=f['colors'],s=f['mesh']['slots'],b=[0,*n],l=[len(low),*k])
        if f.get('shot'):q['shot']=f['shot']
        L.append(q);low+=c
    open(os.path.join(OUT,r+'-s.bin'),'wb').write(low);H.update(low);R.append(dict(id=r,list=L));print(r,[(q['b'][2],q['l'][2]) for q in L],len(low)//1024,'KB light',flush=True)
json.dump({'realms':R,'v':H.hexdigest()[:8]},open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB')
