# Blocks

A block puzzle game for the browser with no ads, no account and no tracking.

Drag pieces onto an 8x8 board. Fill a whole row or column to clear it. The game ends when no piece fits, so the goal is to beat your best score.

It was made because ad-heavy puzzle games keep interrupting play. This one installs to an Android home screen and then works with no internet.

## Features

- Three pieces at a time, 37 shapes
- Extra points for clearing several lines in one move
- Best score saved on the device
- Game in progress saved after every move
- Start page with the best score and a sound toggle
- Sounds made by the browser: no audio files
- Works offline after the first visit
- Plain HTML, CSS and JavaScript: no build step, no dependencies

## Install on Android

The game is not hosted yet, so there is no link to install from. Once it is on an HTTPS address:

1. Open the address in Chrome on the phone.
2. Tap the menu (three dots), then **Add to Home screen**, then **Install**.
3. Open **Blocks** from the home screen.

After that first visit the game is stored on the phone and plays without internet. The best score is stored on the phone too, so clearing Chrome's site data resets it.

## Run it on a computer

You need Python 3, or any other static file server.

```
git clone https://github.com/scrollloack/block-game.git
cd block-game
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Contributing

Changes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to set up, check a change and send it.

## License

[MIT](LICENSE)
