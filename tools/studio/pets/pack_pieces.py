"""Makes models of zoo*.py light enough for phones and packs them for the game: python3 pack_pieces.py adventure|fish
Same format as assets/critters (see pack_critters.py), read in the game by js/pieces.js. `adventure`: the quest board, chests, wrecks and loot. `fish`: the 30 fish, one file for each realm."""
import os,json,base64,hashlib,sys,importlib,numpy as np,pet
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));GAME=os.environ.get('GAME') or os.path.join(HERE,'../../..')
WANT=dict(q_board=3600,w_merchant=9000,w_dragon=9000,w_ghost=9000,p_coins=900,p_gem=900,s_kelp=900,s_coral=1400,s_rock=700,c2_b=1500,c2_l=1500,c3_b=1500,c3_l=1500,gr_cup=1200,se_light=1800)
def make(x,k):
    pet.LIGHT=k;p=pet.Pet(0);x[5](p);d=p.build(**(dict(h=.021,keep=.18) if x[1][:2]=='w_' else dict(h=.0165,keep=.30)));C={'Eye':'#17120f','Shine':'#ffffff',**x[7]};d['slots']=d['pal'];d['pal']=[C.get(c,'#ff00ff') for c in d['pal']];return d
def light(a):
    mod,i,t=a;x=importlib.import_module(mod).PETS[i];lo,hi,best=.01,1.,None
    for _ in range(8):
        k=(lo*hi)**.5;d=make(x,k)
        if d['tris']>t:hi=k
        else:lo=k;best=d
    best=best or make(x,.01);print(x[1],best['tris'],best['size'],[b[0] for b in best['bones']],flush=True);return best
B=lambda s,t:np.frombuffer(base64.b64decode(s),t)
if __name__=='__main__':
    kind=sys.argv[1];J=[]
    if kind=='fish':
        import zoo7;J=[(x[0],'zoo7',i,1800) for i,x in enumerate(zoo7.PETS)]
    else:
        for mod in('zoo9','zoo10'):
            for i,x in enumerate(importlib.import_module(mod).PETS):
                if x[1] in WANT:J.append(('wrecks' if x[1][:2]=='w_' else 'things',mod,i,WANT[x[1]]))
    OUT=os.path.join(GAME,'assets',kind);os.makedirs(OUT,exist_ok=True)
    with Pool(2) as P:D=P.map(light,[j[1:] for j in J],1)
    R={};H=hashlib.md5()
    for (r,m,i,_),d in zip(J,D):
        x=importlib.import_module(m).PETS[i];r=R.setdefault(r,dict(blob=b'',list=[]));n=len(B(d['c'],np.uint8));raw=B(d['i'],'<u2').tobytes()+B(d['p'],'<i2').tobytes()+b''.join(B(d[c],np.uint8).tobytes() for c in 'ncbw');raw+=b'\0'*(-len(raw)%4)
        r['list'].append(dict(id=x[1],name=x[2],how=x[3],where=x[4],q=d['q'],at=[len(r['blob']),n,d['tris']],pal=d['pal'],slots=d['slots'],bones=d['bones'],size=d['size']));r['blob']+=raw
    for k,r in R.items():open(os.path.join(OUT,k+'.bin'),'wb').write(r['blob']);H.update(r['blob'])
    json.dump({'files':[dict(id=k,list=r['list']) for k,r in R.items()],'v':H.hexdigest()[:8]},open(os.path.join(OUT,'index.json'),'w'),separators=(',',':'));print(sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'KB')
