# Pets, training and Leviathan: Ethan's decisions (Dec 26, 2026)

From the ideas chat. Nothing here is in the game yet. "Open" means that Ethan has not decided.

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
- Finding it: it already lives on the player's island. Droppings and other clues give it away, before the player ever sees it. Ideas for three clues per pet are in `clues.json`, waiting for Ethan.
- Favorite foods come from the player's own island, or from fishing and critters. Ideas are in `clues.json`, waiting for Ethan.
- Open: what the taming tasks are.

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
- `pet.py`: turns soft shapes into one colored mesh with bones. `kit.py`: shared bodies, eyes, ears, wings. `zoo1.py` to `zoo4.py`: the 30 pets.
- `make.py`: builds them as baby and full grown, and the ten picked ones also as teen (needs numpy, scikit-image, fast-simplification). `riders.py`: the characters that ride them.
- `page/pets.js`: draws and moves a pet, and seats a rider. `page/index.html`: the page Ethan picks on. It holds a copy of `colors.json` and `clues.json`. The models are not saved here because they are large (about 40 MB). Build them with `make.py` and `riders.py`, then serve `page/` from a web server.
- The full models have 17,000 to 60,000 triangles. Make them lighter before they go in the game.
