# Made in discord.gg/codeshare · astra-dev.com.tr
import unittest
from sudoku import parse, solve, conflicts

P = "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"


class TestSudoku(unittest.TestCase):
    def test_solves(self):
        g = parse(P)
        self.assertTrue(solve(g))
        self.assertEqual(conflicts(g), [])
        self.assertTrue(all(all(row) for row in g))

    def test_conflict(self):
        g = parse("55" + "." * 79)
        self.assertTrue(conflicts(g))


if __name__ == "__main__":
    unittest.main()
