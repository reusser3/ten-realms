"""python3 riders.py -> page/data/rider-*.json: the starter character of every realm, for sitting on a pet.
First run bean.py and all realm_*.py in tools/studio, which write the beans/ folder."""
import json,os
os.makedirs('page/data',exist_ok=True);B='../beans/'
s=json.load(open(B+'shared.json'));w=lambda n,o:json.dump(o,open(f'page/data/rider-{n}.json','w'),separators=(',',':'))
w('shared',dict(head=s['head'],hands=s['hands'],face=s['face']['Smirk'],hair=s['hair']['Quiff'],under=s['under'].get('Quiff')))
for r in 'mushroom greek china jungle desert viking pirate volcano sky sea'.split():
    f=json.load(open(B+r+'.json'))[0];w(r,{k:f[k] for k in('mesh','colors','hat','hands')})
