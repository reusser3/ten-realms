#!/bin/sh
# Puts the page of the first pets with better movements together: sh tools/studio/pets/upgrade/original/make.sh <folder>   (needs only node)
set -e; here=$(cd "$(dirname "$0")" && pwd); out=$1; mkdir -p "$out/vendor"; tmp=$(mktemp -d)
node "$here/../../table/make.js" "$tmp" >/dev/null; cp "$tmp/game.js" "$out/"; cp "$tmp/vendor/three.min.js" "$out/vendor/"; for p in griffin dragon toucan; do cp "$tmp/assets/pets/$p.bin" "$out/$p-now.bin"; done
cp "$here/index.html" "$here/../heroic/page.js" "$here/../refit.js" "$here"/../../../../../js/pet-moves/moves*.js "$out/"
