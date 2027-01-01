"""Check T45 on complete generations and by enumerating small odd divisor pairs."""

from math import isqrt

from checker import Checker
from core import enumerate_tree


def _prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def _odd_count(n):
    return (n + 1) // 2


def test_t45(cfg):
    chk = Checker("T45")
    # Bound the exhaustive traversal. The branch checks below go much deeper.
    depth = min(7, max(3, cfg.depth))
    levels = [[] for _ in range(depth + 1)]
    for node in enumerate_tree(depth):
        levels[node.depth].append(node.v[2])

    # Include odd legs above X when testing the whole tree for higher powers.
    largest = max(map(max, levels))
    higher = set()
    for r in range(3, isqrt(largest) + 1, 2):
        if _prime(r):
            power = r * r
            while power <= largest:
                higher.add(power)
                power *= r

    def pi(x):
        return sum(_prime(k) for k in range(2, x + 1))

    prime_nodes = power_nodes = 0
    for n, legs in enumerate(levels):
        x = 2 * n + 3
        primes = [a for a in legs if _prime(a)]
        prime_nodes += len(primes)
        power_nodes += len(primes) + sum(a in higher for a in legs)
        chk.check(len(primes) == pi(x) - pi(x - 1), f"single depth {n}")
        chk.check(prime_nodes == pi(x) - 1, f"prime nodes through {n}")
        chk.check(power_nodes == prime_nodes + sum(a <= x for a in higher),
                  f"prime-power nodes through {n}")

    for x in range(3, 102, 2):
        odds = range(3, x + 1, 2)
        primes = [r for r in odds if _prime(r)]
        # Count bases at each exponent with integer comparisons at exact powers.
        j = 2
        correction = 0
        while 3**j <= x:
            correction += sum(r**j <= x for r in primes)
            j += 1
        chk.check(correction == sum(a <= x for a in higher), f"H at {x}")

        pairs = [(d, a // d) for a in odds for d in range(1, a + 1, 2) if a % d == 0]
        counts = (
            sum(_prime(d) and m == 1 for d, m in pairs),
            sum(_prime(d) for d, _ in pairs),
            sum(_prime(d) or d in higher for d, _ in pairs),
            len(pairs),
        )
        distinct = sum(_odd_count(x // r) for r in primes)
        repeated = sum(_odd_count(x // d) for d in higher if d <= x)
        divisors = sum(_odd_count(x // d) for d in range(1, x + 1, 2)) - 1
        chk.check(counts == (pi(x) - 1, distinct, distinct + repeated, divisors),
                  f"ordered pairs at {x}")
        h = isqrt(x)
        half = sum(_odd_count(x // d) for d in range(1, h + 1, 2))
        chk.check(divisors == 2 * half - _odd_count(h)**2 - 1, f"square cut at {x}")
        if x == 45:
            chk.check(counts == (13, 28, 33, 62) and correction == 3, "depth 21")

    chk.finalize()
