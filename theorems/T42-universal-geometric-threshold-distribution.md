---
id: T42
type: theorem
title: Universal Geometric Threshold Distribution
depends_on: [T01, T41]
variables: [a, b, c, m, M, r, k, n, L, T]
---

## Summary

> One branch supplies the boundaries for every subtree. The ratio of the
> shorter to the longer leg at depth `k − 1` on the all-B branch from
> `(3, 4, 5)` is exceeded by exactly one in every `3^k` descendants at
> any fixed depth `n >= k` from any starting triple.

## Definitions

For a primitive Pythagorean triple `(a, b, c)` put `m = min(a, b)`,
`M = max(a, b)` and `r = m/M`. Define

```text
L(0) = 0,    L(1) = 3
L(k+2) = 6L(k+1) − L(k) + 2
T(k) = L(k)/(L(k) + 1).
```

Use `T(0) = 0` as the lower endpoint. For `k >= 1` the thresholds come
from a single [pure B run](T27-pure-generator-run-algebra.md). The term
[trivial path](T02-trivial-path-existence.md) in T02 refers to the all-A
branch.

## Statement

### (a) The boundary triples

For every `k >= 1`, applying B exactly `k − 1` times to `(3, 4, 5)` gives
a primitive triple with consecutive legs `L(k)` and `L(k) + 1`, in increasing
order. The thresholds `T(k)` increase strictly to 1.

| k | Boundary triple (short leg, long leg, hypotenuse) | T(k) | Share above T(k) |
| ---: | --- | --- | --- |
| 1 | (3, 4, 5) | 3/4 | 1/3 |
| 2 | (20, 21, 29) | 20/21 | 1/9 |
| 3 | (119, 120, 169) | 119/120 | 1/27 |
| 4 | (696, 697, 985) | 696/697 | 1/81 |

### (b) Exact count in any subtree

Choose any starting primitive triple as generation 0. For every `1 <= k <= n`,
a word of length `n` ends in at least `k` consecutive B moves if and only if
its final triple satisfies

```text
r > T(k),   equivalently   (L(k) + 1)m > L(k)M.
```

Equality cannot occur at these depths. Exactly `3^(n−k)` of the `3^n`
words qualify, a fraction `1/3^k`. The case `k = 2` gives the
[one-ninth law](T41-one-ninth-law.md). Higher thresholds classify leg ratios
without imposing additional cost conditions.

### Corollary. Partition of a generation

For `0 <= k < n`, exactly `2 × 3^(n−k−1)` descendants have
`T(k) <= r < T(k+1)`. The final interval `T(n) <= r < 1` contains
exactly one descendant, the all-B word from the chosen starting triple.

[Proof](../proofs/T42-universal-geometric-threshold-distribution.md) · [Numerical checks](../tests/test_t42_universal_geometric_threshold_distribution.py)
