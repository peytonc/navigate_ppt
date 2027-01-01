"""Check T45 extrema, sector membership and the compatibility count.

Run this file directly with --length 12 --limit 100000000 for the
published numerical example. The larger sieve uses about 200 MB.
"""
import argparse
from math import atan, isqrt, pi


def move(c, u):
    m, n = u
    if c == 'A':
        return (2*m-n, m)
    if c == 'B':
        return (2*m+n, m)
    return (m+2*n, n)


def endpoints(word):
    u, v = (1, 0), (1, 1)
    for c in word:
        u, v = move(c, u), move(c, v)
    return u, v


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def limits(h, b):
    # Both expressions use sorted triples x,y,d. F is applied first at max D.
    x, y, d = 2, 2, 1
    for _ in range(h):
        x, y, d = y, x+2*y+4*d, d+y
    t, s = 2, 1
    for _ in range(b):
        x, y, d = 2*x+y+4*d, x+2*y+4*d, x+y+3*d
        t, s = 3*t+4*s, 2*t+3*s
    return s+h*t, d


def check_lengths(kmax):
    records = {}
    checked = 0

    def visit(w, u, v, b):
        nonlocal checked
        checked += 1
        assert abs(det(u, v)) == 1
        d = dot(u, v)
        key = (len(w)-b, b)
        if key not in records:
            records[key] = [d, set(), d, set()]
        z = records[key]
        if d < z[0]:
            z[0], z[1] = d, set()
        if d > z[2]:
            z[2], z[3] = d, set()
        if d == z[0]:
            z[1].add(w)
        if d == z[2]:
            z[3].add(w)
        if len(w) < kmax:
            for c in "ABC":
                visit(w+c, move(c, u), move(c, v), b+(c == 'B'))

    visit('', (1, 0), (1, 1), 0)
    for (h, b), (lo, most, hi, least) in records.items():
        assert (lo, hi) == limits(h, b), (h, b, lo, hi)
        assert most == {c*h+'B'*b for c in 'AC'}, (h, b, most)
        assert least == {'B'*b+(s*h)[:h] for s in ('AC', 'CA')}, (h, b, least)
    assert checked == (3**(kmax + 1) - 1)//2
    assert len(records) == (kmax + 1)*(kmax + 2)//2
    print(checked, 'words including empty,', len(records), 'classes verified')


def check_sectors(depth=8):
    # Independent full-tree traversal. Interior membership should be exactly
    # the suffix relation, including for words shorter than the tested tail.
    words = ['']
    nodes = [('', (2, 1))]
    all_nodes = nodes[:]
    for _ in range(depth):
        nodes = [(w+c, move(c, p)) for w, p in nodes for c in 'ABC']
        all_nodes.extend(nodes)
        if len(nodes[0][0]) <= 4:
            words.extend(w for w, p in nodes)
    for w in words:
        u, v = endpoints(w)
        for path, p in all_nodes:
            assert (det(u, p)*det(p, v) > 0) == path.endswith(w), (w, path)
    print(len(words)*len(all_nodes), 'sector membership checks passed')


def check_primes(limit):
    # Direct sieve and independent enumeration of Gaussian prime angles.
    prime = bytearray([1])*(limit+1)
    prime[0:2] = bytes(2)
    for i in range(2, isqrt(limit)+1):
        if prime[i]:
            prime[i*i::i] = bytes((limit-i*i)//i+1)
    words = ['BB', 'AAAABB', 'CCCCBB', 'BBACAC', 'BBCACA']
    sectors = [endpoints(w) for w in words]
    counts = [0]*len(words)
    total = compatible = 0
    for m in range(2, isqrt(limit)+1):
        stop = min(m-1, isqrt(limit-m*m))
        for n in range(1+m%2, stop+1, 2):
            if not prime[m*m+n*n]:
                continue
            total += 1
            a, b = m*m-n*n, 2*m*n
            compatible += 21*min(a, b) >= 20*max(a, b)
            for j, (u, v) in enumerate(sectors):
                counts[j] += (u[0]*n-u[1]*m)*(m*v[1]-n*v[0]) > 0
    assert total == sum(prime[5::4])
    assert compatible == counts[0] + (limit >= 29)
    if limit == 100_000_000:
        assert (total, compatible) == (2_880_504, 89_281)
        assert counts == [89_280, 13_425, 13_417, 520, 560]
    print('X =', limit, 'prime hypotenuses =', total, 'T40-compatible =', compatible)
    for w, (u, v), count in zip(words, sectors, counts):
        d = dot(u, v)
        print(w, 'D =', d, 'count =', count, 'observed % =', round(100*count/total, 7),
              'limit % =', round(400*atan(1/d)/pi, 7))


def test_t45(cfg):
    check_lengths(max(6, cfg.depth))
    check_sectors(min(8, max(4, cfg.depth)))
    for limit in (5, 28, 29, 100_000):
        check_primes(limit)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--length', type=int, default=12)
    parser.add_argument('--limit', type=int, default=10_000_000)
    args = parser.parse_args()
    if args.length < 0 or args.limit < 5:
        parser.error('length must be nonnegative and limit at least 5')
    if not __debug__:
        parser.error('run without -O so verification assertions are enabled')
    check_lengths(args.length)
    check_sectors()
    check_primes(args.limit)
