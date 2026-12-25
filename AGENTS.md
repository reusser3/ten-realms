# Rules for anyone working on this game (Claude, Codex or a person)

## The game
- Up to 10 family members, one realm each. Everyone plays for themselves; some mini games may use teams.
- No dice and no luck deciding results. Mini games must be fair: same challenge for every player.
- Loop: mini games give credits, credits gather resources, resources build and upgrade bases.
- Playing alone must always be able to earn credits, but less than playing together.
- Open world: go anywhere, except into another player's base without an invite.
- The world never ends. Track wins, rank and best scores.
- Player battles are agreed duels only. The loser gives up some resources.
- The main enemy is the Leviathan (may change). Everyone fights it together now and then; solo players can fight its scouts.
- Seasons change only how the world looks.

## The world now
- A wooden tray of sea with the Arena in the middle, five small islands to gather on, ten home islands, and five more islands that rise when the family has 8 building levels.
- Everyone starts with a level 1 ship and an empty island, and builds everything on it. Plot 0 on the hill is only for the great hall. Buildings have levels 1 to 3 and can be entered.
- Gathering costs credits and fills the ship's hold. Resources count only after unloading at home.
- Home islands are invite only. Nobody can land on an owned island without an invite.
- Look: a handmade tabletop model. Each realm has its own buildings, plants, clothes, rooms and ship.
- Ships have five parts, level 1 to 10: hull, sails (speed), cargo (hold size), weapons (range), figurehead (looks only). The whole ship also changes at ship level 5 and 10 (the average of the parts).
- Money is called credits. A player's level is called rank.
- Crates and target rafts are separate for every player, so nobody races for them.

## Decided, not built yet
- One special good that only each realm makes, and trading. Big upgrades should need goods from other realms.
- Leviathan scales from fighting the Leviathan. It only swims by for now, and the hull does nothing yet.
- Agreed duels between players, and more mini games at the Arena.

## Saving
- `save()` stores progress and where you stand, here and in the shared world. Call it after anything a player earns, spends or builds.
- Coming back puts a player straight into their own realm at the same spot. Never make someone pick again.
- The newest visit to a realm wins. `my.t` must only go up, and an older save never replaces a newer one.
- To test two players on one computer, use a private window for the second one.

## Where things are
| File | What |
|---|---|
| `js/data.js` | Realms, costs, rewards text, season names |
| `js/map.js` | Islands, ground height, docks, building plots, places to gather. No drawing |
| `js/island/kit.js` | Shapes, free models, materials, and joining pieces so phones stay fast |
| `js/island/realms.js` | Each realm's ground, plants and buildings |
| `js/island/rooms.js` | The inside of buildings |
| `js/island/ship.js` | Ships: parts, levels and each realm's look |
| `js/island/people.js` | Player characters and the Leviathan |
| `js/island/setting.js` | What surrounds the world: the wooden table or open ocean, and clouds on the map |
| `js/state.js` | Player data and saving |
| `js/world.js` | 3D scene, sea, seasons, labels |
| `js/player.js` | Walking, sailing, camera, crates and targets |
| `js/ui.js` | Buttons and panels |
| `js/minigames/` | One file per mini game |
| `assets/`, `tools/` | Packed free models and the script that packs them |
| `js/net.js` | The only file that talks to Firebase |
| `js/main.js` | Start screen and joining |

## Good to know
- `pos` is the player, `boat` is their ship, `aboard` says if they are on it. Positions with x above 500 are inside a building: `baseOf(x)` gives the realm and `plotOf(x)` the plot.
- Build shapes inside `Kit.make(() => { ... })`. It joins them into one or two pieces. Avoid adding many separate meshes to the scene.
- On the whole map (`far`), `mapK` goes to 1 and `scene.scale.y` makes everything taller. Divide by `scene.scale.y` when turning a world height back into a scene height.
- Shadows are drawn only when needed. Call `shade()` after changing something that stands still. Moving things use `flat()` and `blob()`.
- Mini games open from the Arena with `lobby()`. They can use `panel`, `item`, `say`, `others`, `my`, `save` and `toast`, as `js/minigames/hex-rush.js` does.

## How to work
1. Never push straight to `main`. Make a branch and open a pull request. Keep each one to one feature.
2. Stay in your area's files. If you must touch another area, say so in the pull request.
3. Plain JavaScript, no build step. The scripts load in order from `index.html` and share names, so a name used at the top of one file cannot be reused in another.
4. Phones first: check at 390 px wide, tap targets at least 44 px.
5. Names and numbers from other players are untrusted. Show them with `textContent`, never `innerHTML`.
6. Old saves must keep loading. New player fields need a default in `enter()` in `js/main.js`. Also add them to `share` and `cleanSave` in `js/state.js`.
7. Live values go through `say({...})`. Send final values, not changes. Field names must be under 12 letters.
8. Never commit the family code, passwords or keys. Do not loosen `database.rules.json` without asking Ethan.
9. Draw original characters only. No copyrighted characters, music or art.
10. Before opening a pull request, open the game in two browser windows and play one full loop.
