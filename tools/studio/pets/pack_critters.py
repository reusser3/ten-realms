"""Makes the 30 critters of zoo5.py light enough for phones and packs them into assets/critters for the game: python3 pack_critters.py
The shape is made lighter before the colors are cut and the normals come from the full shape, so they keep looking the same.
One file for each realm. A critter holds: triangles uint16, points int16 (32767 = q), then per point: normal int8 x3, color, two bones, weight of the first one."""
import os,json,base64,hashlib,sys,numpy as np,pet
from zoo5 import PETS
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'../../../assets/critters');os.makedirs(OUT,exist_ok=True);TARGET=6000;MORE=dict(beetle=11000,shrimp=11000)   # thin stripes need more
def make(x,k):
    pet.LIGHT=k;p=pet.Pet(0);x[5](p);d=p.build(h=.0175);C={'Eye':'#17120f','Shine':'#ffffff',**x[7]};d['slots']=d['pal'];d['pal']=[C[c] for c in d['pal']];return d
def light(x):
    lo,hi,best=.01,1.,None
    for _ in range(9):
        k=(lo*hi)**.5;d=make(x,k)
        if d['tris']>MORE.get(x[1],TARGET):hi=k
        else:lo=k;best=d
    return best or make(x,.01)
if __name__=='__main__':
    R=[];H=hashlib.md5();full={};B=lambda s,t:np.frombuffer(base64.b64decode(s),t)
    for f in os.listdir(OUT):os.remove(os.path.join(OUT,f))
    for r in dict.fromkeys(x[0] for x in PETS):
        blob=b'';L=[]
        for x in PETS:
            if x[0]!=r:continue
            d=light(x);n=len(B(d['c'],np.uint8));b=d;raw=B(d['i'],'<u2').tobytes()+B(d['p'],'<i2').tobytes()+b''.join(B(d[c],np.uint8).tobytes() for c in 'ncbw');raw+=b'\0'*(-len(raw)%4)
            L.append(dict(id=x[1],name=x[2],food=x[4].split('.')[0].split(',')[0],gait=x[6],q=d['q'],at=[len(blob),n,d['tris']],pal=d['pal'],bones=d['bones'],size=d['size']));blob+=raw;print(r,x[1],d['tris'],'tris',flush=True)
            if len(sys.argv)>1:os.makedirs(sys.argv[1],exist_ok=True);json.dump(d,open(f'{sys.argv[1]}/{x[1]}.json','w'))
        open(os.path.join(OUT,r+'.bin'),'wb').write(blob);H.update(blob);R.append(dict(id=r,list=L))
    json.dump({'realms':R,'v':H.hexdigest()[:8]},open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB')
