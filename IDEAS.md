# Ten Realms game ideas

A copy of the family's ideas document, for whoever builds the next thing. The document itself is where ideas are added first: https://claude.ai/artifact/U3PK3oYVhVYZhZ5HT6RKYf (private: Ian shares it). Copied on 26 December 2026.

## To-do list

- [ ] Rename the town hall to Realm House in all ten realms
- [ ] Add character levels and XP, with new shop items unlocked at higher levels
- [ ] Add fishing (the fish market and rare catches need it)
- [ ] Add land animals (the butcher shop needs them)
- [ ] Finish the weapons (the training yard needs them; Ethan is working on them now)
- [ ] Build the port, then move ship sales there from the market
- [ ] Change the market so it sells only clothes
- [ ] Build the fish market, butcher shop, bakery, garden and decor shop
- [ ] Add food boosts for cooked fish, meat and bread
- [ ] Add daily orders at the fish market, butcher shop and bakery
- [ ] Add the 50 realm seeds to the game

## Buildings already in the game

| Building | What players do there | What needs to change |
|---|---|---|
| Realm House (was town hall) | Sleep, sit on the throne and customize their appearance | Call it Realm House in all ten realms. This replaces each realm's own name, such as Elder Mushroom, Pagoda and Longhouse. Only the name changes, not the building. The names are in `HALL` in `js/island/realms.js` |
| Workshop | Weld weapons or buy them | Nothing yet |
| Market | Buy ships and costumes | Sell only clothes; ships move to the port |
| Training yard | Train with weapons | Waiting on the weapons Ethan is making |
| Monument | Nothing to do; it is a decorative statue | Nothing yet |

## New buildings

### Fish market
Players bring in fish they caught. They pay the shop to filet and cook the fish, or sell the fish to the shop for credits. Needs fishing in the game first.

### Butcher shop
This works like the fish market, but for land animals. Players pay the butcher to cut and cook the meat, or sell it for credits. Needs land animals in the game first.

### Bakery
Players bring wheat collected from the farm island and pay the baker to turn it into bread. They can then eat the bread.

### The port
A little stand at the player's dock, with a man who sells ships. It takes over ship sales from the market.

### Garden
Players buy seeds to plant as decoration on their island, plants for their Realm House, and pots for planting seeds, on the island or in the Realm House.

### Decor shop
Players buy furniture for the Realm House and decorations for outside.

## Food, levels and rewards

- **Food boosts:** each cooked food helps the player in a different way. For example, fish could add swim speed, meat could add strength and bread could restore health.
- **XP and levels:** players earn XP from fishing, farming, training, exploring and winning mini games. Higher levels open new ships, clothes, furniture and seeds in the shops.
- **Rare catches:** each realm has one rare fish. Players can sell it for extra credits or mount it on their Realm House wall.
- **Daily orders:** the fish market, butcher shop and bakery each post one request a day. Filling it pays extra credits.

## Arena, mini games and henchmen

- **Arena:** the new arena replaces the old one in the same spot and looks like a dark Leviathan temple. It has one stage that transforms for each mini game. The bones around the outside generate a dome, which changes the inside to match that mini game's environment.
- **Mini games:** the starting goal is 100. 50 player vs NPC, each starring one or more of the same henchmen; 25 player vs player (free-for-all, teams, one-on-one duels and one against everyone); 25 individual. The list is a spreadsheet: https://claude.ai/artifact/BMqR7UDpVspyZz33k3M8YX
- **Henchmen:** 50, five per realm. All are intimidating and menacing, with many moves each. Their bodies should not squash or compress when they move. Each one gets a character design, an in-game model, a personality with lines, and difficulty levels.

## Realm seeds

Each realm has five seeds of its own, so an island garden shows where its owner has been. Every seed has its own packet and four stages: packet, sprout, half grown and fully grown. The shapes are in `tools/studio/seeds`; open `index.html` there to see them.

| Realm | Seed | What it grows into |
|---|---|---|
| Mushroom forest | Glowcap | Small mushrooms that light up at night |
| Mushroom forest | Giant redcap | A red, white-spotted mushroom as tall as a tree |
| Mushroom forest | Fairy ring | A circle of tiny white mushrooms |
| Mushroom forest | Moss puff | A round, soft green cushion |
| Mushroom forest | Moonbell | Drooping purple bells on a curled stem |
| Greek and Roman | Laurel | A neat bush with shiny leaves |
| Greek and Roman | Grapevine | A vine with purple grapes on a wooden frame |
| Greek and Roman | Pomegranate | A small tree with bright red fruit |
| Greek and Roman | Acanthus | Big curly leaves with a tall flower spike |
| Greek and Roman | Golden apple | A small tree with shining gold apples |
| Chinese temple | Lotus | A pink flower in a bowl of water |
| Chinese temple | Plum blossom | A dark, twisted tree with pink flowers |
| Chinese temple | Chrysanthemum | Round gold flowers with many petals |
| Chinese temple | Wisteria | Long purple flowers hanging from a frame |
| Chinese temple | Lantern plant | Orange pods that glow like paper lanterns |
| Jungle | Orchid | Bright spotted flowers on an arching stem |
| Jungle | Snapping flytrap | A giant flytrap that snaps shut when players pass |
| Jungle | Banana plant | Wide leaves with bunches of bananas |
| Jungle | Cacao tree | A small tree with orange pods on its trunk |
| Jungle | Pitcher plant | Tall green and red cups with lids |
| Desert | Aloe | A cluster of thick, pointed leaves |
| Desert | Desert rose | A fat trunk topped with pink flowers |
| Desert | Prickly pear | Flat cactus pads with red fruit |
| Desert | Dragon tree | A tree shaped like an open umbrella |
| Desert | Night star cactus | A tall cactus whose white flowers open at night |
| Viking | Frost lily | Pale blue flowers edged with ice |
| Viking | Snowdrop | Small white flowers that hang down |
| Viking | Rowan | A thin tree with bright red berries |
| Viking | Rune oak | An oak with glowing runes in its bark |
| Viking | Wolf thistle | A tall, spiky purple thistle |
| Pirate cove | Hibiscus | A bush with large red flowers |
| Pirate cove | Pineapple | A spiky plant with one pineapple on top |
| Pirate cove | Sea grape | A round-leaved bush with purple fruit |
| Pirate cove | Skull orchid | White flowers that look like tiny skulls |
| Pirate cove | Doubloon tree | A small tree with round leaves like gold coins |
| Volcano forge | Fire lily | Red and orange flowers shaped like flames |
| Volcano forge | Lava vine | A black vine with glowing orange cracks |
| Volcano forge | Ash fern | Gray leaves that drop soft ash |
| Volcano forge | Obsidian thorn | A bush of shiny black glass spikes |
| Volcano forge | Smoke poppy | A dark red flower that puffs smoke |
| Sky islands | Cloud cotton | A plant topped with small floating clouds |
| Sky islands | Star jasmine | A vine with star flowers that twinkle at night |
| Sky islands | Rainbow tulip | A tulip whose petals slowly change color |
| Sky islands | Wind chime willow | A willow whose leaves ring in the wind |
| Sky islands | Balloon flower | Round blue buds that float on strings |
| Undersea | Pearl lily | A shell-shaped flower with a pearl inside |
| Undersea | Sea fan | A wide, flat purple fan |
| Undersea | Bubble bush | A round bush that blows bubbles |
| Undersea | Jelly bloom | A glowing flower that drifts like a jellyfish |
| Undersea | Starfish fern | A teal fern with starfish on its leaves |
