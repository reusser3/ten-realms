# Studio
Where Ethan checks how things look before they go into the game.
- `realms.html`: the page he uses now, one realm at a time. Published as `index.html`, with the models in `beans/`.
- `arena.html`: the Arena in 3D, with its parts, the whirlpool ride, walking at player height, and notes. `python3 arena_page.py <folder>` puts it together with the real game files. Publish it again after changing the Arena.
- `bean.py`: the body every player has, with hair, faces, and weights so arms and legs can move. Every piece has a color slot, so any color can change.
- `wear.py`: pieces that several realms use, such as belts, hoods, turbans and swords.
- `realm_*.py`: the five characters of a realm. Each realm gets a file like this, and a line in `REALMS` in `realms.html`.
- `build.py`: the pieces buildings are made of. `build_*.py`: the five buildings of a realm, at three levels.
- `weapons.py`: the pieces weapons are made of, and how they are held. `weapons_*.py`: the ten weapons of a realm, five close up and five far away. `vieww.py`: a picture of all ten (needs the picture page of the other viewers).
- `goods.py`: the ten special goods as small piles, with what the studio says about them. Writes `beans/goods.json`. Run it after `weapons.py` is in the same folder.
- `trade.py`: three ideas for the trading island. Writes `beans/trade.json`.
- The start page in the studio uses pictures of the ten realms from the real game (`start/<realm>.jpg`, in `assets/start`).
- `plants.py`: trees, rocks and leaves. `plants_*.py`: what grows on the island of a realm. Run it after `build_*.py` of the same realm, because it adds a picture of the plants to that file.
- `rooms.py`: the pieces the insides are made of. `rooms_*.py`: the five rooms of a realm, at three levels. `rooms_kit.py`: where everything stands along the walls. A new realm only gives its own walls, throne, statue and so on. `shrink.py`: makes the design files smaller before they go to the studio page, which may hold 256 MB. `rooms_shape.py`: the shape of a room, which must be the shape of the building outside (`SHAPE` in `rooms_*.py`). Every room in the json has a `plan`: the outline of its floor, and where the throne, bed, closet and stands are.
- The six new shops (fish market, butcher shop, bakery, port, garden, decor shop), three levels, outside and inside, for every realm:
  - `shop_goods.py`: fish, meat, bread, pots and furniture. `shopkit.py`: what the shops of all realms share. `realms_shops.py`: the outsides per realm. `shoprooms.py`: the insides.
  - `build_mushroom_shops.py` and `rooms_mushroom_shops.py`: Mushroom forest has its own, only its port comes from the shared files.
  - The port stands on the last bit of the dock, so it stays small at every level: at most 0.80 wide and 0.52 deep in studio size, on a dock that is about 0.85 wide (`PORT` in `shopkit.py`). Upgrades make it nicer and a little taller, never wider.
  - To make them: run `bean.py`, the realm files and the ship files first. Then `python3 realms_shops.py greek` and `python3 shoprooms.py greek`. For Mushroom forest run `build_mushroom_shops.py`, `rooms_mushroom_shops.py`, `realms_shops.py mushroom port` and `shoprooms.py mushroom port`, in that order. Do not leave out `port` there: the other five are its own.
  - `pack_shops.py greek <folder>` packs them for the preview and checks that a player can walk from the door to the counter. The page is in `shops-preview`; the packed files go in its folder `m`. The packed files are not in GitHub (56 MB). They are not packed for the game yet.
- `pack_crowd.py`: makes the light people and animals for the stands of the Arena out of the packed characters, critters and pets. `shrink_colors.c` is its tool: it makes a shape lighter and keeps the borders between colors. `flags_page.py <folder>` puts together the page where the flags are chosen (`flags.html`, `flags-page.js`).
- `pack_homes.py`: packs the buildings, plants and rooms into `assets/homes` for the game, and works out where you can walk in every room. Run it after changing one of them.
- `pack_ships.py`: packs the ships into `assets/ships` for the game. Run it after changing a ship.
- `ship.py`: the pieces ships are made of. `ships_*.py`: the five ships of a realm.
- `sculpt.py`, `chunky.py`: the shapes these are built from. Needs `numpy`, `scikit-image` and `fast-simplification`. Run `python3 bean.py`, then the realm file.
- `seeds/`: the 50 realm seeds, five per realm, made in three.js instead of Python. `index.html` is the page to look at them. `kit.js` has the shapes they are made of and `plants.js` the plants: `growPlant(i, stage)` gives a plant and how it moves (1 sprout, 2 half grown, 3 fully grown). The packets are made in `page.js`. Not in the game yet.
- `pack.py`: packs all characters into `assets/beans` for the game. After changing a character: run `bean.py`, the realm file, then `python3 pack.py`.

`henchmen.html` shows the four henchmen of the world in 3D, with notes. `python3 henchmen_page.py <folder>` puts it together with the real game files. Publish it again after changing them.

## Decided by Ethan
- Everyone is a bean. Players choose skin, hair, face and all colors at the start.
- Every realm starts with five characters. The most basic one is free and is what a new player begins with. The other four cost credits, more for each cooler one. More costumes come later.
- The market shows the costumes on stands and sells them for credits. The closet in the great hall holds the costumes a player owns, to try on and wear.
- Our own designs only.

## Mini game henchmen
The 50 henchmen are sculpted in `tools/studio/henchmen`: `monster.py` is the sculpting tool, `rigs.py` has skeletons with a first layer of muscle, `kit.py` has shared parts such as spikes and jaws, and there is one file per realm with its five henchmen.
- `python3 build.py` makes all of them, `python3 build.py kilnguard` or `python3 build.py volcano` only those. It needs numpy and numba, and writes `assets/henchmen`.
- Every henchman is one closed skin over a skeleton. Muscles melt into each other, and scales, fur, bark or cracks are carved in. Teeth, claws, horns and eyes are set into it.
- Every face is made by hand. Do not copy one from another henchman.
- Review them at `mini-henchmen.html`, next to a player for scale.

## Where we are
| Area | Status |
|---|---|
| Henchmen of the world (pirates, anglerfish, siren, crab), new look | Ready for Ethan to look at |
| Characters of all ten realms | Approved and in the game |
| Ships of all ten realms | Approved, in the game |
| Buildings of Mushroom forest | Approved by Ethan |
| Plants and rooms of Mushroom forest | Approved by Ethan |
| Buildings and plants of Greek and Roman, Chinese temple, Jungle | Approved by Ethan |
| Buildings and plants of Desert, Viking, Pirate cove | Approved by Ethan |
| Buildings and plants of Volcano forge, Sky islands, Undersea | Approved by Ethan |
| Rooms of all ten realms, each in the shape of its building | Approved |
| Buildings, plants and rooms | In the game |
| Six new shops for all ten realms, three levels, outside and inside | Waiting for approval, not in the game |
| Weapons of all ten realms | Approved by Ethan. In the game, packed by `pack_weapons.py` |

Prices: 100, 250, 600 and 1,500 credits. A costume can only be worn by players of its own realm.
Every outfit is kept under 42,000 triangles (`LIMIT` in `bean.py`), so phones can handle ten players.
