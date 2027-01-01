"""Measure the four edges witnessing incompatibility for each pair of layers."""

from itertools import combinations
from math import isqrt

from checker import Checker
from core import BERGGREN, mat_vec


def separation(left, right):
    a, b, c = left
    x, y, z = right
    square = 2 * (c * z - a * x - b * y)
    length = isqrt(square)
    assert length * length == square
    return length


def test_t39(cfg):
    chk = Checker("T39")
    for root in ((3, 4, 5), (15, 8, 17), (15, 112, 113)):
        levels = [{"": root}]
        for n in range(1, max(2, cfg.depth) + 1):
            nodes = {
                path + move: mat_vec(matrix, triple)
                for path, triple in levels[-1].items()
                for move, matrix in BERGGREN.items()
            }
            levels.append(nodes)
            # Zero-based positions. Hold every intervening move fixed at B.
            for i, j in combinations(range(n), 2):
                middle = "B" * (j - i - 1)
                for prefix, (a, _, _) in levels[i].items():
                    u, v = prefix + "B" + middle, prefix + "C" + middle
                    for tail in levels[n - j - 1]:
                        ua, uc = nodes[u + "A" + tail], nodes[u + "C" + tail]
                        va, vc = nodes[v + "A" + tail], nodes[v + "C" + tail]
                        direct = separation(ua, uc)
                        left, right = separation(ua, va), separation(vc, uc)
                        via = left + separation(va, vc) + right
                        label = f"{root}, {prefix}_{middle}_{tail}"
                        chk.check(left == right == 2 * a, f"connectors at {label}")
                        if not middle:
                            chk.check(direct - via == 4 * a, f"excess at {label}")
                        else:
                            chk.check(direct - via > 4 * a, f"excess at {label}")
                        if root == (3, 4, 5) and n == 2:
                            chk.check((direct, via) == (58, 46), "root example")
    chk.finalize()
