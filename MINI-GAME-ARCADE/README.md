# Mini Game Arcade

A Python mini-arcade with two classic games, built using a proper package architecture.

## Games
- **Stone – Paper – Scissors** — pick your move and face the computer
- **Dice Roll** — both sides roll a die; highest number wins

## Project Structure

```
mini_arcade/
│
├── main.py          # Entry point — menu loop only, no game logic
└── games/
    ├── __init__.py  # Exposes play_sps and play_dice
    ├── sps.py       # Stone – Paper – Scissors logic
    └── dice.py      # Dice Roll logic
```

## How to Run

```bash
python main.py
```

> Requires Python 3.6+. No external libraries needed.

## Features
- Infinite `while True` menu loop
- All game logic isolated inside the `games/` package
- Clean separation of concerns — `main.py` only handles navigation
- Input validation with helpful error messages
- Random results via Python's `random` module
