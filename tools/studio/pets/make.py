"""python3 make.py zoo1,zoo2,zoo3,zoo4,zoo5,zoo7,zoo8 [name ...] -> page/data/<pet>.json, each with the full grown pet and the baby. All 30 take a few seconds."""
import sys,json,importlib,os,time
from multiprocessing import Pool
from pet import Pet
TEEN='snail griffin dragon toucan scorpion mammoth parrot rhino manta seahorse'.split()   # the pets that Ethan picked
def one(a):
    mod,i,b=a;r,id,n,about,trick,f,gait,col=importlib.import_module(mod).PETS[i];t=time.time();p=Pet(b)
    if b=='egg':
        from zoo6 import EGGS,NEST;p=Pet(0);f=EGGS[id];col={**col,**dict(zip(('Nest','Nest2'),NEST[id].split()))}
    try:
        f(p)
        if b==.5 and p.scale==1:q=Pet(1);f(q);p.scale=(1+q.scale)/2
        d=p.build(**(dict(h=.021,keep=.18) if (id.endswith('base') or id[:2]=='w_') else dict(h=.0165,keep=.30) if mod in('zoo9','zoo10') else dict(h=.0165 if b==1 else .0175)))
    except Exception as e:
        import traceback;traceback.print_exc();return r,id,b,None
    C={'Eye':'#17120f','Shine':'#ffffff',**col};miss=[c for c in d['pal'] if c not in C]
    if miss:print('NO COLOR',id,miss)
    d['slots']=d['pal'];d['pal']=[C.get(c,'#ff00ff') for c in d['pal']];print(id,b,d['tris'],'tris',d['size'],'seat',d['seat'],round(time.time()-t,1),'s',flush=True);return r,id,b,d
if __name__=='__main__':
    os.makedirs('page/data',exist_ok=True)
    want=sys.argv[2:];J=[]
    for mod in sys.argv[1].split(','):
        for i,x in enumerate(importlib.import_module(mod).PETS):
            if not want or x[1] in want:J+=[(mod,i,0)] if mod in('zoo5','zoo7','zoo8','zoo9','zoo10') else [(mod,i,0),(mod,i,1)]+[(mod,i,.5),(mod,i,'egg')]*(x[1] in TEEN)
    with Pool(2) as P:R=P.map(one,J,1)
    for mod in sys.argv[1].split(','):
        for x in importlib.import_module(mod).PETS:
            g={b:d for r,id,b,d in R if id==x[1] and d}
            if len(g)>(mod not in('zoo5','zoo7','zoo8','zoo9','zoo10')):json.dump(dict(**({'teen':g[.5],'egg':g['egg']} if .5 in g else {}),realm=x[0],id=x[1],name=x[2],about=x[3],trick=x[4],gait=x[6],grown=g[0],**({'baby':g[1]} if 1 in g else {})),open(f'page/data/{x[1]}.json','w'),separators=(',',':'))
