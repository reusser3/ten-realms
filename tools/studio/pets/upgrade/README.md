# Upgraded pets (Ian, 30 December 2026)

Ian wants the pets upgraded: better design, and better movement for walking, running, standing, attacks and tricks. They must match the style of the game. He wanted to see all four style ideas, on one pet first and then the rest. The first one is the griffin. He has not picked a style yet, and nothing here is in the game.

- `griffin.py`: the griffin in four styles (`detail`, `hero`, `magic`, `real`), full grown only for now. `plume.py`: feathers, claws, fur and soft shading on top of `pet.py`.
- `moves.js`: how they move. Feet are put on the ground and the knees follow, wings fold in three parts, eyes blink, the beak opens. Bodies never squash or stretch.
- `page/`: the page to compare them. `sh tools/studio/pets/upgrade/page/make.sh <folder>`, then serve the folder.
- The models have about 22,000 to 25,000 triangles; the pets in the game have about 7,000. Before they go in the game they need a light version for far away, a baby and a teen, the five colors, and a check with a rider.
- The files have one byte per corner more than `assets/pets`, for the shading, so `Critters.model` cannot read them as it is.
