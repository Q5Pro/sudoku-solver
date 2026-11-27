#!/usr/bin/env python3
# Made in discord.gg/codeshare · astra-dev.com.tr
"""Backtracking Sudoku solver with most-constrained-cell heuristic."""
import argparse
import sys

DIGITS = set("123456789")


def parse(text):
    body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
    chars = [c for c in body if c in "0123456789."]
    if len(chars) != 81:
        raise ValueError(f"expected 81 cells, got {len(chars)}")
    return [[0 if c in ".0" else int(c) for c in chars[r * 9:(r + 1) * 9]] for r in range(9)]


def candidates(g, r, c):
    used = set(g[r]) | {g[i][c] for i in range(9)}
    br, bc = 3 * (r // 3), 3 * (c // 3)
    used |= {g[i][j] for i in range(br, br + 3) for j in range(bc, bc + 3)}
    return [d for d in range(1, 10) if d not in used]


def conflicts(g):
    errs = []
    for r in range(9):
        for c in range(9):
            v = g[r][c]
            if not v:
                continue
            g[r][c] = 0
            if v not in candidates(g, r, c):
                errs.append((r + 1, c + 1, v))
            g[r][c] = v
    return errs


def solve(g):
    best, best_opts = None, None
    for r in range(9):
        for c in range(9):
            if g[r][c] == 0:
                opts = candidates(g, r, c)
                if not opts:
                    return False
                if best_opts is None or len(opts) < len(best_opts):
                    best, best_opts = (r, c), opts
    if best is None:
        return True
    r, c = best
    for d in best_opts:
        g[r][c] = d
        if solve(g):
            return True
    g[r][c] = 0
    return False


def show(g):
    for r in range(9):
        if r and r % 3 == 0:
            print("------+-------+------")
        row = ""
        for c in range(9):
            if c and c % 3 == 0:
                row += "| "
            row += (str(g[r][c]) if g[r][c] else ".") + " "
        print(row.rstrip())


def main():
    ap = argparse.ArgumentParser(description="Solve a Sudoku puzzle")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--inline")
    ap.add_argument("--check", action="store_true", help="only validate")
    a = ap.parse_args()
    try:
        text = a.inline if a.inline else open(a.file, encoding="utf-8").read()
        g = parse(text)
    except (TypeError, OSError, ValueError) as e:
        print(f"error: {e}")
        return 1
    errs = conflicts(g)
    if errs:
        for r, c, v in errs:
            print(f"conflict: {v} at row {r}, col {c}")
        return 1
    if a.check:
        print("puzzle is valid")
        return 0
    if solve(g):
        show(g)
        return 0
    print("no solution")
    return 1


if __name__ == "__main__":
    sys.exit(main())
