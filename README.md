# Ten Realms

An online board-game world for the family. No dice. Pick a realm, win credits in mini games, gather resources, build a base.

## Set up the shared world (one time, about 10 minutes)

1. Go to https://console.firebase.google.com and create a project. Google Analytics is not needed. Stay on the free Spark plan.
2. Open **Realtime Database** and create a database in **locked mode**.
3. On the **Rules** tab, replace everything with the contents of `database.rules.json` and publish.
4. On the **Data** tab, add a key named `codes`. Under it, add your family code as the key with the value `true` (a true/false value, not text). Use lowercase words joined by dashes, at least four random words. Anyone who has this code can play and change saves.
5. Copy the database address from the top of the Data tab into `js/config.js`.
6. In this GitHub project, open **Settings > Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`.

The game is then at `https://<github-name>.github.io/ten-realms/`. Send the family that link and the code. Adding `#your-code` to the end of the link fills the code in.

**Never put the family code in any file here.** This project is public.
To change the code, add a new one under `codes` and delete the old one. A new code starts a new, empty world.

## Run it on a computer

    python3 -m http.server 8000

Then open http://localhost:8000. Without a database address it runs in practice mode.
