"""Recover all six semiperimeters from the nine final triples of each grid."""

from itertools import combinations
from math import isqrt

from checker import Checker
from core import BERGGREN, GEO_ROOT, mat_vec


def _cost(points):
    perimeter = 0
    for (a, b, c), (x, y, z) in combinations(points, 2):
        square = 2 * (c*z - a*x - b*y)
        length = isqrt(square)
        assert length * length == square
        perimeter += length
    assert perimeter % 2 == 0
    return perimeter // 2


def test_t43(cfg):
    chk = Checker("T43")
    for root in (GEO_ROOT, (21, 20, 29), (119, 120, 169)):
        levels = [{"": root}]
        for n in range(1, max(3, cfg.depth) + 1):
            nodes = {
                path + move: mat_vec(matrix, parent)
                for path, parent in levels[-1].items()
                for move, matrix in BERGGREN.items()
            }
            levels.append(nodes)
            for i, j in combinations(range(n), 2):
                k = j - i - 1
                for prefix, (a, b, c) in levels[i].items():
                    for middle in levels[k]:
                        for tail in levels[n - j - 1]:
                            grid = [[nodes[prefix + x + middle + y + tail]
                                     for y in "ABC"] for x in "ABC"]
                            ra, rb, rc = map(_cost, grid)
                            cols = list(map(_cost, zip(*grid)))
                            label = f"{root}, {prefix}_{middle}_{tail}"
                            chk.check(cols == [a + b + c] * 3, f"columns at {label}")
                            chk.check(rb - ra >= (10 + 8*k)*b, f"B/A at {label}")
                            chk.check(rb - rc >= (10 + 8*k)*a, f"B/C at {label}")
                            if k == 0:
                                chk.check((rb - ra, rb - rc) == (10*b, 10*a),
                                          f"adjacent rows at {label}")
                            else:
                                chk.check(rb - min(ra, rc) > sum(cols),
                                          f"metric obstruction at {label}")
    chk.finalize()
