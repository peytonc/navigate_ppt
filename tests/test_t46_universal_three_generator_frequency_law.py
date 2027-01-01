"""Check T46 by exact interval calculations and finite suffix enumeration.

Run directly with --length 12 --blocks 1000000 for the numerical example.
The optional simulation uses a fixed seed. The pytest checks are deterministic.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from math import atan, isclose, log2, pi
from random import Random


def image(letter, t):
    if letter == 'A':
        return 1 / (2 - t)
    if letter == 'B':
        return 1 / (2 + t)
    return t / (1 + 2 * t)


def odds(t):
    return t / (1 - t)


def check_intervals():
    # The odds at each right endpoint are twice those at the left.
    visits = {
        'C': (Q(1, 5), Q(1, 3)),
        'B': (Q(1, 3), Q(1, 2)),
        'A': (Q(1, 2), Q(2, 3)),
    }
    for letter, (a, b) in visits.items():
        assert odds(b) / odds(a) == 2
        if letter == 'B':
            continue
        x, y = a, b
        for r in range(1, 101):
            # Interval of r copies followed by a different letter.
            assert odds(y) / odds(x) == Q(r + 1, r)
            x, y = image(letter, x), image(letter, y)

        # Check the conditional tail H_j(t)/h(t) by iterating the Jacobian.
        for numerator in (1, 2, 3):
            t = a + (b - a) * Q(numerator, 4)
            q = odds(t) if letter == 'A' else 1 / (2 * odds(t))
            u, derivative = t, Q(1)
            for j in range(50):
                assert derivative * t * (1-t) / (u * (1-u)) == q / (q+j)
                derivative *= 1 / ((2-u)**2 if letter == 'A' else (1+2*u)**2)
                u = image(letter, u)

    ratios = {}
    for a in 'ABC':
        for b in 'ABC':
            if a == b and a != 'B':
                continue
            x, y = sorted(image(a, image(b, t)) for t in [Q(0), Q(1)])
            ratios[a+b] = odds(y) / odds(x)
    assert ratios == {'AC': Q(3, 2), 'CA': Q(3, 2), 'BB': Q(9, 8),
                      'AB': Q(4, 3), 'BA': Q(4, 3),
                      'BC': Q(4, 3), 'CB': Q(4, 3)}


def enumerate_endings(kmax):
    # Apply the Euclid matrices chronologically to the two bounding rays.
    def step(c, m, n):
        if c == 'A':
            return 2*m - n, m
        if c == 'B':
            return 2*m + n, m
        return m + 2*n, n

    seen = 0
    means = [[0.0]*3 for _ in range(kmax+1)]
    masses = [0.0]*(kmax+1)
    cap = 4 * atan(1/7) / pi

    def visit(u, v, counts, k, mirror_u, mirror_v):
        nonlocal seen
        seen += 1
        d = u[0]*v[0] + u[1]*v[1]
        assert d == mirror_u[0]*mirror_v[0] + mirror_u[1]*mirror_v[1]
        assert abs(u[0]*v[1]-u[1]*v[0]) == 1
        x = 2*(u[0]**2 + u[1]**2)
        y = v[0]**2 + v[1]**2
        angle = atan(1/d)
        earlier_b = atan(1/(3*d+x+y))/angle
        if k == 0:
            assert isclose(earlier_b, cap)
        else:
            assert earlier_b < cap
        assert isclose(atan(1/(d+y)) + atan(1/(d+x)) + earlier_b*angle, angle)
        for z in (x, y):
            assert atan(1/(d+2*z)) > atan(1/(d+z))/2

        prob = 4*angle/pi
        masses[k] += prob
        for i, number in enumerate(counts):
            means[k][i] += prob*number
        if k == kmax:
            return
        for i, c in enumerate('ABC'):
            next_counts = counts.copy()
            next_counts[i] += 1
            other = 'CBA'[i]
            visit(step(c, *u), step(c, *v), next_counts, k+1,
                  step(other, *mirror_u), step(other, *mirror_v))

    visit((1, 0), (1, 1), [0, 0, 0], 0, (1, 0), (1, 1))
    assert seen == (3**(kmax+1)-1)//2
    for k, (a, b, c) in enumerate(means):
        assert abs(masses[k]-1) < 1e-9
        assert abs(a-c) < 1e-9 and abs(a+b+c-k) < 1e-8
    assert isclose(means[1][1], cap)
    if kmax >= 12:
        assert [round(x, 6) for x in means[12]] == [5.270739, 1.458522, 5.270739]
    return seen, means


def test_t46(cfg):
    check_intervals()
    enumerate_endings(max(6, cfg.depth))


def simulate_blocks(samples):
    # Scan backwards, prepending letters using the angular probabilities.
    # Normalize the unsorted state by d after each step to avoid huge integers.
    rng = Random(4603)
    x = y = 2.0
    inv = 1.0
    count = Counter()
    tails = Counter()
    pairs = Counter()
    current = None
    length = 0
    total = 0
    done = 0
    while done < samples:
        ra, rc = 1+y, 1+x
        if inv > 1e-12:
            pa, pc = atan(inv/ra)/atan(inv), atan(inv/rc)/atan(inv)
        else:
            # The small-angle limit avoids division by an underflowed inv.
            pa, pc = 1/ra, 1/rc
        t = rng.random()
        if t < pa:
            letter = 'A'
            x, y, inv = (x+2*y+4)/ra, y/ra, inv/ra
        elif t < pa+pc:
            letter = 'C'
            x, y, inv = x/rc, (2*x+y+4)/rc, inv/rc
        else:
            letter = 'B'
            rb = 3+x+y
            x, y, inv = (x+2*y+4)/rb, (2*x+y+4)/rb, inv/rb
        if current and (current != letter or current == 'B'):
            done += 1
            count[current] += 1
            total += length
            pairs[current+letter] += 1
            if current != 'B':
                for r in (2, 3, 10, 100):
                    tails[current, r] += length >= r
            length = 0
        length += 1
        current = letter
    print('Angular simulation. Completed blocks:', samples, 'steps:', total)
    print('A,B,C blocks:', *(count[c] for c in "ABC"))
    for r in (2, 3, 10, 100):
        print('Tail', r, 'observed A,C and predicted:',
              *(round(tails[c, r]/count[c], 7) for c in "AC" if count[c]),
              round(log2(1+1/r), 7))
    if count['B']:
        print('BB per B:', pairs['BB']/count['B'], 'predicted:', log2(9/8))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--length', type=int, default=10)
    cli.add_argument('--blocks', type=int, default=100000)
    args = cli.parse_args()
    if args.length < 1 or args.blocks < 1 or not __debug__:
        cli.error('Use a positive length and count. Keep assertions enabled.')
    check_intervals()
    seen, means = enumerate_endings(args.length)
    print(seen, 'endings including the empty word.')
    for k, row in enumerate(means):
        print(k, 'means A B C:', *(round(x, 6) for x in row))
    simulate_blocks(args.blocks)
