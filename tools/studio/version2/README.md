# Version 2: ideas for how the game could look next

The page "Ten Realms version 2" shows four ideas for each part of the game next to how it looks now, in all ten realms. Nothing here is loaded by the game.

- `page/hero.js` is the look itself: `Hero.dress(shape, slots, colors, {level: 2})` gives any model of the game carved wood, stone, cloth and shining gold, soft shade in the folds, and leaves, tiles, fur or scales by the name of the part. The game's files stay as they are.
- `page/models.js` and `folk.js` read the game's files. `folk.js` also adds knees, elbows and a turning head to the people.
- `page/beasts.js` reads Ian's heroic pets. `gear.js` has shapes for armor and crests. `cast.js` puts the people together, with their movements: detailed hair and the original clothes, no cloaks or extras (Ethan, 2026-12-31). `extras.js` has the pieces to buy, five for each realm, with a rank and a price (proposals). Mushroom caps are smooth, without leaves on top (Ethan, 2026-12-31): kind 8 in `hero.js`.
- `page/places.js` is buildings, islands, ships and critters. `sea.js`, `hits.js`, `menus.js` (menus and the whole island) are the other parts.
- `page/words.js` holds all words, options and the list of what was found. `page/page.js` is the page.

Build it: `sh build.sh <Ian's heroic page, built> <new folder>`. Ian's pets come from the branch `pets-upgrade` (`tools/studio/pets/upgrade/heroic`), which is only read. Publish the folder as it is.

Before any of this goes into the game: phones need fewer leaves and blades of grass (`most`, `q`), and it was never tried on a real phone.
- Ethan, 2026-12-31: the picks marked "My pick" are approved for every tab but characters (those are still open, piece by piece). The cloud ship is real mist (`mist` in `page/places.js`), not balls.
- Ethan, 2026-12-31: pieces that are armor are sold in the workshop, clothes and the rest in the market. The sorting is `ARMOR` in `page/extras.js`.
