# Woodpecker Chess Trainer

A lightweight, open-source **Python chess puzzle trainer** for practicing the **Woodpecker Method** with Lichess puzzles. Train chess tactics with spaced repetition: solve puzzles, track your progress locally, and repeat the puzzles you solved over progressively shorter training cycles.

This command-line chess training app runs with Python 3.10+ and has no third-party package dependencies.

## Features

- Practice chess tactics using a local CSV puzzle set sourced from Lichess.
- Follow a six-cycle Woodpecker Method schedule, from four weeks down to one day.
- Resume a training session from your saved puzzle progress.
- Open each puzzle directly on Lichess.
- Keep training-cycle progress locally in `historial_ciclos`.

## How the Woodpecker Method works

The Woodpecker Method is a spaced-repetition approach to chess puzzles:

1. Start a training cycle and solve as many puzzles as possible during the allotted time.
2. In the next cycle, repeat only the puzzles solved in the previous cycle, over a shorter period.
3. Continue repeating the set at shorter intervals until the final cycle is complete.

| Cycle | Duration |
| --- | --- |
| 1 | 4 weeks |
| 2 | 2 weeks |
| 3 | 1 week |
| 4 | 6 days |
| 5 | 3 days |
| 6 | 1 day |

## Requirements

- Python 3.10 or newer
- `filtered_puzzles.csv` in the repository directory

No third-party Python packages are required.

## Run

From the repository directory, run:

```bash
python main.py
```

The menu lets you create a new training cycle, resume the current cycle, or quit. Creating a new cycle resets saved progress; the program asks for confirmation first.

During a session, the program displays each puzzle's number, Elo rating, themes, and Lichess link. Press Enter to continue or enter `q` to save progress and end the session.

## Puzzle data and progress

`filtered_puzzles.csv` contains the puzzle IDs, ratings, and themes used by the trainer. Puzzle IDs are turned into direct Lichess training links. Training progress is saved locally in `historial_ciclos`; neither file should contain personal information in a contribution.

## Contributing

Contributions are welcome! Bug fixes, tests, documentation improvements, and ideas for improving the training experience are all appreciated. If you have a larger change in mind, open an issue first so we can discuss the approach.

1. Fork the repository and create a branch for your change.
2. Keep the change focused and explain why it is useful.
3. Run `python main.py` and manually check the affected flow. Automated tests are not set up yet.
4. Open a pull request with a concise summary and steps to verify it.

Please do not commit personal training progress or unrelated generated files.

## Project files

- `main.py` — application entry point and main menu flow
- `menu.py` — terminal menu and confirmation prompts
- `administrador_ciclos.py` — cycle management, saved progress, and puzzle sessions
- `filtered_puzzles.csv` — puzzle set used for training
