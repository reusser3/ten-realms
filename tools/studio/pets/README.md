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

Not ready to build: cooking, daily quests, treasure maps and shipwrecks. Samples of the last three are on the ideas page, see Adventures below.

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
- The egg takes a few real days to hatch. If nobody cares for it, it only takes longer.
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


## Samples waiting for Ethan's picks (do not build yet)
Tabs **Sounds, Talking, Monument, Levels** on the ideas page (`page/more.js`). He keeps what he likes and pastes his list. Until then every number and name here is only a suggestion.
- **Sounds**: 14 tunes (one per realm, sea, Arena, night, Leviathan), calm and lively; 32 sound effects, two versions each. Made by `../audio/` (`music.py`, `sfx.py`; all original). The mp3 files are in `../audio/out/`. Nobody has checked them by ear yet.
- **Talking**: 12 emotes for everyone, one special emote per realm (`Pets.emote` in `page/pets.js`), quick messages, made-up voices, three looks for messages, who sees a message, and the parrot repeating you.
- **Monument**: statue of you, trophies, beacon, fire bowls, story stones, family flowers, one blessing a day. Models are in `zoo8.py`.
- **Levels**: one number (rank) raised by XP, XP per activity, three speeds, six badges, three rank-up moments, what each rank opens, and rules such as "first one each day counts double". The hours assume about 450 XP an hour, which is a guess.
- **Later, he asked to remember**: special goods per realm, duel rules, prices and pacing, a real test with ten people on phones, trying Ian's 50 mini games, cooking, the Leviathan's three lives in 3D, daily quests, treasure maps and shipwrecks.

To make the page's sound files: put each mp3 as base64 in `page/data/sfx.json` (`{key:{a,b}}`) and `page/data/music-<theme>.json` (`{a,b}`).

## Picked by Ethan, Dec 26 2026
- **Food**: food from critters can only be cooked at Ian's shops. Eating it raw does nothing.
- **Rank speed**: Long. XP from rank r to r+1 is 100 + 40r, about 120 hours to rank 50.
- **Chat and replies**: the Talking tab's messages are approved as shown.
- **Emotes**: approved. Bending arms and simple faces. In `page/pets.js`, `rider()` makes the bones, `reach()` keeps an arm outside the body and `emote()` holds the poses. `check-arms.js` measures it. Bigger hats or costumes need bigger numbers in `GIRTH`.
- **Music** (file ending): `-b` (Lively) for all ten realms and `sail`, `arena-b`, `levi-b`, and `night-b` (Harp).
- **Sounds, first version (`-a`)**: upgrade, pick, mine, chop, swing, hurt, hatch, waves, horn, tap, credits, message.
- **Sounds, second version (`-b`)**: build, bow, magic, poof, eat, happy, cast, bite, caught, ram, xp, level.
- **Sounds not picked**: all five footsteps, night crickets, wind, Leviathan roar. Leave them out for now.

## Second round, Dec 26 2026
Decided by Ethan:
- **Who hears a message**: typing near others shows the round bubble over your head, with your voice, and only players close by see and hear it. There is also a community chat that all players see, where they can type anything. (How close is "close" is open: the page says about as far as across a house.) Show other players' text with `textContent`.
- **Monument**: he likes the idea. The statue is the same for all realms, everything else fits the realm. `zoo9.py` has six pieces per realm (base, stand, cup, light, story, gift), and `MON` in `page/more.js` says where they stand. The other trophies are the realm's own tough fish and tough critter in gold, and the Leviathan's scale. Waiting for his OK on the looks.
- **Rank up**: the pillar of light. Every rank opens something, every fifth rank at least two things. The list is `ROAD` in `page/more.js`; a star marks what still has to be made. Waiting for his OK on the list.
- **Rules**: one number (rank); the same thing over and over gives less XP; a player loses XP when their ship sinks or they run out of health.

Also decided: when a player has no XP left, they keep their rank. The monument looks and the list of what each rank opens are approved.

My numbers, shown to him: 10% of the XP that the rank needs for a sunk ship and 5% for running out of health, no loss for a lost duel or mini game.

Voices: he wants them cuter and quicker. The third set has eight small characters (Button, Bubble, Mochi, Pip, Peep, Giggle, Squeak, Gruff) and a parrot, in `../audio/voices/`. `../audio/voices.py` makes them (Piper with the LibriTTS voice, CC BY 4.0: credit it in `assets/CREDITS.md` if they go in the game). Waiting for his picks.

## New rules from Ethan, Dec 26 2026 (for the chat that builds the game)
These change how the game works today, so update `AGENTS.md` when they go in.
- **Voice**: he picked **Pip** (`../audio/voices/voice-pip.json`, and `speak()` in `page/more.js`). The others are not needed.
- **Weapons anywhere**: players can take out a weapon whenever they want, and hit other players with it. This replaces "weapons are only in your hands in the workshop, the training yard, near critters and in Arena games" and "player battles are agreed duels". Decided: a hit takes hearts, and at zero the player wakes up at home. Players are safe on their own island, inside buildings and during mini games. The loser loses a few credits, but no XP (dying any other way still costs XP). How many credits is open.
- **Critters of other realms**: since pull request 33 (Dec 26, 16:21) visitors see the critters of the realm they visit, but they can also fight them for food. Ethan wants visitors to see them only: a player can hurt just the critters of their own realm (`js/critters.js`).
- **Food**: it does not heal right away. It has to be cooked at Ian's shops first. Today food heals when eaten (`js/food.js`), so this changes when the shops are ready.

## Adventures: picked by Ethan, Dec 26 2026
Playable samples: tab **Adventures** on the ideas page (`page/quests.js`, models in `zoo10.py`). It still shows ideas that he did not pick, so follow this list. Nothing depends on luck. They add to what exists: Ian's daily orders at his shops, the small treasure chests (5 credits) and the henchmen stay. All credits and XP are first suggestions.

**Daily quests**
- They come from a **quest board** at the player's dock (`q_board`).
- Three a day: one easy (10 credits, 20 XP), one medium (20, 40), one big (40, 80). New ones every real day.
- A silver chest for all three: 50 credits and a treasure map.
- A player can swap one a day. Skipping a day costs nothing, and there is no streak.
- He likes all 20 quests on the page (`EASY`, `MID` and `BIG` in `quests.js`). The ones marked "after ..." wait for that part of the game.
- Not picked: letter gull, bottle on the beach, the same three quests for everyone, the weekly family quest.

**Treasure maps**
- Normal maps are **riddle maps**: only a riddle, no picture. Reward: 100 credits, 120 XP and furniture that is not sold (gold chest, `c3`).
- **Kraken map**: torn into 4 pieces, four players hold one each. Together they find a Kraken chest for everyone (`c4`): 200 credits each and a Kraken statue.
- Players always know how to get a map: finish all three daily quests, beat a tough critter for the first time that day, or bring one up from a wreck.
- Treasure is on the gathering islands, not on home islands. The riddles have to name things that really stand there, so write them when Ian's new gathering islands are final.
- Hot and cold hints that can be turned off. Dig as often as you like. A better spade is sold at Ian's port.
- Not picked: picture map, clue map, "only you see your spot".

**Shipwrecks**
- All three: merchant ship (easy, 60 credits for everything), dragon ship (medium, 90), ghost ship (tough, 150 and Leviathan scales). Models `w_merchant`, `w_dragon`, `w_ghost`.
- A new wreck every day, in the same place for everyone. Bubbles and gulls show where. Everyone finds their own loot.
- A full bag makes you slow. Out of air: you float up and lose what is in your bag, but no XP.
- Better diving gear at Ian's port: goggles, a bigger bag, more air.
- Not picked: a big chest that needs two divers, more air for Undersea players.

## Pet houses: 30 designs, all approved (Dec 26 2026)
Tab **Pet houses** on the ideas page (`page/houses.js`). One pet house per realm, three levels each, in `tools/studio/pethouses.py`. They use the same pieces, scale and mesh format as the game's other buildings (door to +z, ground at y=0, inside a circle of .70).
- Snail garden, Griffin temple, Dragon pavilion, Toucan treehouse, Scorpion den, Mammoth barn, Parrot perch, Rhino stable, Manta harbor, Seahorse palace. Every house has a paw sign.
- `python3 pethouses.py [realm ...]` writes `beans/build-pet-<realm>.json`: `meshes` (three levels), `colors`, and `spots`, where the pet stands at each level (x, y, z, turn). Draw a pet at .1875 of its size there, like the people. A grown pet fits in every level.
- Triangles: up to 26,000, 34,000 and 44,000 per level. Lower `LIMITS` if phones struggle.
- **Decided by Ethan, Dec 26 2026:** level 1 is a home. Level 2 looks better and has a food bowl that lasts three days, even when the player is away. Level 3 looks grandest, the pet brings one special good from its realm each day (always known, no luck), and it can learn a second trick.
- **Decided:** it gets its own new spot right next to the Realm House, on top of the 11 building spots (`PLOTS` in `js/map.js`). The player builds it on finding the egg, and the egg stays safe inside until it hatches.
- **Decided:** all 30 looks are kept, so they are ready to build.
- **Decided, prices:** level 1 costs 5 timber, 4 stone, 4 food. Level 2 costs 12 timber, 10 stone, 10 food, 4 iron. Level 3 costs 20 timber, 18 stone, 20 food, 6 crystal, 8 iron.

### Second tricks (learned at level 3)
Ethan said yes to all ten ideas. The animations are in `page/tricks2.js` and he is checking how they look.
Bubble trail (snail), Royal bow (griffin), Pearl juggle (dragon), Beak drum (toucan), Claw clap (scorpion), Trunk lift (mammoth), Treasure toss (parrot), Smoke rings (rhino), Cloud writing (manta), Tail twirl (seahorse).
- Each frame: `Tricks2.reset(pet)`, `Pets.pose(...)`, then `Tricks2.play(pet, id, u, F, player)`, with `u` from 0 to 1 over `Tricks2.SEC[id]` seconds. `F = Tricks2.props(id)` holds the pearl, coin, rings and so on. Pet, `F` and player share one parent. The player may be left out, except that Trunk lift needs one to lift.
- They are made for the grown pet and the bones of the full models. Check them on the lighter game models.
- The grown seahorse is taller than a player, so it spins around a coral pole instead of hanging from the player's arm.

## Menus and shop (Dec 27 2026, not in the game yet)
Tab **Menus and shop** on the ideas page (`page/looks.js`, `page/looks.css`).
- **Picked by Ethan.** Computer: Realm banner (menu) and Realm ribbon (top bar). Phone: One bag (menu) and Floating treasures (top bar). On both: Collector's cases (clothes), Floating harbor (ships), Showroom (price card) and Little houses (mini map).
- **The mini map.** Ethan liked none of the first four (compass, treasure map, shield, globe) and wants a very simple square with more detail inside. Of the three new ones in `page/square-map.js` (From above, Little houses, Signs) Ethan picked Little houses, `kind` 'lean' in `square()`.
- The first two mini maps are photographs of the real islands (`look_pictures/above.js`, packed by `pack_above.py`). In the game no files are needed: the game can take the same picture itself, once when an island changes, with the camera of `above.js`. Buildings stand 1.5 times as big in it, so they can be told apart. The leaning one stretches the picture, so the ground keeps its true size.
- The market sells only clothes now and the port only ships, so each has its own room. The market in the game still shows the empty ship counter; the new displays take it out.
- `page/displays.js` builds the displays inside the real market and port rooms (level 3) of the game, in the style of each realm. It takes out the old stands and counter, and uses the game's own costumes and ships. It only needs `Kit`, `Folk`, `Ships`, `Homes` and `Shells`, so it can move into the game. A room has 160,000 to 230,000 triangles.
- `page/shop-kit.js` is a copy of the game code it needs, wrapped as `Shop`. Do not edit it: `pack_shop.py` writes it, and `page/data/shop-*.json`.
- `look_pictures/` takes the pictures: `icons.js` (icons and small pictures of every costume and ship, from the game's models), `islands.js` (the ten islands by day and night), `rooms.js` (every display) and `pack.py`, which makes `page/data/look-*`.

## White menus: Showroom (approved by Ethan on 28 December 2026, not in the game yet)

Ethan first: "everything in the game that has these white menus need to change. lets go through them". Then, after three looks: "The best is showroom for the white menus but they could be better. Improve them and make sure all dont require you to scroll to the bottom to exit out and make sure theyre all organized. They should be very easy to read and viewers should be able to see clearly what the info is related to. They should all be different and include 3d models where appropriate no AI slop. Make it visually pleasing". The other two looks are gone.

The tab White menus shows all 37 menus, each with a layout of its own, on a computer and a phone, in all ten realms, next to how it was. Ethan marks each one as good or writes what should change.

On 28 December Ethan said: "The white menus look good but make sure you can move through all the selections with the move keys. The pets should have an animation while viewing them and make the mini games pictures on the buttons a preview of the actual game not just a weapon. Add them all to the gamer". The first three are done here. Next is building all of it in the game.

Rules for every menu:
- W A S D and the arrows go through every choice, E (or Enter, Space) chooses, Esc closes. Moving onto a picture or a tab shows it at once. Moving past the last picture turns the page. A white ring shows where you are, only while somebody uses the keys. The keys stand in the header on a computer.
- A pet is alive wherever it is the subject: it breathes, looks around, takes a few steps, hops when you tap it, and eats at its bowl. Choosing a color changes it at once.
- A mini game shows a picture taken while that game was played in the Arena. The chosen one plays as a short film.
- The × is always in the top right corner, and nothing ever scrolls. Long lists have pages or tabs.
- One green button for what you came to do. Other choices are white. Red only takes something away.
- A price is a small picture with a number and what you have. A lock says what opens it. Hearts show health.
- The words belong to the thing they stand next to: a name under its model, a price tag on its shelf.
- The place behind a menu is the place where you are: the shop, the yard, the dock.

Files:
- `page/showroom.js` has the 37 layouts (`L`), `page/showroom.css` how they look, `page/turntable.js` turns the models on one canvas. `page/white-menus.js` is the tab around them.
- `look_pictures/menus.js` opens every menu in the real game and saves its words, pictures and models. `look_pictures/menu_scenes.js` photographs the places. `pack_menus.py` and `pack_menu_models.mjs` put them in `page/data`.
- `page/menu-keys.js` moves through a menu with the keys. It knows nothing about this page, so it can go into the game as it is; how to use it stands at the top. `look_pictures/menu_keys.js` checks that the keys reach every button of every menu.
- `pack_menu_pets.py` puts the ten pets with their bones and colors in `page/data` and the game's own movements in `page/pet-kit.js`.
- The previews: `look_pictures/game_films.js` films the 85 games of `versus/` and `clash/` on their test pages, `look_pictures/own_films.js` the five others in the game itself and writes the list. `pack_previews.py` picks the piece to show and makes `page/data/previews.*` and `films-*.json`, and `assets/previews` for the game. A new game needs a new film. The folders for `versus` and `clash` come from `tools/studio/versus_page.py` and `clash_page.py`; both forget `js/minigames/exact.js`, so copy that in and load it before the first game script.
- `look_pictures/menu_shots.js` draws every menu and looks for mistakes. Run it for a computer and a phone after changing a layout. `python3 pack_menus.py --shots <folder>` turns its pictures (computer, china) into the overview.

To build it in the game:
- `panel()` in `js/ui.js` makes these menus from text. Give it a layout per menu instead of changing the text; the layouts in `showroom.js` read the same rows (`read`), so the prices and choices stay those of the game. Names and messages of other players must go in with `textContent`.
- Keys: put `menu-keys.js` in `js/`, call `MenuKeys.on(box, { live, close })` each time a menu is drawn (with `keep: true` when it is the same menu again), `MenuKeys.off()` when it closes, and give it every key first while a menu is open, so the player does not walk or act behind it. `close` is what the × does. The search field, tabs, pages and choices need the same `data-` names as in `showroom.js`, or change `live` and `[data-page]`.
- Pets: the game has them alive already. `Pet.make(realm, age, color)` and `Critters.pose(G, gait, t, go)` do what `alive` in `turntable.js` does here; take the timing of walking, eating and hopping from there.
- Previews: `assets/previews/previews.webp` has the still of every game, ten in a row, in the order of `assets/previews/index.json` (the ids of `Games.list`). `assets/previews/<id>.webp` is the film of 2.4 seconds, about 115 KB. Load only the film of the chosen game, and none when somebody prefers less motion. A game that is not in `index.json` needs a fallback, such as its henchman.
- The models are in the game already, so use those, not the files in `page/data`. For the place behind the menu use the game camera, a bit darker and blurred, not photos.
- The card after catching a fish is a box of its own (`#fcard`). Controls shows Esc as the key that closes a menu or leaves a mini game, as Ethan asked.
- The training menu here shows the first weapon skill and yard level 1; levels 2 and 3 are shown locked.

## 60 training games, waiting for Ethan's picks (Dec 27 2026, not in the game yet)
Ethan found the thirty ways to train too much alike: every level needs 10 games close up and 10 far away, and each must be completely different. Tab **60 training games** (`page/train.js`, `page/train.css`). He said they look much better, but has not picked any yet.
- `page/yard.js` is the yard, the input and what games can use. `page/yard-close.js` and `page/yard-far.js` have the games, 30 each. How to write one stands at the top of `yard.js`.
- They play in the yard of all ten realms, with every weapon. No luck: `F.r()` gives everybody the same numbers. Three stars from 88 points of 100.
- `page/yard-kit.js` is a copy of the game code for weapons and targets. Do not edit it: `pack_shop.py` writes it, and `page/data/yard-*.json`.
- `yard_test/test.js` lets a computer player play all 60. Run it after changing a game. `node yard_test/test.js pictures` makes the pictures of the list.

## Build the ideas page from a fresh copy
1. In `tools/studio`: run `bean.py` and all `realm_*.py` (they write `beans/`).
2. In `tools/studio/pets`: `python3 make.py zoo1,zoo2,zoo3,zoo4,zoo5,zoo7,zoo8,zoo9,zoo10` and `python3 riders.py`.
3. In `tools/studio/audio`: `python3 pack_page.py`.
4. Pet houses: in `tools/studio` run `python3 pethouses.py`, then in `tools/studio/pets` run `python3 pack_houses.py`.
5. Menus and shop: run `python3 pack_shop.py`, then follow the top of `look_pictures/pack.py`. For the training games: `node yard_test/test.js pictures`.
6. Serve `tools/studio/pets/page/` from a web server.
