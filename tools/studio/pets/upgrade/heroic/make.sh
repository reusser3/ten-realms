#!/bin/sh
# Puts the page of the heroic pets together: sh tools/studio/pets/upgrade/heroic/make.sh <folder>   (needs node, python with numpy, scikit-image and fast-simplification)
set -e; here=$(cd "$(dirname "$0")" && pwd); out=$1; mkdir -p "$out/vendor"; tmp=$(mktemp -d)
node "$here/../../table/make.js" "$tmp" >/dev/null; cp "$tmp/game.js" "$out/"; cp "$tmp/vendor/three.min.js" "$out/vendor/"; for p in snail griffin dragon toucan scorpion mammoth parrot rhino manta seahorse; do cp "$tmp/assets/pets/$p.bin" "$out/$p-now.bin"; done
cd "$here/.."; python3 griffin.py "$out" heroic; python3 dragon.py "$out"; for p in toucan snail scorpion beasts parrot manta seahorse; do python3 $p.py "$out"; done; cp heroic/index.html heroic/page.js ../../../../js/pet-moves/moves*.js "$out/"
