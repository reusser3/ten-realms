# Upgraded pets (Ian, 30 December 2026)

Ian wants the pets upgraded: better design, and better movement for walking, running, standing, attacks and tricks. They must match the style of the game. He wanted to see all four style ideas, on one pet first and then the rest. The first one was the griffin. **Picked: number 2, heroic** (30 December 2026), for all ten pets. Nothing here is in the game yet.

All ten are done in the heroic style. He said on 30 December 2026 to make the other seven "with the new design and animation, not the old designs", so the heroic look goes on and not the first one.

- `griffin.py`: the griffin in four styles (`detail`, `hero`, `magic`, `real`), full grown only for now. `plume.py`: feathers, claws, fur and soft shading on top of `pet.py`.
- One file per pet: `griffin.py`, `dragon.py`, `toucan.py`, `parrot.py` (these two share `birds.py`), `beasts.py` (mammoth and rhino), `scorpion.py`, `snail.py`, `manta.py`, `seahorse.py`. `python3 griffin.py <folder> heroic` writes only the heroic griffin.
- `moves-<name>.js`: their own movements, on top of `moves.js`, which add themselves to `Rig.kinds`. `moves-heavy.js` is for the mammoth and the rhino. The parrot walks like the toucan (`Rig.bird`).
- `heroic/`: the page with all heroic pets next to the ones in the game now. `sh tools/studio/pets/upgrade/heroic/make.sh <folder>`. A new pet goes in `LIST` in `heroic/page.js`.
- `refit.js`: gives the first pets (the models in `assets/pets`) hidden joints for knees, ankles, chest, neck and tail when they load, so they can use the new movements too. Their look and their files do not change. Works for griffin, dragon and toucan; a new pet needs its chains in `SPEC`. Ian asked for this on 30 December 2026. The dragon and toucan models have no mouth that opens.
- `original/`: the page of the first pets with better movements next to how they move now. `sh tools/studio/pets/upgrade/original/make.sh <folder>`. It shares `heroic/page.js`.
- `moves.js`: how they move. Feet are put on the ground and the knees follow, wings fold in three parts, eyes blink, the beak opens. Bodies never squash or stretch.
- `page/`: the page that compared the four styles. `sh tools/studio/pets/upgrade/page/make.sh <folder>`, then serve the folder.
- The models have about 15,000 to 31,000 triangles; the pets in the game have about 7,000. Before they go in the game they need a light version for far away, a baby and a teen, the five colors, and a check with a rider.
- The files have one byte per corner more than `assets/pets`, for the shading, so `Critters.model` cannot read them as it is.
