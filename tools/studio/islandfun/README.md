# Island fun workshop

A page where Ethan perfects the fun things on the home islands: 20 things (ten ways to move, high places, villagers, birds, puddles, the bell, pots, the race and the three surprises), each in 3D on the real island, as it is now and in two new versions, and for the ten ways to move a third one that is a new idea (option C, `page/moves-4.js`, can be kept next to one of the others), with what it is for and how to use it. Ethan keeps choices and pastes them back.

- Artifact (private): https://claude.ai/artifact/5bEAV43b5qb5aPidAzMQ18
- Build: `python3 tools/studio/islandfun/build.py <folder>`. It starts from the test copy (`tools/studio/tryout`) of this branch. Publish at most 64 MiB in one go.
- `page/stage.js` is the stage: people, poses, paths, sparks, the camera. The scenes are in `moves-1.js`, `moves-2.js`, `moves-3.js` and `life.js`. Every scene is worked out from the time alone, so it can be slowed down and moved back and forth.
- `page/words.js` holds all texts: the versions, what each thing is for and how it is used. The first choice is the suggestion.
- `page/ui.js`, `page.css` and `page.html` are the page around it.

Nothing here is in the game. What Ethan keeps gets built on the branch `island-moves` (pull request 94).
