---
id: T41
type: proof
title: One-Ninth Law for Cost-Compatible Grandchild Grids
---

## Proof

For any triple let `t = m/M` be the ratio of the shorter leg to the
longer. [T40(a)](../theorems/T40-grandchild-grid-cost-compatibility.md)
requires `t >= 20/21`. We show why exactly two moves determine this test.

### Only B produces a ratio above 3/4

Write `s_X, l_X` for the shorter and longer legs of child `X`.
Using the [Berggren matrices](../glossary.md#berggren-geometric-generators)
on the parent `(a, b, c)` gives

```text
A: s_A =  a − 2b + 2c,    l_A =  2a − b + 2c
C: s_C = −2a + b + 2c,    l_C = −a + 2b + 2c
B: s_B =  M + 2m + 2c,    l_B =  2M + m + 2c.
```

The first two leg differences are `a + b`, and the last is `M − m`.
Since `M < c < a + b`,

```text
3l_A − 4s_A = 2a + 5b − 2c > 0
3l_C − 4s_C = 5a + 2b − 2c > 0
4s_B − 3l_B = 5m + 2c − 2M > 0.
```

Thus A and C give ratios strictly below `3/4`, and B gives a ratio
strictly above it. In particular, only B can reach `20/21`.

### When the B-child reaches 20/21

The condition `21s_B >= 20l_B` simplifies to `22m + 2c >= 19M`.
Dividing by `M` gives

```text
22t + 2 sqrt(1 + t²) >= 19.
```

The left side is strictly increasing for positive `t`. At `t = 3/4`
it equals `22(3/4) + 2(5/4) = 19`. Hence the B-child qualifies exactly
when its parent's ratio is at least `3/4`.

### Count the endings

For a path of length at least two, the final move must be B. The parent
immediately before that move has ratio at least `3/4` exactly when the
preceding move was B. Conversely, every BB ending passes both tests.

Each of the `3^(n − 2)` prefixes contributes exactly one qualifying
extension out of nine. Dividing by `3^n` gives `1/9` for every `n >= 2`.
