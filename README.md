# Woodpecker Chess Trainer

A small command-line tool for chess puzzle training using the **Woodpecker Method** and a puzzle set from [Lichess](https://lichess.org/training/dashboard/30/dashboard).

## How it works

The Woodpecker Method is a type of spaced repetition for chess puzzles:

1. Start a new training cycle and solve as many puzzles as possible during the allotted time.
2. Complete the cycle and begin the next cycle with fewer days and only the puzzles solved in the previous cycle.
3. Continue repeating the set at shorter intervals until the final cycle is finished.

The included cycle schedule is:

| Cycle | Duration |
| --- | --- |
| 1 | 4 weeks |
| 2 | 2 weeks |
| 3 | 1 week |
| 4 | 6 days |
| 5 | 3 days |
| 6 | 1 day |

Training progress is saved locally in `historial_ciclos`, including the cycle number, start and end dates, and the number of solved puzzles.

## Requirements

- Python 3.10 or newer
- A CSV puzzle file named `filtered_puzzles.csv`

The repository does not require third-party Python packages.

## Run

From the repository directory:

```bash
python main.py
```

The menu lets you:

- Create a new training cycle
- Resume the current training cycle
- Quit the program

Creating a new training cycle resets the saved progress. The program asks for confirmation before doing so.

## Training session

During a session, the program displays the puzzle number, Elo rating, themes, and a direct Lichess link:

```text
Puzzle 1/200 | Elo: 1491 | Theme: advantage/endgame/short
Link: https://lichess.org/training/0000D
```

Press Enter to continue to the next puzzle, or enter `q` to save your progress and finish the session.

## Puzzle data

`filtered_puzzles.csv` contains the puzzle IDs, ratings, and themes used by the trainer. Each puzzle ID is converted into a Lichess training URL by `administrador_ciclos.py`.

## Files

- `main.py` — application entry point and main menu flow
- `menu.py` — terminal menu and confirmation prompts
- `administrador_ciclos.py` — cycle management, saved progress, and puzzle sessions
- `filtered_puzzles.csv` — puzzle set used for training
