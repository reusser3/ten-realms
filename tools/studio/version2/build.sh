#!/bin/sh
# build.sh <folder with Ian's built heroic pets> <new folder for the page>
# Puts the page together: its own files, the game's models it shows, and Ian's pets (read only, from the branch pets-upgrade).
set -e
H=$(cd "$(dirname "$0")" && pwd); G=$H/../../../assets; P=$1; S=$2; O=$S/g; mkdir -p "$O"
cp "$H"/page/* "$S"/; cp "$P"/moves*.js "$S"/; cp "$H/../../../vendor/three.min.js" "$S/three.min.js"
for n in snail griffin dragon toucan scorpion mammoth parrot rhino manta seahorse; do cp "$P/$n.bin" "$O/pet-$n.bin"; done; cp "$P/pets.json" "$O/"
for t in homes ships critters beans weapons; do cp "$G/$t/index.json" "$O/$t.json"; done
python3 - "$G" "$O" <<'P'
import json,sys,shutil
G,O=sys.argv[1:];K='mushroom greek china jungle desert viking pirate volcano sky sea'.split();J=lambda t:json.load(open(f'{G}/{t}/index.json'));cp=lambda a,b:shutil.copy(f'{G}/{a}.bin',f'{O}/{b}.bin')
s=J('ships')['realms'];b=J('beans');w=J('weapons')['realms']
for r,k in enumerate(K):
    for n in ('hall3','market3','plants'):cp(f'homes/{k}-{n}',f'{k}-{n}')
    for i in (0,4):cp(f"ships/{k}-{s[r][i]['id']}",f"ship-{k}-{s[r][i]['id']}")
    cp(f'critters/{k}',f'critter-{k}')
    q=b['realms'][r];cp(f"beans/{q['id']}-starter",f"bean-{q['id']}-starter")
    for i in (0,4,9):cp(f"weapons/{w[r]['id']}-{w[r]['list'][i]['id']}",f"weapon-{w[r]['id']}-{w[r]['list'][i]['id']}")
S=b['shared']
for n in ['head','hands']+[v['f'] for t in ('face','hair','under') for v in S[t].values()]:cp(f'beans/{n}',f'bean-{n}')
P
du -sh "$S"; find "$S" -type f | wc -l
