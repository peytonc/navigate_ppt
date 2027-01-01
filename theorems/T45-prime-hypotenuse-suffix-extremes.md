---
id: T45
type: theorem
title: Extremal Suffix Frequencies for Prime Hypotenuses
depends_on: [T01, T40, T41]
variables: [w, h, b, P, P_w, D, X, f, F, T, u, v]
---

## Summary

> Among endings with a fixed number of B moves and a fixed length,
> the largest limiting share occurs when one repeated letter A or C
> precedes the B block. The smallest occurs when the B block comes
> first and A and C alternate after it.

Count primitive triples by a bound on the prime hypotenuse. These shares
can differ even when the endings occur equally often at any fixed
generation of the full ternary tree.

## Definitions

Use the root (3,4,5), with odd leg first. Read moves in chronological order.
Let P(X) count the triples with
prime hypotenuse c <= X. For a word w let P_w(X) count the subset whose
path ends in w. A path shorter than w contributes zero to P_w. The empty
word includes every path. Neither leg needs to be prime.

Write `f(w) = lim P_w(X)/P(X)` as X tends to infinity.

In Euclid coordinates `(m,n)` with `m > n > 0`, the [T01](T01-linearized-state-transition.md) moves are

```text
A(m,n) = (2m-n,m),  B(m,n) = (2m+n,m),  C(m,n) = (m+2n,n).
```

Apply the moves of w in order to each of u0=(1,0) and v0=(1,1).
Let u,v be the resulting vectors and put D(w) = u dot v.

## Statement

### (a) Prime counts

For every fixed w,

```text
P_w(X) ~ [2 arctan(1/D(w)) / π] X/log X,
f(w)   =  4 arctan(1/D(w)) / π.
```

Here π is the circle constant. The count asymptotic also holds uniformly
for words with D(w) <= X^(3/10 - ε), for any fixed 0 < ε < 3/10.

### (b) All maximizing and minimizing endings

Fix nonnegative integers h,b. In this theorem b counts B moves.
Among all words with b copies of B
and h letters drawn from A,C, the largest f is attained exactly by

```text
A^h B^b and C^h B^b.
```

The smallest f is attained exactly by

```text
B^b Alt_h(A) and B^b Alt_h(C),
```

where Alt_h(A) starts with A and alternates A,C for h terms. Alt_h(C)
starts with C. A zero-length block is empty. Duplicates count once.
The two lists coincide when h=0, or when h=1 and b=0.

### (c) Exact extremes and growth of their ratio

Both values can be computed without enumerating the words. Use
column vectors, z0=(2,2,1)^T, and let [z]_3 denote the third coordinate.

```text
F = (0 1 0)      T = (2 1 4)
    (1 2 4)          (1 2 4)
    (0 1 1)          (1 1 3)

(t_b,t_b,s_b)^T = T^b z0

minimum D = s_b + h t_b
maximum D = [T^b F^h z0]_3.
```

Insert these integers in (a), reversing the order for f. Moreover,

```text
(max f) / (min f) ≍ (2+sqrt(3))^h / (h+1).
```

The symbol ≍ means bounds in both directions by positive absolute
constant multiples, uniformly in h and b. In particular, even after fixing the number of B moves,
the possible shares differ by an exponentially growing factor as h grows.

## Applications and numerical checks

### Compatibility from [T40](T40-grandchild-grid-cost-compatibility.md) and [T41](T41-one-ninth-law.md)

The sector for BB has D=41, giving limiting frequency

```text
4 arctan(1/41) / π = 0.03104846727...
```

From the standard root, the only compatible parent at depths 0 and 1
is (21,20,29), exactly on the T40 threshold. T41 handles all depths
from 2 onward. The exact number of compatible parents with prime
hypotenuse <= X is therefore P_BB(X) + 1{X >= 29}. Their limiting share
is 3.1048467%. In the separate experiment of counting all nodes at
one fixed depth >= 2, T41 gives exactly 1/9. Uniform angle sampling is
responsible for the new percentage. The same limiting percentage holds
for all primitive triples ordered by hypotenuse, by [Romik, Lemma 7](https://arxiv.org/abs/math/0406512).
It would be incorrect to attribute this difference to primality alone.

### Six moves with two B moves

Among the 240 endings of length six containing two B moves,
`AAAABB` and `CCCCBB` have the largest limiting share (D=273).
`BBACAC` and `BBCACA` have the smallest (D=6681). Their ratio is

```text
arctan(1/273) / arctan(1/6681) = 24.4724182...
```

### Computation with X = 100,000,000

```text
Prime hypotenuses                 2,880,504
T40-compatible parents               89,281

Ending      D       Count      Observed %      Limit %
BB         41      89,280       3.099458      3.104847
AAAABB    273      13,425       0.466064      0.466386
CCCCBB    273      13,417       0.465787      0.466386
BBACAC   6681         520       0.018052      0.019058
BBCACA   6681         560       0.019441      0.019058
```

Reproduce using Python 3.9 or newer and the accompanying script.

```text
python3 tests/test_t45_prime_hypotenuse_suffix_extremes.py --length 12 --limit 100000000
```

At these settings the script checks all 797,161 words of lengths 0 through 12, including
the empty word, across 91 classes. It compares the full sets of ties
against the formulas. It also tests 1,190,761 word and node combinations
for the open-sector equivalence and independently checks the total
prime count and the T40 threshold using integer arithmetic. The table
reports finite counts and predicted limits. The asymptotic relies on the Gaussian prime
sector theorem cited in the proof.

[Proof and references](../proofs/T45-prime-hypotenuse-suffix-extremes.md) · [Numerical checks](../tests/test_t45_prime_hypotenuse_suffix_extremes.py)
