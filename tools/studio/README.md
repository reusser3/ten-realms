# Studio
Where Ethan checks how things look before they go into the game.
- `realms.html`: the page he uses now, one realm at a time. Published as `index.html`, with the models in `beans/`.
- `bean.py`: the body every player has, with hair, faces, and weights so arms and legs can move. Every piece has a color slot, so any color can change.
- `wear.py`: pieces that several realms use, such as belts, hoods, turbans and swords.
- `realm_*.py`: the five characters of a realm. Each realm gets a file like this, and a line in `REALMS` in `realms.html`.
- `pack_ships.py`: packs the ships into `assets/ships` for the game. Run it after changing a ship.
- `ship.py`: the pieces ships are made of. `ships_*.py`: the five ships of a realm.
- `sculpt.py`, `chunky.py`: the shapes these are built from. Needs `numpy`, `scikit-image` and `fast-simplification`. Run `python3 bean.py`, then the realm file.
- `pack.py`: packs all characters into `assets/beans` for the game. After changing a character: run `bean.py`, the realm file, then `python3 pack.py`.

`henchmen.html` shows the four henchmen of the world in 3D, with notes. `python3 henchmen_page.py <folder>` puts it together with the real game files. Publish it again after changing them.

## Decided by Ethan
- Everyone is a bean. Players choose skin, hair, face and all colors at the start.
- Every realm starts with five characters. The most basic one is free and is what a new player begins with. The other four cost credits, more for each cooler one. More costumes come later.
- The market shows the costumes on stands and sells them for credits. The closet in the great hall holds the costumes a player owns, to try on and wear.
- Our own designs only.

## Where we are
| Area | Status |
|---|---|
| Henchmen of the world (pirates, anglerfish, siren, crab), new look | Ready for Ethan to look at |
| Characters of all ten realms | Approved and in the game |
| Ships of Pirate cove, Mushroom forest, Greek and Roman, Chinese temple, Jungle, Desert, Viking | Approved |
| Ships of Volcano forge, Sky islands, Undersea | Ready for Ethan to look at |

Prices: 100, 250, 600 and 1,500 credits. A costume can only be worn by players of its own realm.
Every outfit is kept under 42,000 triangles (`LIMIT` in `bean.py`), so phones can handle ten players.
