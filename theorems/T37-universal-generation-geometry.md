---
id: T37
type: theorem
title: Universal Generation Geometry
depends_on: []
variables: [a, b, c, s, n, S, H, L]
---

## Summary

> Start at any primitive Pythagorean triple. The total semiperimeter
> and total hypotenuse length of each generation determine both totals
> for the next one. Their ratio approaches the same value for every
> starting triangle.

## Definitions

Choose any PPT `(a, b, c)` with odd leg `a` and even leg `b`.
Call it generation 0. Each generation consists of the three
[Berggren children](../glossary.md#berggren-geometric-generators)
of every triangle in the preceding generation.

For generation `n`, write `S(n)` for the sum of the semiperimeters
of its `3^n` triangles and `H(n)` for the sum of their hypotenuses.
Each triangle contributes its own side lengths. [T18(c)](T18-sibling-right-triangle.md)
measures a different triangle formed by three sibling locations.

## Statement

Initially, `S(0) = s = (a + b + c)/2` and `H(0) = c`.
For every integer `n >= 0`,

```
S(n+1) = 5 S(n) + 8 H(n)
H(n+1) = 4 S(n) + 7 H(n).
```

### Corollary A. A recurrence for either total

For either choice `X = S` or `X = H`,

```
X(n+2) = 12 X(n+1) - 3 X(n).
```

### Corollary B. A common limiting ratio

As `n` increases, `S(n)/H(n)` converges to

```
L = (sqrt(33) - 1)/4 ≈ 1.1861406616.
```

In the limit the sum of the semiperimeters is about 18.6141% longer
than the sum of the hypotenuses. This compares two totals. Individual
triangles can have different proportions.

## Examples

| Starting PPT | Generation | S(n) | H(n) | S(n)/H(n) |
| --- | ---: | ---: | ---: | ---: |
| (3, 4, 5) | 0 | 6 | 5 | 1.20000000 |
| (3, 4, 5) | 1 | 70 | 59 | 1.18644068 |
| (3, 4, 5) | 2 | 822 | 693 | 1.18614719 |
| (5, 12, 13) | 0 | 15 | 13 | 1.15384615 |
| (5, 12, 13) | 1 | 179 | 151 | 1.18543046 |
| (5, 12, 13) | 2 | 2103 | 1773 | 1.18612521 |

The first example approaches the limit from above and the second from below.

[Proof](../proofs/T37-universal-generation-geometry.md) ·
[Numerical checks](../tests/test_t37_universal_generation_geometry.py)
