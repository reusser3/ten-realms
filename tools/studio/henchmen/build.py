"""Sculpts henchmen: python3 build.py [ids, or realms, or nothing for all]. Writes assets/henchmen/<id>.bin and index.json.
A file holds: triangles uint16, points int16, normals int8, colors uint8 x3, bones uint8 x4, weights uint8 x4, shine uint8, glow uint8. The index has the bones, legs and eyes."""
import sys,os,json,time,importlib
import kit
R='mushroom greek china jungle desert viking pirate volcano sky sea'.split();HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'../../../assets/henchmen');os.makedirs(OUT,exist_ok=True)
for r in R:
    if os.path.exists(f'{HERE}/r_{r}.py'):importlib.import_module('r_'+r)
import r_long
f=OUT+'/index.json';I=json.load(open(f)) if os.path.exists(f) else {};want=sys.argv[1:]
for id,(realm,size,x,g) in kit.ALL.items():
    if want and id not in want and realm not in want:continue
    t=time.time()
    try:m=g()
    except Exception as e:import traceback;print('FAILED',id,traceback.format_exc()[-500:]);continue
    n=len(m.mesh[0])
    if n>17800:m.step*=(n/17000)**.5;m.build()
    I[id]=m.save(OUT,realm=realm,size=size,**x);print(f"{id:15}{I[id]['v']:6}{I[id]['t']:7} {time.time()-t:.1f}s  {I[id]['lo']} {I[id]['hi']}")
json.dump({k:I[k] for k in kit.ALL if k in I},open(f,'w'),separators=(',',':'));print(len(I),'henchmen,',sum(os.path.getsize(f'{OUT}/{k}.bin') for k in I)//1024,'KB')
