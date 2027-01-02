#!/bin/sh
# Puts the page together: sh tools/studio/pets/upgrade/page/make.sh <folder>   (needs node, python with numpy, scikit-image and fast-simplification)
set -e; here=$(cd "$(dirname "$0")" && pwd); out=$1; mkdir -p "$out/vendor"; tmp=$(mktemp -d)
node "$here/../../table/make.js" "$tmp" >/dev/null; cp "$tmp/game.js" "$out/"; cp "$tmp/assets/pets/griffin.bin" "$out/griffin-now.bin"; cp "$tmp/vendor/three.min.js" "$out/vendor/"
(cd "$here/.." && python3 griffin.py "$out"); cp "$here/index.html" "$here/page.js" "$here/../../../../../js/pet-moves/moves.js" "$out/"
