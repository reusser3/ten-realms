# Rules for anyone working on this game (Claude, Codex or a person)

## The game
- Up to 10 family members, one realm each. Everyone plays for themselves; some mini games may use teams.
- No dice and no luck deciding results. Mini games must be fair: same challenge for every player.
- Loop: mini games give credits, credits gather resources, resources build and upgrade bases.
- Playing alone must always be able to earn credits, but less than playing together.
- Open world: go anywhere, except into another player's base without an invite.
- The world never ends. Track wins, renown and best scores.
- Player battles are agreed duels only. The loser gives up some resources.
- The main enemy is the Leviathan (may change). Everyone fights it together now and then; solo players can fight its scouts.
- Seasons change only how the world looks.

## Where things are
| File | What |
|---|---|
| `js/data.js` | Realms, costs, rewards text, seasons |
| `js/map.js` | Hex map and building plots |
| `js/state.js` | Player data and saving |
| `js/models.js` | 3D looks of realms, buildings, characters |
| `js/world.js` | 3D scene |
| `js/player.js` | Movement and camera |
| `js/ui.js` | Buttons and panels |
| `js/minigames/` | One file per mini game |
| `js/net.js` | The only file that talks to Firebase |
| `js/main.js` | Start screen and joining |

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
