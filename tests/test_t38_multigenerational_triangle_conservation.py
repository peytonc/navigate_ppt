"""Check T38 by grouping paths at each move and measuring all three sides."""

from math import isqrt, sqrt

from checker import Checker
from core import BERGGREN, mat_vec


def separation(left, right):
    a, b, c = left
    x, y, z = right
    square = 2 * (c * z - a * x - b * y)
    length = isqrt(square)
    assert length * length == square
    return length


def test_t38(cfg):
    chk = Checker("T38")
    for root in ((3, 4, 5), (5, 12, 13), (21, 20, 29), (15, 8, 17)):
        levels = [{"": root}]
        sums = [sum(root) // 2]
        total = 0
        for n in range(1, cfg.depth + 1):
            nodes = {
                path + move: mat_vec(matrix, triple)
                for path, triple in levels[-1].items()
                for move, matrix in BERGGREN.items()
            }
            levels.append(nodes)
            sums.append(sum(sum(t) // 2 for t in nodes.values()))
            h = sum(t[2] for t in nodes.values())
            label = f"{root}, generation {n}"
            layers = []
            for j in range(n):
                # The path with A at index j represents its group exactly once.
                layer = count = 0
                for path, A in nodes.items():
                    if path[j] != "A":
                        continue
                    prefix, tail = path[:j], path[j + 1:]
                    B = nodes[prefix + "B" + tail]
                    C = nodes[prefix + "C" + tail]
                    sides = separation(B, C), separation(A, B), separation(A, C)
                    parent = levels[j][prefix]
                    chk.check(sides == tuple(2 * x for x in parent),
                              f"wrong sides at {root}, {prefix}_{tail}")
                    layer += sum(sides) // 2
                    count += 1
                chk.check(count == 3 ** (n - 1), f"group count at {label}, k={j + 1}")
                expected = 2 * 3 ** (n - j - 1) * sums[j]
                chk.check(layer == expected, f"layer total at {label}, k={j + 1}")
                layers.append(layer)

            previous, total = total, sum(layers)
            chk.check(total == 3 * previous + 2 * sums[n - 1], f"recurrence at {label}")
            initial = 2 * root[2] - sums[0]
            chk.check(3 * total == 2 * h - sums[n] - 3**n * initial, f"formula at {label}")
            if root == (3, 4, 5) and n == 3:
                chk.check(layers == [108, 420, 1644], "generation 3 example")

        # Extend the totals with T37 without enumerating the deeper generations.
        s, h = sums[0], root[2]
        layers = []
        for _ in range(40):
            layers = [2 * s] + [3 * value for value in layers]
            s, h = 5 * s + 8 * h, 4 * s + 7 * h
        r = 6 - sqrt(33)
        for d in range(4):
            share = layers[d] / sum(layers)
            chk.check(abs(share - (1 - r) * r**d) < 1e-14, f"share at {root}, d={d}")
        newest_three = sum(layers[:3]) / sum(layers)
        chk.check(abs(newest_three - (1 - r**3)) < 1e-14, f"three-layer share at {root}")
    chk.finalize()
