# Pets, training and Leviathan: Ethan's decisions (Dec 26, 2026)

From the ideas chat. Only step 1 is in the game so far. "Open" means that Ethan has not decided.

## What to build, in this order
The models are done. Do not design new ones: run `make.py`, make them light enough for phones, and pack them like the ships and weapons. One pull request per step, and Ethan tries each one before the next starts.

1. **Critters and eating.** (Built, waiting for Ethan's OK.) Three per realm on the home island, more at night. Beating one gives its food. Food becomes an item that players eat to heal, and buildings cost special goods in place of food.
2. **Special goods and trading.** Needed as soon as buildings cost them: face to face, and at a trading post that also works while others are offline.
3. **Fishing.** Copy the rules of the game in `page/index.html`. Three rods, and the fish wall in the great hall.
4. **Pets.** The egg, hatching, taming, the pet house, growing up, riding, colors, food and the trick.
5. **Training yard.** The seven skills, drills and dummies. Basic targets are in the game already. Skills must not count in the Arena, where all weapons are equal.
6. **The new Leviathan.** Last, after Ethan has seen its three lives in 3D. Not before he says so.

Not ready to build: cooking, daily quests, treasure maps and shipwrecks. Ethan still has to brainstorm those.

## Pets
One wild animal per realm. A player tames only the pet of their own realm.

| Realm | Ethan's pick | `make.py` name | Moves (idea) |
|---|---|---|---|
| Mushroom forest | Giant snail | `snail` | Slow, but climbs walls |
| Greek and Roman | Griffin cub | `griffin` | Swoops off hills |
| Chinese temple | River dragon | `dragon` | Runs on water |
| Jungle | Giant toucan | `toucan` | Flaps over gaps |
| Desert | Armored scorpion | `scorpion` | Walks up cliffs |
| Viking | Woolly mammoth | `mammoth` | Slow, smashes rocks |
| Pirate cove | Giant parrot | `parrot` | Glides, repeats what you say in chat |
| Volcano forge | Ember rhino | `rhino` | Charges through rocks |
| Sky islands | Wind manta | `manta` | Glides on the breeze |
| Undersea | Giant seahorse | `seahorse` | Bouncy and quick |

- Taming: earn its trust over several days with food and small tasks. It should take a while.
- It starts as a baby, then teen, then full grown: 15 hours of play in all. It only ages while its own player is playing.
- It can be ridden at every age, but only at home.
- Not fed: it gets mildly slower until it eats. It never runs away.
- Each pet has a favorite food that helps it grow faster.
- Five colors each (`colors.json`, plus the first one). They are free, in a pets closet in the great hall.
- Players name their pet.
- Later, not now: the pet follows its player and helps a little in fights.
- Finding it: after a few buildings the player finds an egg on their island. They take care of it until it hatches, and then tame the baby. (This replaces the earlier idea of droppings and clues.) Ideas for the care are in `care.json`, waiting for Ethan.
- Tricks: players teach their pet one trick that fits its realm. They are in `care.json`, and `trick()` in `page/pets.js` shows them. Waiting for Ethan.
- It lives in a small pet house that the player builds. Visitors can see it and pet it.
- Favorite foods come from the player's own island, or from fishing and critters. Ideas are in `care.json`, waiting for Ethan.
- Taming tasks, over several days: feed it, then get closer without scaring it, then play with it.
- The egg takes three game days of one hour each to hatch (Ethan, Dec 27 2026: "3 game days not real days"). If nobody cares for it, it only takes longer.
- The trick: once the pet is a teen, player and pet practice it together as a short timing game. Tricks are just for fun.

## Critters
- Small creatures of each realm that players fight and eat. Three ideas per realm (easy, medium, tough) are in `zoo5.py`, with how they fight and the food they turn into. All three of each realm go in the game.
- They live on the player's home island, with more of them at night.
- Sky moths and crunchy beetles are also the favorite foods of the manta and the scorpion.

## Fishing
- 30 ideas, an easy, a medium and a tough fish per realm, are in `zoo7.py`. Ethan asked for no changes, and says the game is as hard as it should be.
- Where: at the player's own dock, and the tough ones out at sea from the ship. Fish of another realm are caught by visiting that realm.
- Three rods. Better ones reach tougher fish.
- A caught fish can be eaten, fed to the pet or sold.
- A fish wall in the great hall shows every kind a player has caught.
- Nothing is random, because the game has no luck. Fish show as shadows, so players choose which one to go for. The number of nibbles before the bite depends only on the size of the fish.
- A playable version is in `page/index.html` (search for "The fishing game"): cast near a shadow, wait, tap when the float goes under, then hold and let go to keep the fish inside the green zone.
- Cooking comes after fishing. Ethan has not looked at it yet.

## Leviathan
- One of the main goals of the game. It must be hard and take a long time, so players can upgrade a lot first.
- Three lives. It gets bigger and scarier with each one. The third life must not be beatable in one full day of playing.
- Damage stays between fights, and it has huge health.
- The family must beat the captain of each type of henchman before it can be beaten.
- If the family loses a fight, it damages docks and ships.
- Beating it gives every base a trophy, rare scales, and opens a new island. It comes back stronger, much later.
- This replaces today's rule in `AGENTS.md` (60 credits every 20 minutes, beatable early).

## Training yard
- Timing drills and practice dummies. Each weapon type has its own skill.
- Every realm's weapons have their own trick. The best weapons are crafted in the workshop, the basic ones are bought.
- `page/index.html`, Training tab: one idea for each of the 100 weapons, and one trick per realm. Ethan liked the first 60 so far. The last 40 wait for him.

## Also decided
- Special goods: trade face to face, and at a shared trading post that works while others are offline.
- Playing alone: daily quests, plus treasure maps and shipwrecks.
- Ian works on the purposes of the other buildings.
- Dropped: the one hour session. Not now: hall of champions, mystery islands, goods made while offline.

## Files
- `pet.py`: turns soft shapes into one colored mesh with bones. `kit.py`: shared bodies, eyes, ears, wings. `zoo1.py` to `zoo4.py`: the 30 pets. `zoo5.py`: the 30 critters. `zoo6.py`: the ten eggs. `zoo7.py`: the 30 fish.
- `make.py`: builds them as baby and full grown, and the ten picked ones also as teen (needs numpy, scikit-image, fast-simplification). `riders.py`: the characters that ride them.
- `page/pets.js`: draws and moves a pet, and seats a rider. `page/index.html`: the page Ethan picks on. It holds a copy of `colors.json`, `care.json` and the critters' texts. The models are not saved here because they are large (about 40 MB). Build them with `make.py` and `riders.py`, then serve `page/` from a web server.
- `pack_critters.py`: makes the critters light (about 6,000 triangles) and packs them for the game.
- The full models have 17,000 to 60,000 triangles. Make them lighter before they go in the game.
- `table/`: the page with one table of all ten pets as they are in the game: models, attack, tricks, colors and pet house. `node tools/studio/pets/table/make.js <folder>` builds it out of the game's own code. The sentences about the attacks are in `table/page.js` (`ATTACK`): change them when `js/petpower.js` changes.
