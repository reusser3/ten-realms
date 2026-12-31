#!/bin/sh
# build.sh <folder with Ian's built heroic pets> <new folder for the page>
# Puts the page together: its own files, the game's models it shows, and Ian's pets (read only, from the branch pets-upgrade).
set -e
H=$(cd "$(dirname "$0")" && pwd); G=$H/../../../assets; P=$1; S=$2; O=$S/g; mkdir -p "$O"; rm -f "$O"/*.bin
cp "$H"/page/* "$S"/; cp "$P"/moves*.js "$S"/; cp "$H/../../../vendor/three.min.js" "$S/three.min.js"
for n in snail griffin dragon toucan scorpion mammoth parrot rhino manta seahorse; do cp "$P/$n.bin" "$O/pet-$n.bin"; done; cp "$P/pets.json" "$O/"
for t in homes ships critters beans weapons; do cp "$G/$t/index.json" "$O/$t.json"; done
cp "$H/arena.json" "$O/"
python3 - "$G" "$O" <<'P'
import json,sys,shutil
G,O=sys.argv[1:];K='mushroom greek china jungle desert viking pirate volcano sky sea'.split();J=lambda t:json.load(open(f'{G}/{t}/index.json'));cp=lambda a,b:shutil.copy(f'{G}/{a}.bin',f'{O}/{b}.bin')
s=J('ships')['realms'];b=J('beans');w=J('weapons')['realms']
for r,k in enumerate(K):
    for n in ('hall3','market3','plants'):cp(f'homes/{k}-{n}',f'{k}-{n}')
    for n in ('hall','work','yard'):cp(f'homes/{k}-in-{n}3',f'{k}-in-{n}3')
    for i in (0,4):cp(f"ships/{k}-{s[r][i]['id']}",f"ship-{k}-{s[r][i]['id']}")
    cp(f'critters/{k}',f'critter-{k}')
    q=b['realms'][r]
    for f in q['fits']:cp(f"beans/{q['id']}-{f['id']}",f"bean-{q['id']}-{f['id']}")
    for i in (0,4,9):cp(f"weapons/{w[r]['id']}-{w[r]['list'][i]['id']}",f"weapon-{w[r]['id']}-{w[r]['list'][i]['id']}")
S=b['shared']
for n in ['head','hands']+[v['f'] for t in ('face','hair','under') for v in S[t].values()]:cp(f'beans/{n}',f'bean-{n}')
P
cp "$H/arena.bin" "$O/" # the Arena as it stands in the game, taken out of the running game
# one file for each realm, so the page has few files
python3 - "$O" <<'P'
import os,sys,json,glob
O=sys.argv[1];K='mushroom greek china jungle desert viking pirate volcano sky sea'.split();N='snail griffin dragon toucan scorpion mammoth parrot rhino manta seahorse'.split();P={};I={}
for f in sorted(glob.glob(O+'/*.bin')):
    n=os.path.basename(f);w=n[:-4].split('-');k='arena' if n=='arena.bin' else next((k for k,p in zip(K,N) if k in w or w[0]=='pet' and w[1]==p),'shared');k+='-in' if '-in-' in n else '-fits' if w[0]=='bean' and k!='shared' and w[-1]!='starter' else '';b=open(f,'rb').read();a=P.setdefault(k,bytearray());I[n]=[k+'.bin',len(a),len(b)];a+=b;os.remove(f)
for k,b in P.items():open(f'{O}/{k}.bin','wb').write(b)
json.dump(I,open(O+'/packs.json','w'),separators=(',',':'))
P
du -sh "$S"; find "$S" -type f | wc -l
