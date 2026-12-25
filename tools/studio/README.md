# Studio
Where Ethan checks how things look before they go into the game.
- `realms.html`: the page he uses now, one realm at a time. Published as `index.html`, with the models in `beans/`.
- `bean.py`: the body every player has, with hair, faces, and weights so arms and legs can move. Every piece has a color slot, so any color can change.
- `realm_mushroom.py`, `realm_greek.py`: the five characters of a realm. Each realm gets a file like this, and a line in `REALMS` in `realms.html`.
- `sculpt.py`, `chunky.py`: the shapes these are built from. Needs `numpy`, `scikit-image` and `fast-simplification`. Run `python3 bean.py`, then the realm file.
- `shapes.html`, `customize.html`: earlier pages.

## Decided by Ethan
- Everyone is a bean. Players choose skin, hair, face and all colors at the start.
- Every realm starts with five characters. The most basic one is free and is what a new player begins with. The other four cost credits, more for each cooler one. More costumes come later.
- The great hall gets a closet. Walk up to it to look at the costumes, buy them and change.
- Nothing from here goes into the game until all ten realms are done.
- Our own designs only.

## Where we are
| Realm | Status |
|---|---|
| Mushroom forest | Approved |
| Greek and Roman | Ready for Ethan to look at |
| Chinese temple, Jungle, Desert, Viking, Pirate cove, Volcano forge, Sky islands, Undersea | Not started |

Prices are a first guess: 100, 250, 600 and 1,500 credits.
