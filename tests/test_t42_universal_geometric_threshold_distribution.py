"""Compare the integer recurrence, the pure B branch and all leg-ratio bins."""

from math import gcd

from checker import Checker
from core import BERGGREN, GEO_ROOT, mat_vec


def test_t42(cfg):
    chk = Checker("T42")
    depth = max(2, cfg.depth)
    # Check many more boundaries than can be covered by full-tree enumeration.
    legs = [0, 3]
    boundary = GEO_ROOT
    for k in range(1, max(64, depth) + 1):
        a, b, c = boundary
        short, long = sorted((a, b))
        chk.check((short, long) == (legs[k], legs[k] + 1), f"boundary {k}")
        chk.check(gcd(a, b) == 1 and a*a + b*b == c*c, f"primitive triple {k}")
        chk.check((2 * legs[k] + 1)**2 - 2 * c*c == -1, f"Pell identity {k}")
        legs.append(6 * legs[k] - legs[k - 1] + 2)
        boundary = mat_vec(BERGGREN["B"], boundary)

    for root in (GEO_ROOT, (5, 12, 13), (15, 8, 17), (21, 20, 29), (119, 120, 169)):
        level = {"": root}
        for n in range(1, depth + 1):
            level = {
                path + move: mat_vec(matrix, parent)
                for path, parent in level.items()
                for move, matrix in BERGGREN.items()
            }
            bins = [0] * (n + 1)
            for path, (a, b, _) in level.items():
                short, long = sorted((a, b))
                passed = 0
                for k in range(1, n + 1):
                    diff = (legs[k] + 1) * short - legs[k] * long
                    chk.check(diff != 0 and (diff > 0) == path.endswith("B" * k),
                              f"{root}, path {path}, threshold {k}")
                    passed += diff > 0
                bins[passed] += 1
            expected = [2 * 3**(n - k - 1) for k in range(n)] + [1]
            chk.check(bins == expected, f"{root}, generation {n}, bins {bins}")
    chk.finalize()
