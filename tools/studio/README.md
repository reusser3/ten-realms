# Studio
Where Ethan checks how things look before they go into the game.
- `realms.html`: the page he uses now, one realm at a time. Published as `index.html`, with the models in `beans/`.
- `bean.py`: the body every player has, with hair, faces, and weights so arms and legs can move. Every piece has a color slot, so any color can change.
- `realm_mushroom.py`: starter outfit and costumes of Mushroom forest. Each realm gets a file like this.
- `sculpt.py`, `chunky.py`: the shapes these are built from. Needs `numpy`, `scikit-image` and `fast-simplification`. Run `python3 bean.py`, then the realm file.
- `shapes.html`, `customize.html`: earlier pages.

## Decided
- Everyone is a bean. Players choose skin, hair, face and all colors at the start.
- Each realm has one starter outfit. More costumes are unlocked by playing.
- Our own designs only.
