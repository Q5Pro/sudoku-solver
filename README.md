# sudoku-solver

Sudoku solver using backtracking with constraint propagation.

## Features

- Reads 9x9 puzzles from a file or one 81-char line (`.` or `0` for blanks)
- Picks the most constrained cell first for fast solving
- Validates puzzles and reports conflicts
- Pretty-printed grid output

## Usage

```bash
python sudoku.py puzzle.txt
python sudoku.py --inline 53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79
python sudoku.py puzzle.txt --check
```

## License

MIT — see [LICENSE](LICENSE).

---

Made in discord.gg/codeshare · astra-dev.com.tr
