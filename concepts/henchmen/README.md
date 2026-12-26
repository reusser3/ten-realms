# Ten Realms henchmen

This gallery is for design review. It does not load the game, change saves, or register enemies.

Serve the repository root with a static HTTP server and open `/concepts/henchmen/index.html`. No build or account is required. For example, run `python3 -m http.server 8000 --bind 127.0.0.1` and visit [the gallery](http://127.0.0.1:8000/concepts/henchmen/). Opening the files directly also works for solo previews. Costume comparison reads the existing meshes over HTTP.

Select a realm and a portrait. Drag to orbit, try the movement and attack buttons, or scrub the attack timeline. Where available, Compare displays a game costume for scale and style. Review notes and decisions stay in the current browser.

Each realm exposes `RealmModels.roster` and `RealmModels.make(index)` in its own viewer. Models use Three.js r128 with Y up and positive Z forward. Call `pose(seconds, attackProgress, moving)` with normalized attack progress. Pirate Cove, Volcano Forge, Sky Islands and Undersea share the rig and animation code in `creatures.js`. Their individual files define the lineup and palette.

## Roster

- **Mushroom Forest** — Snapbud, Truffle Tunneler, Puffbell, Nutmeg, Berry Bat
- **Greek and Roman** — Bronze Bull, Marble Munch, Storm Harpy, Shieldback, Ember Hydra
- **Chinese Temple** — Jade Lion, Lantern Imp, Bamboo Bandit, Bell Toad, Cloud Dragon
- **Jungle** — Drum Gorilla, Dart Hopper, Vine Viper, Mango Macaw, Canopy Cat
- **Desert** — Sun Scarab, Dune Snapper, Mirage Fox, Cactus Jack, Urn Warden
- **Viking** — Fjord Fang, Rune Ram, Frost Puffin, Shield Seal, Glacier Troll
- **Pirate Cove** — Reef Raider, Broadside, Barrel Jack, Wraithfin, Captain Inky
- **Volcano Forge** — Cinderback, Tongs, Kiln Guard, Ashwing, Basalt Drake
- **Sky Islands** — Ribbon Kite, Brass Buoy, Nimbus Ram, Squall, Tempest Rook
- **Undersea** — Thorn Puffer, Electric Eel, Snapping Crab, Lantern Lurker, Crown Shark
