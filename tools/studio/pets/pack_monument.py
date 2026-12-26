"""Makes the pieces of the monuments (zoo9.py), the shared ones and the badges (zoo8.py) and the tough fish (zoo7.py) light enough for phones and packs them into assets/monument: python3 pack_monument.py
The same format as assets/critters (see pack_critters.py). One file for each realm, and `shared`."""
import os,json,base64,hashlib,sys,numpy as np,pet
from multiprocessing import Pool
import zoo7,zoo8,zoo9
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.environ.get('OUT') or os.path.join(HERE,'../../../assets/monument');os.makedirs(OUT,exist_ok=True)
FISH=dict(mushroom='glowgill',greek='marble',china='goldcarp',jungle='arapaima',desert='pharaoh',viking='pike',pirate='sword',volcano='laveel',sky='moonfish',sea='oarfish')   # the tough fish of every realm
SHARED=('scale','b_wood','b_stone','b_bronze','b_silver','b_gold','b_levi','crown')
def want(id):return 5200 if id.endswith('_base') else 3200 if id[:2]=='b_' else 2200
def make(x,k):
    pet.LIGHT=k;p=pet.Pet(0);x[5](p);d=p.build(**(dict(h=.021,keep=.18) if x[1].endswith('base') else dict(h=.0165,keep=.30)));C={'Eye':'#17120f','Shine':'#ffffff',**x[7]};d['slots']=d['pal'];d['pal']=[C.get(c,'#ff00ff') for c in d['pal']];return d
def light(a):
    mod,i=a;x=sys.modules[mod].PETS[i];lo,hi,best=.01,1.,None
    for _ in range(8):
        k=(lo*hi)**.5;d=make(x,k)
        if d['tris']>want(x[1]):hi=k
        else:lo=k;best=d
    best=best or make(x,.01);print(x[0],x[1],best['tris'],flush=True);return best
B=lambda s,t:np.frombuffer(base64.b64decode(s),t)
if __name__=='__main__':
    J=[('shared','zoo8',i) for i,x in enumerate(zoo8.PETS) if x[1] in SHARED]+[(x[0],'zoo9',i) for i,x in enumerate(zoo9.PETS)]+[(x[0],'zoo7',i) for i,x in enumerate(zoo7.PETS) if x[1] in FISH.values()]
    with Pool(2) as P:D=P.map(light,[(m,i) for _,m,i in J],1)
    R={};H=hashlib.md5()
    for (r,m,i),d in zip(J,D):
        x=sys.modules[m].PETS[i];r=R.setdefault(r,dict(blob=b'',list=[]));n=len(B(d['c'],np.uint8));raw=B(d['i'],'<u2').tobytes()+B(d['p'],'<i2').tobytes()+b''.join(B(d[c],np.uint8).tobytes() for c in 'ncbw');raw+=b'\0'*(-len(raw)%4)
        r['list'].append(dict(id='fish' if m=='zoo7' else x[1].split('_')[-1] if m=='zoo9' else x[1],name=x[2],q=d['q'],at=[len(r['blob']),n,d['tris']],pal=d['pal'],bones=d['bones'],size=d['size']));r['blob']+=raw
    for k,r in R.items():open(os.path.join(OUT,k+'.bin'),'wb').write(r['blob']);H.update(r['blob'])
    json.dump({'realms':[dict(id=k,list=r['list']) for k,r in R.items()],'v':H.hexdigest()[:8]},open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB')
