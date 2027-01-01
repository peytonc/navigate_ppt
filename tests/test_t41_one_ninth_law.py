"""Count compatible grids from row and column costs independently of the BB rule."""

from checker import Checker
from core import BERGGREN, mat_vec


def test_t41(cfg):
    chk = Checker("T41")
    for root in ((3, 4, 5), (5, 12, 13), (15, 8, 17), (21, 20, 29), (119, 120, 169)):
        level = {"": root}
        for n in range(1, max(2, cfg.depth) + 1):
            level = {
                path + move: mat_vec(matrix, parent)
                for path, parent in level.items()
                for move, matrix in BERGGREN.items()
            }
            if n < 2:
                continue
            count = 0
            for path, triple in level.items():
                rows = [sum(mat_vec(matrix, triple)) for matrix in BERGGREN.values()]
                compatible = max(rows) - min(rows) <= 3 * sum(triple)
                chk.check(compatible == path.endswith("BB"), f"{root}, path {path}")
                count += compatible
            chk.check(count == 3**(n - 2) and 9 * count == len(level),
                      f"{root}, generation {n}, found {count} of {len(level)}")
    chk.finalize()
