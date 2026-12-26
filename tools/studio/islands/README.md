# Abandoned resource islands (design, not in the game yet)

Ian, 26 December 2026: the resource islands get the same style as the ten realm islands, but look abandoned and a little spooky, not too much. Each must look unique: the Crystal island like crystal, the Timber island like a forest. Vines and moss, bare twisted trees, mist and dim light, broken fences and paths. No animals, no carts. One or two old work buildings per island. The Farm island has only wheat.

- Preview: https://claude.ai/artifact/12L77BMza8RKvqKQRDDfMd (private to Ian until he shares it). Not approved yet. The same page is in `page/`; open it through a local web server.
- `kit_wild.py`: shared pieces (bare trees, fences, path stones, ivy). `pieces.py`: the pieces of each island. `pack_wild.py`: makes `page/m`. Needs `fast-simplification`, like the rest of the studio: `python3 pack_wild.py`, or `python3 pack_wild.py farm` for one island.
- `page/islands.js`: colors, texts and where everything stands. `page/land.js`: the land. The outline and the eight gathering spots are the same as in `js/map.js`, for the five islands of the inner ring.
- `page/kit.js` is a copy of `js/island/kit.js`.
- Checked: every gathering spot can be reached on foot.
- For the game: the pieces need light versions. In the preview an island is about 200,000 to 790,000 triangles; a walk should stay around 600,000 in total. The five far islands do not have a design of their own yet.
