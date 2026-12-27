"""Packs the pet houses (pethouses.py) into assets/homes, next to the other buildings. Run it after pack_homes.py and pack_market.py: python3 pack_pethouses.py <folder with beans/>
They become the building 'pet' of every realm. `spots` says where the pet stands in every level: x, y, z, turn, in the units of the house."""
import sys,json,hashlib,os
sys.argv=sys.argv[:1]+[sys.argv[1] if len(sys.argv)>1 else 'beans']
import pack_homes as P
J=json.load(open(P.OUT+'/index.json'))
for R in J['realms']:
    r=R['key'];f=json.load(open(f'{P.SRC}/build-pet-{r}.json'));L=[];low=P.File()
    for l,d in enumerate(f['meshes']):M=P.read(d);v=M[0]/32767*1.6;L.append(dict(s=d['slots'],b=P.one(f'{r}-pet{l+1}',P.gentle(M,(11000,14000,17000)[l])),l=low.put(P.light(M,2200)),h=round(float(v[:,1].max()),2),file=f'{r}-pet-s'))
    low.save(f'{r}-pet-s');R['build']['pet']=dict(name=f['name'],size=1,colors=f['colors'],m=L,spots=f['spots']);print(r,[(m['b'][2],m['l'][2],m['h']) for m in L])
J['v']=hashlib.md5((J['v']+P.H.hexdigest()).encode()).hexdigest()[:8];json.dump(J,open(P.OUT+'/index.json','w'),separators=(',',':'))
print(sum(os.path.getsize(P.OUT+'/'+f) for f in os.listdir(P.OUT) if '-pet' in f)//1024,'KB')
