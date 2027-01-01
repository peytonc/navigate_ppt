"""Check the T40 thresholds and the constructed metric with exact integers."""

from itertools import combinations
from math import gcd

from checker import Checker
from core import BERGGREN, mat_vec


def check_metric(chk, triple, rows, width, spread):
    # Scale all distances by 9 so heights and the row adjustment are integral.
    heights = [3 * cost for cost in rows]
    delta = 2 * (3 * width - spread)
    d = [[0] * 9 for _ in range(9)]
    for u, v in combinations(range(9), 2):
        i, j = divmod(u, 3)
        k, l = divmod(v, 3)
        h, g = heights[i], heights[k]
        length = abs(h - g) if j == l else h + g
        d[u][v] = d[v][u] = length + (delta if i != k else 0)
        chk.check(d[u][v] > 0, f"distinct vertices at {triple}, {u}, {v}")

    for u, v, w in combinations(range(9), 3):
        sides = d[u][v], d[v][w], d[w][u]
        chk.check(2 * max(sides) <= sum(sides),
                  f"triangle inequality at {triple}, {u}, {v}, {w}")

    for i in range(3):
        row = sum(d[3 * i + j][3 * i + k] for j, k in combinations(range(3), 2))
        col = sum(d[3 * j + i][3 * k + i] for j, k in combinations(range(3), 2))
        chk.check(row == 18 * rows[i], f"row {i} at {triple}")
        chk.check(col == 18 * width, f"column {i} at {triple}")


def test_t40(cfg):
    chk = Checker("T40")
    for a, b, c in ((195, 748, 773), (627, 364, 725)):
        chk.check(a*a + b*b == c*c and gcd(a, b) == 1 and a + b + c == 1716,
                  f"introductory triple {(a, b, c)}")

    # Include a boundary grid, a strictly feasible grid and an infeasible grid.
    level = [(3, 4, 5), (21, 20, 29), (119, 120, 169)]
    for depth in range(cfg.depth + 1):
        following = []
        for triple in level:
            kids = [mat_vec(BERGGREN[g], triple) for g in "ABC"]
            rows = [sum(child) for child in kids]
            spread = max(rows) - min(rows)
            width = sum(triple)
            short, long = sorted(triple[:2])
            chk.check(spread == 10 * long, f"row range at {triple}")
            chk.check((spread <= 3 * width) == (21 * short >= 20 * long),
                      f"compatibility at {triple}")
            chk.check(4 * spread**2 > 27 * width**2, f"Euclidean bound at {triple}")
            if spread <= 3 * width:
                check_metric(chk, triple, rows, width, spread)
            if depth < cfg.depth:
                following.extend(kids)
        level = following
    chk.finalize()
