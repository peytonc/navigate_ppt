"""Compare T37 with direct sums over several subtrees and check the ratio bound."""

from decimal import Decimal, localcontext

from checker import Checker
from core import BERGGREN, mat_vec


def test_t37(cfg):
    chk = Checker("T37")
    for root in ((3, 4, 5), (5, 12, 13), (21, 20, 29), (15, 8, 17), (7, 24, 25)):
        generation = [root]
        totals = []
        for n in range(cfg.depth + 1):
            s = sum(sum(triple) // 2 for triple in generation)
            h = sum(triple[2] for triple in generation)
            label = f"{root}, generation {n}"
            if n:
                prev_s, prev_h = totals[-1]
                chk.check(s == 5 * prev_s + 8 * prev_h, f"S mismatch at {label}")
                chk.check(h == 4 * prev_s + 7 * prev_h, f"H mismatch at {label}")
            if n >= 2:
                old_s, old_h = totals[-2]
                chk.check(s == 12 * prev_s - 3 * old_s, f"S recurrence at {label}")
                chk.check(h == 12 * prev_h - 3 * old_h, f"H recurrence at {label}")
            totals.append((s, h))
            if n < cfg.depth:
                generation = [mat_vec(m, t) for t in generation for m in BERGGREN.values()]

        # Use extra precision so that subtracting the limit retains the small error.
        with localcontext() as ctx:
            ctx.prec = 32 + 3 * len(totals)
            limit = (Decimal(33).sqrt() - 1) / 4
            errors = [Decimal(s) / h - limit for s, h in totals]
            for n, (before, after) in enumerate(zip(errors, errors[1:])):
                chk.check(0 < after / before < Decimal(3) / 121, f"ratio bound at {root}, step {n}")
    chk.finalize()
