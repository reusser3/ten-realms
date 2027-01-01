# Rules for anyone working on this game (Claude, Codex or a person)

## The game
- Up to 10 family members, one realm each. Everyone plays for themselves; some mini games may use teams.
- No dice and no luck deciding results. Mini games must be fair: same challenge for every player.
- Loop: mini games give credits, credits gather resources, resources build and upgrade bases, buildings open new islands.
- The game teaches itself while you play. No list of rules at the start. New things need a step in `js/quest.js`.
- Nothing on the screen explains how to play (Ethan's rule). A button is only its name ("Fish", never "Fish (F)"), closing and leaving is only the ×, and messages, goals and menus are short. Controls, keys and tips are behind the round question mark (key H), which shows only what you are doing right now.
- Always save finished work to GitHub, through a branch and a pull request.
- Playing alone must always be able to earn credits, but less than playing together.
- Open world: go anywhere, except onto the island of another player. For that they must say yes, every single time.
- The world never ends. Track wins, rank and best scores.
- Players can take out a weapon anywhere on land (the round button, key F) and hit each other (`js/fights.js`). A hit takes hearts. At zero the loser wakes up at home and loses 10 credits, but no XP. Everybody is safe on their own island, at the Lantern market, inside buildings, on their ship and during mini games. Ships can knock into each other at sea.
- The main enemy is the Leviathan, a huge black deep sea horror. Everyone fights it together now and then; solo players can fight its henchmen.
- There are no seasons. Every hour has 50 minutes of day and then 10 minutes of night, at the same moment for everyone.

## The world now
- A big sea with the Arena in the middle: the dark temple of the Leviathan, on a floating rock over a whirlpool. Its stone body lies around the walls, with the head over the north side and an arch over the gate. Players leap off their ship into the whirlpool, which lifts them through the rock onto the stage (`js/lift.js`). To leave they press the button or walk off the edge at the gate. It is the main event and must stand out.
- The whole floor of the Arena is one stage for all mini games. It is made of hexagon tiles that flip over, rise and sink. While no game is in use it takes turns: the temple floor, then the ground of a realm. There will be more than 100 mini games.
- Playable now: Hex Rush, Guard the Beacon (`js/minigames/beacon.js`, the first game with weapons), Puffbell Panic, Root Stomp and Whack-a-Truffle. The last three are against henchmen, on easy, normal and hard (`js/minigames/foe-games.js`). Every device runs the same plan with the same seed on the shared clock, so everyone gets the same challenge. Best scores are in `my.mg`: game id to `[easy, normal, hard]`.
- Also playable, alone or together: 50 games against the henchmen (`js/minigames/versus/`) and 35 weapon games (`js/minigames/clash/`). `js/minigames/big-games.js` runs them. They pay 6 to 31 credits for a win, a little for playing along and losing, and nothing for standing still. Together pays 10 more.
- Together: everyone who has the card of the same game open can start at the same moment. Computer players take the empty places, and the place of somebody who leaves. Games for one player are a race on the same challenge, and the best one gets 8 credits more. In the 23 races against henchmen everybody sees the others with their names (Ethan's wish); where they are drawn is `spot` and `guest` in the game, see the top of `versus/engine.js`. A new race must do this too. The 10 weapon games for one player do not have it yet.
- How together works (`js/minigames/rewind.js`): only buttons are sent. Every device works out the whole game by itself, and winds back a few steps when the buttons of others arrive. So the rules of these games must give exactly the same on every device: chance only from `G.r()`, `Exact.sin` and the like instead of `Math.sin`, no clocks, and `G.me` (the player at this device) only for what is shown. Run `node tools/studio/together_test.js` after changing a rule.
- In a mini game where you have both a sword and a shot, space shoots and Q is the sword (Ethan's rule): `pairs` in `js/minigames/big-games.js`. With only one weapon space uses it.
- The stands are full of people from all ten realms (`js/island/crowd.js`, Ian's idea): everyday clothes and costumes, two shopkeepers, two critters and a young pet per realm, each realm under its own banner. They wave the flag of their realm, cheer for points and wins (`Crowd.cheer`, `Crowd.win`), and do the wave once a minute. A new mini game should call these too. Every realm has three flag ideas (`js/island/flags.js`); `PICK` holds the ones Ian chose.
- Blade and Block and Bouncing Shots have three lives of 5 hearts for each player (Ethan's wish): `lives` in a weapon game, see the top of `clash/engine.js`.
- Three rings around it: five gathering islands, ten home islands, five far gathering islands. Every island is walked in 3rd person; a home island takes about 25 seconds to cross when you run.
- Timber, Quarry and Farm island are open from the start. Storms cover the others until you have enough building levels (`NEEDS` and `FAR_NEEDS` in `js/map.js`). A home island has 11 building spots along its roads (`PLOTS`, `ROADS`), plus the hill. They open with the level of the Realm House (`PLOT_NEEDS`), and a building cannot be a higher level than the hall.
- The ten realms: Mushroom forest, Greek and Roman, Chinese temple, Jungle, Desert, Viking, Pirate cove, Volcano forge, Sky islands, Undersea. Each has its own buildings, plants, rooms, ship and costumes.
- Characters are beans, sculpted in `tools/studio`. Every realm has five: a free starter and four costumes for 100, 250, 600 and 1,500 credits. A costume can only be worn by players of its own realm. More costumes will come later.
- Players pick skin, hair, face and clothing colors at the start. There are 22 hairstyles, and a face is put together from parts, each on a tab of its own (Ethan's wish): eyes and their color, eyebrows, nose, mouth, facial hair and extras such as freckles or glasses. Every choice is a small picture of your own head. The market of a realm shows its costumes in lit glass cases and sells them, and a figure there wears the extras. The closet in the Realm House holds the costumes a player owns, and is where they change. The start page shows you in front of your Realm House next to your pet, live in 3D (Ethan's pick, `js/front.js`): somebody who played before sees their own look, house and pet. The pictures in `assets/start` stand in until it is ready and are the small buttons; make them again with `tools/studio/start_pictures.js`. The page must fit without scrolling.
- Characters have the detailed look Ethan approved (version 2): hair, fur, feathers and leaves of many small pieces, and cloth, wood and metal you can see. `js/island/coat.js` makes it out of the packed characters while the game runs. No cloaks and nothing extra on the look a player starts with (Ethan's rule).
- Extras (`js/extras.js`): five pieces for every realm, worn on top of any costume and only by players of that realm: belt (rank 6, 80 credits), wrists (12, 150), boots (16, 250), shoulders (22, 450) and head (34, 900). Armor is sold in the workshop, everything else in the market (Ethan's rule; `ARMOR` in `js/island/finery.js`). Jungle and Pirate have no armor. The head piece stays off while a costume has a hat of its own.
- A look is `my.look`: `{sk, hc, h, f, o, c, x}` (skin, hair color, hair, face, costume, changed colors, extras you wear). The face `f` is a list with a number for each part, in the order of `Faces.PARTS`; old saves with one number still load. Owned costumes are in `my.own`, owned extras in `my.xo`. Others get the look as one line of text (`lk`). `Folk.read` checks it. Only add hair and parts of the face at the end of their lists.
- Everyone starts with the free ship and an empty island. Plot 0 on the hill is only for the Realm House, the main house of a player. It has that name in every realm (`hall` in the code). Buildings have levels 1 to 3 and can be entered.
- Gathering costs credits and fills the ship's hold. Resources count only after unloading at home.
- Home islands: a visitor asks at the dock, the owner gets a small question, and a yes is good for one visit (`js/visit.js`). It ends when the visitor boards their ship again or is sent home under Family. If the owner is not playing, nobody can land. Nothing about visits is saved.
- Messages (`toast`) slide in on the left and go away by themselves. Never in the middle of the screen, and never with a button just to close them. Buttons only for a real question.
- The health of a ship is a row of hearts above its mast, on every screen (`shipHearts` in `js/player.js`).
- The shared world runs on one clock, `Net.now()`, the time of the server. Never use `Date.now()` for something everyone must see at the same moment: devices can be minutes off.
- The Leviathan is at the same spot, and moves and attacks the same, on every screen. The player an attack is aimed at tells the others (`lw`), and it hits everyone in the circle. While it can be fought, a small message with a Join button takes a player and their ship there.
- The Leviathan passes by on a ring between the islands and dives under ships. Every 20 minutes it surfaces to fight for 5 minutes. Hits from everyone add up (`lv`). It gives 4 scales and 60 credits.
- Henchmen belong to each player alone: drowned pirates, anglerfish hunters, siren wraiths (at sea) and crab brutes (on islands). They appear at 2, 3, 4 and 5 building levels, and give a scale. Attacks always show a red circle first. An anglerfish chases for 7 seconds, then gives up, swims home and waits a minute.
- Every realm also has five mini game henchmen (50 in all). Each one stars in one Player vs NPC game, and does the same moves for every player. They are not the four henchmen of the open world. All 50 are intimidating and menacing: slow wind-ups, sudden strikes, threatening lines, eyes that burn before an attack. No jokes, and their bodies never squash or stretch. They are 4 to 8 times as tall as a player. No two share a face, and no two share a move.
- Every realm has five ships: a free starter and four for 300, 800, 2,000 and 5,000 credits, sold in the port at the dock, where they float in a long basin: the first two at level 1, one more with each level. Ships are bought, not upgraded. Each has its own toughness, speed, cargo and weapons (1 to 10). A better ship is how a player gets stronger at sea. Sky ships float above the water and Undersea ships are submarines.
- A saved ship is its id (`my.ship`). Owned ships are in `my.ships`, and damage is kept per ship in `my.dmg`. Others get the id (`sh`) and the hull (`hp`). Players switch ships at their own dock with the Ship button.
- Damage to a ship stays until it is repaired at the own dock, for timber and credits. A ship that runs out of health sends its player home with half of the cargo lost and the ship patched up halfway.
- Ships can knock into each other (`bump` in `js/player.js`). Only when both players are on board, and never close to a home island (`haven`). A tougher ship takes less damage and deals more. The one who rams says so (`ram`), and the one who is hit checks it (`Foes.rammed`).
- Money is called credits. A player's level is called rank. XP raises it: from rank r to the next takes 100 + 40r XP (`js/ranks.js`). The same thing over and over gives less. A sunk ship costs 10% of the XP the rank needs, running out of health 5%; nobody ever drops a rank. Every rank opens something (`ROAD`, approved by Ethan). Costumes, ships, weapons and emotes need a rank; bought things still cost credits. What is not made yet shows as coming soon and gives 10 credits times the rank until then: when you make one, take its star away.
- Crates, target rafts and treasure chests are separate for every player. Every island hides one chest (`js/finds.js`): 5 credits, and 8 minutes later there is another one in a new place.
- Buildings and monuments have the detailed look Ethan approved (version 2): same shapes, with carved planks and stone blocks, real roof tiles, leaves and shells, and soft shade. Mushroom caps stay smooth. `js/island/look.js` makes it out of the packed models while the game runs, in small steps, so the files in `assets/` did not change. Light versions only get the carving and shade.
- Buildings, plants and rooms are sculpted in `tools/studio`, with 3 levels for now. Every room has the shape of its building: a round hut is round inside, a longhouse is long under a pointed roof. Never the same box everywhere.
- In the Realm House of their own realm a player can sit on the throne, sleep in the bed and change at the closet. Visitors can only look.
- Critters and ships have their look from `js/island/look.js` too (Ethan's pick): fur, feathers, scales, leaves or spikes on each critter (`CRIT` in `js/critters.js`), wood grain, lanterns on the ropes and the realm's pet in gold on the bow (`trim` in `js/island/ship.js`; the fourth ship is an animal itself and has none). The cloud under Sky ships is soft mist (`js/island/mist.js`), never round balls.
- Home islands (Ethan's picks, 2026-12-31): thick grass that bends in the wind, flowers and stones on the roads around your feet (`Grass` in `js/view.js`), real leaves on the closest plants (`flora` in `js/island/homes.js`: three levels, light, carved, leaves), and a dock of its own for every realm (`js/island/docks.js`). The left side of every dock stays open for the port.
- In every Realm House the pet is home (`js/nest.js`): a bed of straw, a bowl and a golden statue. Where they stand is worked out for each room, so that everything can still be reached.
- Critters: three kinds in every realm (easy, medium, tough), on every home island, and more of them at night (`js/critters.js`). Everybody on an island sees the same critters, at the same spot and doing the same: a calm walk follows from the shared clock, and the device of the player they belong to works out the fights and tells the others (`cr`, and `cb` for beaten ones). So never use `Math.random()` for where a calm critter goes. Only the player of that realm can fight them, and they leave visitors alone. They leave you in peace until you come close or hit them. Every attack shows a red circle or stripe first; step out of it, or be in the air when it goes off. A beaten critter comes back after 5 minutes.
- A critter gives its food and 1, 2 or 3 of the special good of the realm (`GOODS` in `js/data.js`). Buildings cost that good where they used to cost food: it is number 2 in `my.res`. Players only get the good of their own realm for now.
- Food is for eating (`js/food.js`). `my.food` counts it, by critter id or `bread`. Easy food gives 2 health, medium 4, tough 6, bread 1. Wheat of the Farm island stays wheat (`wheat`) until a baker makes bread, rolls or cake from it.
- Health on foot is `my.hl`, 6 at most, shown as hearts (`Food.hearts`). Food and sleep bring it back; by itself it only grows by one every 45 seconds. The hull of a ship is separate.
- Sleeping heals a player. When everyone who is online lies in bed at night, it is morning for everyone (`js/day.js`). A game in the background does not count. Each of them stores the number of that night (`my.nt`), so people who come later see the morning too.
- At night lamps and windows shine, and more henchmen come out. All henchmen pay double at night.
- Running on land: hold Shift on a computer, or tap the Run button on a phone. Players never get tired. Jumping: space bar, or the Jump button (`hop` in `js/player.js`; others get `j`). You can jump onto anything low enough and stand on it: small mushrooms, stones, tables, beds (`js/tops.js`; others get `e`, how high you stand above the ground).
- The guide (goals, glowing ball and light beams) can be turned off with the × on a goal, or under Family. New players have it on.
- Inside a building the camera walks with you and the room fills the whole screen: walls, ceiling and a door around you (`js/island/shells.js`). Training yards are outdoors, with grass, plants and the sky around them.
- The sea (Ethan's pick, 2026-12-31): close to an island you see the sandy bottom with moving light and foam on the beach (`js/island/tide.js`). Every realm has its own color of water.
- Hits (Ethan's pick, 2026-12-31): where a weapon lands, the element of the realm of its owner bursts out: ice, lava, leaves, coins, lightning and so on, and a ribbon follows a blade (`Blow` in `js/island/blow.js`). Everybody sees it. It never changes a hit.
- The stage becomes a realm (Ethan's pick, 2026-12-31): the tiles flip into the ground of a realm and its plants grow along the edge (`js/island/grounds.js`). In a mini game it is the realm of the henchman, or the one the colors of a weapon game belong to. While nobody plays, the temple floor and the ten realms take turns by the shared clock. The Leviathan of the Arena stays exactly as it is.
- Weapons: every realm has ten, five for close up and five for far away (`js/island/arms.js`). Everyone has two free ones, one of each kind. The other eight are welded in the workshop, for 150, 400, 1,000 and 2,500 credits plus resources (`COST`, `NEED`). Only players of that realm can use them. Owned ones are in `my.arms`, the two in use are `my.wn` (close up) and `my.wf` (far away). Others get `wp` (the weapon in your hands) and `wu` (goes up with every use).
- Chat: near you (a bubble over your head with Pip's voice, `bb`, heard within 14 on foot, 30 on ships, 8 in a room) or everyone (the last 8 messages of each player travel in their save, `my.ch`). Always show other players' text with `textContent`. Emotes are `em`: [name, when]. Twelve for everyone and one for each realm; walking stops them.
- Monument (`mon`): a player builds it once, it has no levels and no inside, and it grows with their rank. The statue is their own character in stone (rank 10), bronze, silver, gold and crystal (50). Trophies: a mini game won on hard, the toughest critter of the realm, the Leviathan, and later the toughest fish (`Monument.trophy(2)`). One blessing a day for 20 minutes. Visitors leave a gift once a day. A gift is saved with the giver, never with the owner.
- Trading: the Lantern market lies between the inner islands and the home islands, and everybody may land there. Players offer and ask for anything: goods, food, resources and credits, for everyone or for one player who is there too. Offers also work while the owner is away. Read the top of `js/trade.js` before you change it: it says how an offer can never be taken twice. Goods of other realms are in `my.gd`; nothing costs them yet.
- Daily quests (`js/daily.js`): a board at every dock. Three a day, one easy, one medium and one big, different for every realm, new ones every real day. One swap a day, no streak. A silver chest with 50 credits waits when all three are done; it also gives a treasure map once maps exist. A quest is only offered when its player can do it. Other parts of the game only call `Daily.did('wood', 3)`.
- The Lantern market is a safe place: nobody can be hit there.
- Shipwrecks (`js/wreck.js`): every day another one of three (merchant 60 credits, dragon 90, ghost 150 and 3 scales), at the same place for everyone, shown by bubbles and gulls. Players dive from their ship in a scene of its own, each for their own loot, each thing once a day (`my.wr`). Out of air: they float up and lose what is in the bag, no XP. Better diving gear is sold in the port (`my.dg`). Wrecks give no treasure maps yet.
- Fishing (`js/fishing.js`): one round button (key F) goes to the next thing in your hands with every press (Ethan's rule): weapon for close up, weapon for far away, and on a dock, near the water or on the ship also the fishing rod. Away from the water the rod is put away by itself. Put away in the menu empties the hands. The rod shows in the hand, also for others (`ro`). With the rod out, Cast is there on every dock and on the ship at sea. Players fish from their own ship, never from another boat: they stand at the rail (`deck` finds the place on all 50 ships, `seat` a free view for the camera). W or pushing forward sails on with the rod still out. At sea space is held to aim, and let go to cast. You see your character fish, and so does everybody else (`fs`). One stick does everything (drag anywhere, or W A S D): pull back and let go to cast, drag the bait to make a fish curious, pull back to hook it, reel in while it rests and lean the rod against it while it runs. Pulling hard during a run breaks the line. Shadows show the fish, nothing is luck.
- Which fish swim where (`waters` in `js/fishing.js`, Ethan's rule): in the middle of the world those of every realm; the farther out, the more those of the nearest island; at a dock only the easy and medium ones of that realm; on the outer edges a mix that leans to the nearest islands. Fish at sea are something to look for (Ethan's rule): they swim in schools of 2 to 4 with empty water between them (`schoolIn`), at other places every half hour. Rings on the water show a school from some distance, and the shadows show close by, both only with the rod out. Everybody finds the same fish at the same place and time. Three rods: the first is free and reaches easy fish, the others cost 300 credits from rank 15 (medium) and 1,200 from rank 35 (tough) and have a stronger line (`my.rod`). A caught fish is food, can be sold for 3, 8 or 20 credits, and hangs on the fish wall in the Realm House (`my.fw`).
- The six shops (Ian's descriptions, `js/shops.js`): fish market, butcher shop, bakery, garden, decor shop, and the port on a spot of its own at the dock (plot 13, `PORT` in `js/map.js`). Each has a shopkeeper; walk up to the counter. Visitors may buy, sell and cook too, but daily orders are only for your own shops. The fish market and butcher pay more than the quick sale and cook food for 2, 4 or 6 credits (easy, medium, tough need level 1, 2, 3). Cooked fish makes you 25% faster and cooked food of critters 30% stronger against critters, for 2, 4 or 6 minutes (`my.bo`); never in the Arena, and strength never against players. This is the simple version until Ethan's dishes come.
- Things (`js/things.js`): plants from the garden and furniture from the decor shop, put down with the Decorate button on the own island or in the Realm House (`my.pl`), 10 of each for every level of the shop, 30 at most. The 50 plants are Ian's (`js/island/seeds.js`), five per realm, sold only in that realm's garden. They grow in 45 minutes of the shared clock. Flowers need rank 3, trees 17, glowing ones 34; furniture has its own ranks (`LIST`).
- Rare fish: every realm has one, a golden shadow at a secret place around its island, another one every day (`rareSpot`). Nothing points to it. Needs the strong rod, each player once a day (`my.gf`). It hangs on the fish wall and sells for 60 credits or more.
- Pets (`js/pets.js`): every player has the one wild animal of their own realm. An egg appears near the dock after 3 buildings (`my.pet`). Care on 3 different game days hatches it (one hour each, `Day.number()`; sleeping through the night starts the next one too); it is wild then, and riding makes it tame (next line). Skipping days costs nothing and it never runs away. It grows up in 15 hours of play (teen at 5), only while its player plays, and 1.5 times as fast after its favorite food. Riding a tame one: at every age; faster than running, more so when it is older, a bit slower when hungry (90 minutes of play after a meal). It jumps higher than its player and swims: off the own island, over the sea and onto every open island. Not onto the island of another player without a yes, not into a storm and not to the Arena. Off your own island it waits where you got off, or comes when you call it (Call button). Those with wings glide down after a jump. From teen on it learns one trick in a timing game (3 good rounds). Five free colors. Visitors can pet it. Where it walks follows from the shared clock, so everyone sees the same. Rain-soaked mushrooms, jungle fruit, winter berries, coconuts and fire peppers grow on 3 spots of the islands whose pet loves them.
- Training (`js/training.js`): seven skills, one for each kind of weapon (quick blades, heavy hitters, long reach, throwing, bows and shooters, blasters, magic), each with 10 levels. You raise them with sixty training games (`js/yard/`): at every level of the training yard ten for close range and ten for far range, all completely different (Ethan's rule). They replaced the thirty ways to train. Each gives up to 3 stars (`my.tg`, one digit for each). The master trial is three of those games in a row, one of each level, with two stars in every one; it needs yard level 3 and skill level 5. Passing it masters that skill and unlocks the trick of the realm (`TRICKS`) for those weapons. Skills and tricks only count against critters on your own island, never in the Arena and never against players. They are in `my.sk`: seven times `[level, points, mastered]`. Fighting critters gives no skill points.
- Special attacks of pets (`js/petpower.js`): one for each realm, all ten different, with the Attack button or R while riding, every 5 seconds. They hit critters on your own island, henchmen and other players where players can be hit, never the Leviathan. Half of it goes through a closed shell or shield. Critters leave a rider alone until the pet attacks them. Others see it through `pz`; where a pet waits is `pw`.
- A pet always hatches as a wild baby, for everybody (Ethan). Nobody gets a full grown one; an old test pet (`z`) turns back into a baby when it is read. Hatch in the Reset panel of the owner only makes the egg hatch at once.
- Taming (Ethan's pick, `buck` and `course` in `js/pets.js`), no waiting for days. Step 1, hold on: a wild pet can be ridden right after it hatches, but it runs its own way and kicks; the player leans left or right against the kicks (`#ptame` shows it). Every second gives 1 of 100 trust, 20 seconds at most for each ride, and with more trust it steers better and kicks less. The kicks come in the same order for everybody. Falling off costs nothing. Step 2, the ring course: ride through 8 rings on the own island before the time is up, one of them in the water; then it is tame and gets its name. A wild pet stays at its own island and has no special attack. Ethan did not want a step with wishes. In `my.pet`: `n` is the step, `w` the trust.
- Pet houses: ten designs with three levels (`tools/studio/pethouses.py`, packed by `tools/studio/pack_pethouses.py` as the building `pet`), on a spot of their own next to the Realm House: plot 12 (`PET` in `js/map.js`). It opens with the egg. Until it is built, the button for it is also at the egg, at the door of the Realm House, inside it, and under Family. The egg moves in and is only looked after there. A pet house cannot be a higher level than the Realm House. Level 2 has a bowl for three days of food, also while its player is away (`b` in `my.pet`). Level 3: a present every day, one special good (`p`), and a second trick (`u`, `TRICK2`). Ethan approved all 30 looks, the second tricks and the prices.
- Music follows the place: every realm, the open sea, the Arena, the night and the Leviathan have their own tune. Ethan picked every tune and sound (`assets/audio`); do not swap them without asking. Footsteps, night crickets, wind and a Leviathan roar are left out on purpose. Volume is per device, under Family.
- A weapon is in your hands in the workshop, in the training yard (`js/armory.js`), near critters on your own island, in Arena games made for it, and everywhere else on land when you take it out. In the Arena every weapon is equally strong and equally fast, so it stays fair.
- Bows, slingshots, staffs, horns and the like are used with both hands. Guns, launchers and thrown weapons with one.
- The light outside (version 2): a warm sun, blue light from the sky, and a sky with drifting clouds, the same for everyone (`heaven` in `js/island/setting.js`, colors in `paint` in `js/day.js`). Rooms and the table keep their own light.
- Fog lies on the water under the Sky islands, which float.

- Looks Ethan picked (`js/looks.js`, `js/island/displays.js`): on a computer the Realm banner (menu) and the Realm ribbon (top bar), on a phone One bag (menu) and Floating treasures (top bar). In the shops Collector's cases (costumes), the Floating harbor (ships) and the Showroom (one big name, arrows and one price button, no white card). The pictures in `assets/looks` are made from the game's own models on the branch `pet-ideas` (`tools/studio/pets/look_pictures`).
- Menus: every menu is drawn by `js/menus.js` in the look Showroom, picked by Ethan. His rules: the × is always in the same corner, nobody has to scroll to get out, every menu looks different and shows 3D models of what it is about, and it is easy to read. W A S D and the arrows reach every choice, E, Enter or Space chooses, Esc closes. The pet in a menu moves. Your hero shows what you look at (Ethan's pick): on a round stone they swing the weapon, hold the rod, lift the food or fish over their head, or cheer in new clothes (`data-m="h-..."`, `hero` in `js/menu-models.js`). The buttons of the mini games show the real game, and the chosen one plays as a short film.
- The mini map is the look "Little houses": a plain square with a photograph of the real island, leaning a bit. The game takes it by itself, and again when the island changes, so there are no picture files. A drawing stands in until it is there.

## Decided, not built yet
- The plan, one step per pull request. Done: critters and eating, special goods and trading, daily quests, shipwrecks, fishing, pets, pet houses, the training yard. Ian's 85 mini games together online are done too. Next: the new Leviathan, only when Ethan says so. Until then the Leviathan stays as it is.
- His decisions for every step are in `tools/studio/pets/README.md`. The pets, eggs, critters and fish are designed there in 3D already. Do not design new ones. Make them lighter with a script like `pack_critters.py`.
- Not ready to build: Ethan's own dishes (the shops cook in a simple way until then) and treasure maps (wait for Ian's new gathering islands, because the riddles name things that stand there).
- Every building has a purpose, as the market sells costumes.
- On hold (Ethan): anything that costs goods from other realms. If it comes back, it is only decorations for your own island; buildings, ships and weapons never need them.
- When a mini game starts, the great fangs (the bones around the outside of the Arena) make a dome. Once it is closed, the dome turns into clear hexagons, and then changes into the environment of that mini game, while the tiles of the floor flip over and become its ground. Ethan's idea; build it together with the mini games.
- Agreed duels between players, and more mini games at the Arena. Mini games against foes (`npc`) get their own 50 henchmen, five for each realm. Those are other ones than the four henchmen in the world (pirates, anglerfish, sirens, crabs).

## Saving
- While the game is still being tested, player progress does not have to be carried over when something changes. Ethan decides when that ends.
- `save()` stores progress and where you stand, here and in the shared world. Call it after anything a player earns, spends or builds.
- `GEN` in `js/state.js` is the age of the world. Raising it makes everyone start fresh, so ask Ethan first.
- The owner can reset a realm. That leaves `{rs, t: 0}` as its save, and every save carries the `rs` it started from. A save with an older `rs` is refused, so an open tab cannot bring old progress back. Never drop `rs` when copying a save.
- Coming back puts a player straight into their own realm at the same spot. Never make someone pick again.
- The newest visit to a realm wins. `my.t` must only go up, and an older save never replaces a newer one.
- To test two players on one computer, use a private window for the second one.

## Where things are
| File | What |
|---|---|
| `js/data.js` | Realms, costs, rewards text |
| `js/map.js` | Islands, ground height, roads, docks, building plots, places to gather. No drawing |
| `js/island/kit.js` | Shapes, free models, materials, and joining pieces so phones stay fast |
| `js/island/realms.js` | Colors and names of each realm |
| `js/island/homes.js` | Buildings, plants and rooms: loading, the sharp and light versions, and where you can walk in a room |
| `js/island/shells.js` | Walls, ceiling and door around a room, and what surrounds a training yard |
| `js/island/ship.js` | Ships: loading, prices, strengths, and what damage and repairs cost |
| `js/island/mist.js` | The soft cloud under Sky ships and buildings |
| `js/island/docks.js` | The ten docks of the home islands |
| `js/nest.js` | The pet's bed, bowl and golden statue in the Realm House |
| `js/island/hair.js` | The 22 hairstyles, made from locks of hair on the head, sharp and light, and what shows of them under a hat |
| `js/island/faces.js` | The parts of a face |
| `js/island/people.js` | Player characters: loading, looks, costumes and prices |
| `js/island/look.js` | The detail on buildings: one material (`Homes.mat`) that carves wood, stone and metal, and tiles, leaves and shells that are put on a shape (`COAT` says which part gets what) |
| `js/island/coat.js` | The detail on characters: tufts of hair, fur, feathers and leaves, shade in the folds, and materials |
| `js/island/finery.js` | The 50 extras: shapes, names, ranks and prices |
| `js/extras.js` | Selling and wearing the extras: the figure in the market and the workshop, and the menu |
| `js/island/tide.js` | The water: deep sea and the clear water around the islands |
| `js/island/blow.js` | What bursts out where a weapon lands, and the ribbon behind a blade |
| `js/island/arms.js` | Weapons: loading, prices, how they are held and used, shots and sparks |
| `js/training.js` | The seven weapon skills, the shapes of the targets, and the tricks of the realms |
| `js/ways.js` | The training games: the menu, what is written over a game, stars, rewards and the master trial |
| `js/yard/` | The sixty training games: `yard.js` is their stage and says how to write one, `close.js` and `far.js` have the games. After changing one run `node tools/studio/training_test.js`; with `pictures` it makes `assets/training` for the menu |
| `js/armory.js` | The racks and welding in the workshop, and practice in the training yard |
| `js/island/grounds.js` | The ground and plants of a realm on the stage of the Arena |
| `js/island/arena.js` | The Arena, the stage and its shapes (`SHAPES`), and the whirlpool |
| `js/island/beasts.js` | Shapes of the Leviathan and its henchmen |
| `js/henchmen/` | The 50 mini game henchmen: how to use them is at the top of `henchmen.js`. Per realm one file with moves, lines and game patterns. Moves are written as short rows of poses, and the words for them are listed there too. Only `henchmen.js` is in `index.html`; a realm loads when a game asks for it. Review them at `tools/studio/mini-henchmen.html` |
| `js/island/setting.js` | What surrounds the world: the wooden table or open ocean, and clouds on the map |
| `js/state.js` | Player data and saving |
| `js/world.js` | 3D scene, islands, sea, labels, and what is drawn sharp or light (`detail`) |
| `js/day.js` | Day and night, sleeping and the throne |
| `js/view.js` | Camera, touch and keys, grass around your feet |
| `js/tops.js` | What you can stand on, measured from the shapes themselves |
| `js/player.js` | Walking, sailing, crates and targets |
| `js/island/crowd.js`, `js/island/flags.js` | The people in the stands of the Arena, and the flags of the realms |
| `js/lift.js` | The ride through the whirlpool up to the Arena, and the leap off it |
| `js/path.js` | Finds the way on foot around hills and houses |
| `js/critters.js` | Critters: shapes, where they live, how they fight (the table `K`) and what they give |
| `js/food.js` | Food, health on foot and eating |
| `js/foes.js` | What the Leviathan and henchmen do, and being hurt |
| `js/finds.js` | The treasure chests |
| `js/quest.js` | The goals that teach the game, and the guide light |
| `js/ui.js` | Buttons, panels and messages |
| `js/visit.js` | Asking to land, letting in, inviting over and sending home |
| `js/chat.js` | Talking close by (a bubble with a voice) and the community chat |
| `js/emotes.js` | Emotes: bending arms, faces, and the wheel to choose one |
| `js/minimap.js` | The square map in the top right corner, and the photographs of the islands on it |
| `js/menus.js`, `css/menus.css` | How every menu looks. A panel is still filled with `panel()` and `item()`, but that box is never seen: this file reads it and draws the layout named in the last argument of `panel()`. How to add one is at the top |
| `js/help.js` | The question mark: what it shows in every place, and cutting texts at the `¦` |
| `js/menu-models.js` | The 3D models in the menus: `data-m="b-yard-2"` and the like, listed at the top |
| `js/menu-keys.js` | Going through a menu with the keys |
| `assets/previews/` | A picture and a short film of every mini game while it is played. Made on the branch `pet-ideas` (`tools/studio/pets/look_pictures`). A game without one shows its henchman or the map |
| `js/front.js` | The start page: you and your pet in front of your house |
| `js/looks.js` | The top bar and the menu, for a computer and for a phone |
| `js/island/displays.js` | Glass cases in the market and the basin with ships in the port |
| `js/ranks.js` | XP, ranks, what each rank opens, and the pillar of light |
| `js/monument.js` | The monument: its shapes, statue, gifts, trophies, story and blessings. Packed by `tools/studio/pets/pack_monument.py` |
| `js/trade.js` | The Lantern market and trading. Its shapes and the goods are packed by `tools/studio/pack_market.py`, after `pack_homes.py` |
| `js/fights.js` | Taking out a weapon and hitting other players |
| `js/daily.js` | The daily quests and the quest board |
| `js/wreck.js` | Shipwrecks and diving |
| `js/fishing.js` | Fishing, rods and the fish wall |
| `js/shops.js` | The six shops: prices, cooking, baking, daily orders, diving gear |
| `js/things.js` | Plants and furniture that players put down |
| `js/island/seeds.js` | The shapes of the 50 garden plants |
| `js/pets.js` | Your pet: egg, taming, growing up, riding, its trick and its panel |
| `js/petpower.js` | The special attack of every pet |
| `js/pieces.js` | Loads the models that `tools/studio/pets/pack_pieces.py` packs |
| `js/sound.js` | Music and sounds. `Sound.play('tap')` plays one; most start by themselves when credits, food, health or buildings change |
| `js/owner.js` | The Reset button, only on Ethan's devices, for testing |
| `js/minigames/` | The mini games. `games.js` is the list and the panel to choose one, `foe-games.js` has the games against henchmen |
| `js/minigames/clash/` | 35 weapon games (25 player vs player, 10 alone): the rules in `engine.js`, the games by kind, and drawing in `stage.js`. Test page: `python3 tools/studio/clash_page.py <folder>`. Let computer players try them with `node tools/studio/clash_test.js P02` |
| `js/minigames/rewind.js`, `js/minigames/exact.js` | Playing the games of `versus/` and `clash/` together without waiting for each other, and sums that are the same on every device. Test: `node tools/studio/together_test.js` |
| `js/minigames/big-games.js` | Puts the games of `versus/` and `clash/` in the real game: loading them at the Arena, the card before and after, buttons, pay and best stars |
| `assets/`, `tools/` | Packed models and the scripts that pack them. `assets/beans` is made by `tools/studio/pack.py` `assets/ships` by `tools/studio/pack_ships.py` `assets/homes` by `tools/studio/pack_homes.py` (the six shops by `tools/studio/pack_gameshops.py`), `assets/critters` by `tools/studio/pets/pack_critters.py`, `assets/crowd` by `tools/studio/pack_crowd.py` (after characters, critters or pets changed), `assets/weapons` by `tools/studio/pack_weapons.py` and `assets/henchmen` by `tools/studio/henchmen/build.py`; never edit them by hand |
| `tools/studio/` | How the characters, ships, buildings, plants and rooms are sculpted, and the studio page where Ethan reviews designs |
| `tools/studio/tryout/` | Makes a private test copy of the game (one player, plenty of credits) so Ethan can try something before it goes live |
| `js/net.js` | The only file that talks to Firebase |
| `js/main.js` | Start screen and joining |

## Good to know
- `pos` is the player, `boat` is their ship, `aboard` says if they are on it. Positions with x above 500 are inside a building: `baseOf(x)` gives the realm and `plotOf(x)` the plot.
- Islands are made in their own small units and scaled up by `l.S`. Use `toWorld(l, x, z)` to turn island units into world positions. People are half size outside (`CH`) and full size in rooms.
- Build shapes inside `Kit.make(() => { ... })`. It joins them into one or two pieces. Avoid adding many separate meshes to the scene.
- On the whole map (`far`), `mapK` goes to 1 and `scene.scale.y` makes everything taller. Divide by `scene.scale.y` when turning a world height back into a scene height.
- Things that are close are drawn sharp and the rest light, so phones stay fast. A walk should stay around 600,000 triangles or less (`R.info.render.triangles`).
- Everything that runs in every picture is in the list `PARTS` in `js/player.js`. A mistake in one part is written to the console once and never stops the rest of the game. Add a new part there, not in `loop`.
- The outer five gathering islands are called "Far Timber island" and so on. Use `wildName(l)` for the name of a gathering island.
- `rest` says if you sit or lie (`settle`, `getUp`). Others get `ps` (1 sits, 2 lies) and `py` (how high).
- A color brighter than 1 in `Kit` (`['#ffcf6a', 1.7]`) is a lamp or fire and shines at night.
- Shadows are drawn only when needed. Call `shade()` after changing something that stands still. Moving things use `flat()` and `blob()`.
- Esc leaves a mini game or a training (`OUT` in `js/minigames/games.js`), and E never does: it is a key to play with. Give a new game a button to leave and put its id in that list.
- Explaining something new: put it behind the ?, with `Help.set(view, ...)` for a view of its own, or `tip` in what a menu layout returns. In a message, goal or hint write `Short part¦the rest`: only the part before `¦` is on the screen. A game played alone stands still while `Help.on`. A new view with a × goes in `TOP` in `js/help.js`.
- A new menu: call `panel(title, fill, foot, 'name')`, put `tag(p, 'what it is', {...})` behind each row, and add `L.name` in `js/menus.js`. Without a name it gets the plain layout. Put text from players only through `H`, which keeps it plain text. Check 390x664, 375x553, 844x390 and 1280x800.
- Every mini game puts itself on the list with `Games.add({ id, n, kind, d, stage, open })`; see `js/minigames/games.js`. With one game the stage opens it right away, with more there is a list to search. A game that is played on the stage itself is found with `Games.live()`. They can use `panel`, `item`, `say`, `others`, `my`, `save` and `toast`, as `js/minigames/hex-rush.js` does.

## How to work
1. Never push straight to `main`. Make a branch and open a pull request. Keep each one to one feature.
2. Stay in your area's files. If you must touch another area, say so in the pull request.
3. Plain JavaScript, no build step. The scripts load in order from the list in `index.html`, with the time of the last publish behind their name (`VER`), so browsers never keep old ones. An open game offers an update by itself (`newer` in `js/state.js`), and the start page loads a newer version by itself. The scripts share names, so a name used at the top of one file cannot be reused in another.
4. Phones first: check at 390 px wide, tap targets at least 44 px.
5. Names and numbers from other players are untrusted. Show them with `textContent`, never `innerHTML`.
6. Old saves must keep loading. New player fields need a default in `enter()` in `js/main.js`. Also add them to `share` and `cleanSave` in `js/state.js`.
7. Live values go through `say({...})`. Send final values, not changes. Field names must be under 12 letters.
8. Never commit the family code, the owner key, passwords or keys. Do not loosen `database.rules.json` without asking Ethan.
9. Draw original characters only. No copyrighted characters, music or art.
10. Before opening a pull request, open the game in two browser windows and play one full loop.
