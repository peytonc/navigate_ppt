"""Classify complete layer pairs by checking every constituent row-cost range."""

from itertools import combinations

from checker import Checker
from core import BERGGREN, GEO_ROOT, mat_vec


def test_t44(cfg):
    chk = Checker("T44")
    for root in (GEO_ROOT, (5, 12, 13), (15, 8, 17), (21, 20, 29), (119, 120, 169)):
        short, long = sorted(root[:2])
        levels = [{"": root}]
        for n in range(1, max(3, cfg.depth) + 1):
            # Only parents up to depth n-1 are needed. T38 removes the final suffix.
            if n > 1:
                levels.append({
                    path + move: mat_vec(matrix, parent)
                    for path, parent in levels[-1].items()
                    for move, matrix in BERGGREN.items()
                })
            shared = set()
            for i, j in combinations(range(n), 2):
                feasible = True
                grid_count = 0
                for prefix, triple in levels[i].items():
                    width = sum(triple)
                    for middle in levels[j - i - 1]:
                        rows = [sum(levels[j][prefix + x + middle]) for x in "ABC"]
                        spread = max(rows) - min(rows)
                        feasible &= spread <= 3 * width
                        chk.check(4 * spread**2 > 27 * width**2,
                                  f"Euclidean obstruction at {root}, {prefix}_{middle}_")
                        grid_count += 3**(n - j - 1)
                chk.check(grid_count == 3**(n - 2), f"grid count at {root}, {n}, {i}, {j}")
                if feasible:
                    shared.add((i + 1, j + 1))
            expected = {(1, 2)} if n >= 2 and 21 * short >= 20 * long else set()
            chk.check(shared == expected, f"{root}, generation {n}, shared pairs {shared}")
    chk.finalize()
