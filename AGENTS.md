# Blocks: agent entry file

An ad-free block puzzle game for the browser. It installs on Android from Chrome and plays offline. What leaves this repo is a folder of static files that any HTTPS host can serve.

## Where things live

| Path | What it holds |
|---|---|
| `index.html` | the whole game: markup, styles and script in one file |
| `manifest.json` | install details: app name, colours, icons |
| `sw.js` | service worker: caches every file so the game runs offline |
| `icon-192.png`, `icon-512.png` | app icons, generated: do not edit by hand |
| `_tools/make_icons.py` | draws the icons |
| [README.md](README.md) | for people: what the game is |

## Route by task

| If the task is about | Go to |
|---|---|
| look, layout, colours | `<style>` in `index.html` |
| shapes, dealing, scoring, line clears | `BASE`, `deal`, `drop` in `index.html` |
| dragging pieces | `drag` in `index.html` |
| confetti, score pop-up, losing sequence | `confetti`, `popup`, `gameOver` in `index.html` |
| the Play again dialog | `<dialog id="over">` and `gameOver` in `index.html` |
| best score storage | `store` in `index.html`, key `blocks-best` |
| debug buttons | the `// DEBUG MENU` block at the end of the script: delete the block to remove them |
| app name, icon, install behaviour | `manifest.json`; redraw icons with `python _tools/make_icons.py` |
| offline behaviour | `sw.js` |
| adding a file the game loads | also add it to `FILES` in `sw.js`, or it will be missing offline |

## Run and check

- Run `python -m http.server 8000` from the repo root, then open `http://localhost:8000`.
- The service worker is skipped on `localhost` so edits show on refresh. To test install and offline play on this machine, open `http://127.0.0.1:8000` instead.
- A phone on the same Wi-Fi can play at `http://<PC-IP>:8000` but cannot install from there: install needs HTTPS.
- There is no test suite. Check a change by playing it: place a piece, clear a line, then use the debug buttons for a combo, a loss and a new high score.

## Rules

- No build step, no dependencies, no ads, no network calls after the first load.
- The game is original work in the block puzzle genre. Do not copy the name, art, sounds or look of an existing game.
- Not hosted anywhere yet. Do not turn on GitHub Pages or any other hosting unless the owner asks.
- This repo is one folder, so this file is its only contract and there are no per-folder `CONTEXT.md` files. Add them if the game is ever split into folders.
