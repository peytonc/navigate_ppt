"""T47. Check finite counts by two enumerations and reproduce the semiprime data."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations, product
from math import atan, gcd, isclose, isqrt, pi, prod

WORDS = [''.join(t) for t in product('ABC', repeat=3)]


def move(letter, m, n):
    if letter == 'A':
        return 2*m - n, m
    if letter == 'B':
        return 2*m + n, m
    return m + 2*n, n


def interval(word):
    u, v = (1, 0), (1, 1)
    for letter in word:
        u, v = move(letter, *u), move(letter, *v)
    det = u[0]*v[1] - u[1]*v[0]
    assert abs(det) == 1
    return (u, v) if det > 0 else (v, u)


def mass(word):
    (a, b), (c, d) = interval(word)
    return 4*atan(1/(a*c + b*d))/pi


def population(limit):
    """Generate pq and p^2 directly from primes 1 mod 4. Store odd entries only."""
    size = (limit + 1)//2
    sieve = bytearray([1])*size
    sieve[0] = 0
    for p in range(3, isqrt(limit)+1, 2):
        if sieve[p//2]:
            start = p*p//2
            sieve[start::p] = bytes(1 + (size-1-start)//p)
    labels = bytearray(size)
    counts = Counter()
    for p in range(5, isqrt(limit)+1, 4):
        if not sieve[p//2]:
            continue
        labels[p*p//2] = 1
        counts[1] += 1
        for q in range(p+4, limit//p+1, 4):
            if sieve[q//2]:
                labels[p*q//2] = 2
                counts[2] += 1
    return labels, counts


def tree(limit, labels):
    stack = [(2, 1, '')]
    hist = Counter()
    while stack:
        m, n, tail = stack.pop()
        c = m*m + n*n
        label = labels[c//2]
        if label:
            hist[label, tail if len(tail) == 3 else 'short'] += 1
        for letter in 'ABC':
            a, b = move(letter, m, n)
            if a*a + b*b <= limit:
                stack.append((a, b, tail[-2:] + letter))
    return hist


def sectors(limit, labels):
    """Independently enumerate Euclid pairs and compare slopes by integers."""
    bounds = [(w, *interval(w)) for w in WORDS]
    hist = Counter()
    for m in range(2, isqrt(limit)+1):
        for n in range(1 + m%2, min(m-1, isqrt(limit-m*m))+1, 2):
            label = labels[(m*m+n*n)//2]
            if not label or gcd(m, n) != 1:
                continue
            matches = [w for w, (a, b), (c, d) in bounds if b*m < a*n and c*n < d*m]
            assert len(matches) <= 1
            hist[label, matches[0] if matches else 'short'] += 1
    return hist


def check(limit):
    labels, counts = population(limit)
    hist = tree(limit, labels)
    # A square contributes one node and a product of distinct primes contributes two.
    for label in (1, 2):
        assert sum(v for (k, _), v in hist.items() if k == label) == label*counts[label]
    by_word = {w: hist[1, w] + hist[2, w] for w in WORDS}
    eligible = sum(by_word.values())
    tv = sum(abs(by_word[w]/eligible - mass(w)) for w in WORDS)/2 if eligible else None
    return hist, eligible, tv


def check_groups():
    """Verify unique grouping and bounded overcount on a finite set of primes."""
    primes = (5, 13, 17, 29, 37, 41, 53)
    limit = 100_000

    def products(pattern):
        for bases in combinations(primes, len(pattern)):
            for powers in set(permutations(pattern)):
                value = prod(p**e for p, e in zip(bases, powers))
                if value <= limit:
                    yield value, bases

    for pattern in ((1,), (2,), (1, 1), (1, 2), (2, 2), (1, 1, 1), (1, 1, 2)):
        direct = Counter(n for n, _ in products(pattern))
        assert direct and set(direct.values()) == {1}
        grouped, extended = Counter(), Counter()
        for e in set(pattern):
            rest = list(pattern)
            rest.remove(e)
            for d, bases in products(rest):
                lower = max(bases, default=1)
                if d * lower**e >= limit:
                    continue
                assert d**sum(pattern) <= limit**sum(rest)
                for p in primes:
                    n = d * p**e
                    if n > limit or p in bases:
                        continue
                    extended[n] += 1
                    if p > lower:
                        grouped[n] += 1
        assert grouped == direct
        assert set(extended) == set(direct)
        assert max(extended.values()) <= len(pattern)


def test_t47_arithmetic_invariance_of_angular_distribution(cfg):
    """Check the grouping lemma, sector partition and finite semiprime counts."""
    check_groups()
    assert isclose(sum(map(mass, WORDS)), 1.0, rel_tol=1e-14)
    for limit in (5, 24, 25, 64, 65, 100_000):
        hist, eligible, tv = check(limit)
        labels, _ = population(limit)
        assert hist == sectors(limit, labels)
    assert sum(hist.values()) == 7184
    assert eligible == 7180
    assert hist[1, 'short'] == hist[2, 'short'] == 2
    assert round(100*tv, 6) == 1.177437


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=100_000)
    args = parser.parse_args()
    if args.limit < 5:
        parser.error('limit must be at least 5')
    hist, eligible, tv = check(args.limit)
    print('X', args.limit, 'nodes', sum(hist.values()), 'eligible', eligible)
    print('TV (%)', 'undefined' if tv is None else f'{100*tv:.6f}')
