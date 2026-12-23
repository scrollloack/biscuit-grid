# Contributing to Biscuit Grid

Thanks for wanting to help. This is a small project, so the process is short.

## Set up

There is nothing to install or build.

```
git clone https://github.com/scrollloack/biscuit-grid.git
cd biscuit-grid
python -m http.server 8000
```

Open `http://localhost:8000`. Edit a file, then refresh the page.

Two addresses behave differently on purpose:

- `http://localhost:8000` skips the offline cache, so your edits show on refresh.
- `http://127.0.0.1:8000` uses the offline cache. Use it to test install and offline play. After an edit, reload twice: the first reload fetches the new files, the second one shows them.

A phone on the same Wi-Fi can play at `http://<your-PC-IP>:8000`. It cannot install from there, because install needs HTTPS.

## Check your change

There is no test suite. Play the game before you send a change:

1. Place a piece and clear a line.
2. Add `?debug` to the address (`http://127.0.0.1:8000/?debug`) to show the debug buttons at the bottom: **Combo**, **Lose** and **Record** (a loss with a new high score).
3. Try it at phone size. In Chrome or Edge, press F12 and switch on the device toolbar.

## Ground rules

- No ads, no trackers and no network calls after the first load.
- No dependencies and no build step. The game stays plain HTML, CSS and JavaScript.
- Original work only. Do not copy the name, art, sounds or look of an existing game.
- If you add a file the game loads, add it to `FILES` in `sw.js`. Otherwise it is missing offline.
- Do not edit the icons by hand. Change `_tools/make_icons.py` and run `python _tools/make_icons.py`.

## Send a change

1. For anything larger than a small fix, open an issue first and describe the idea.
2. Fork the repo and make your change on a branch.
3. Open a pull request. Say what you changed and how you checked it.

By contributing, you agree that your work is released under the [MIT License](LICENSE).
