---
id: T42
type: proof
title: Universal Geometric Threshold Distribution
---

## Proof

### Why the triples themselves give the boundaries

The [Berggren B matrix](../glossary.md#berggren-geometric-generators)
takes ordered leg lengths `m < M` and hypotenuse `c` to

```text
m' = M + 2m + 2c
M' = 2M + m + 2c
c' = 2(M + m) + 3c.
```

The gap `M' − m' = M − m` is unchanged. Starting from `(3, 4, 5)`,
the legs therefore remain consecutive. Every resulting Pythagorean triple
is primitive since consecutive legs are coprime.

Write `h = m + M`. Then `h' = 3h + 4c` and `c' = 2h + 3c`, giving
`h'' = 6h' − h` by substitution. On this branch `h = 2m + 1`, so
`m'' = 6m' − m + 2`. The first two shorter legs are 3 and 20, exactly
`L(1)` and `L(2)` in [T42](../theorems/T42-universal-geometric-threshold-distribution.md).
This proves the indexing. Since these integer legs increase strictly,
`L(k)/(L(k)+1)` increases to 1. The boundary triples also satisfy
`(2L(k)+1)² − 2c² = −1` by the Pythagorean identity.

### How B moves a threshold

Divide the two new legs by `M` and use `c/M = sqrt(1 + r²)`. The new ratio is

```text
F(r) = 1 − (1 − r)/(2 + r + 2 sqrt(1 + r²)).
```

On `0 <= r < 1`, the positive numerator of the fraction decreases strictly
and its denominator increases. Thus `F` increases strictly. The boundary
triples give `F(T(k)) = T(k+1)` for `k >= 1`, and `F(0) = 3/4 = T(1)`.

### Which descendants cross each threshold?

The [proof of T41](T41-one-ninth-law.md) shows that A and C produce ratios
strictly below `3/4`, while B produces a ratio strictly above it. This proves
the assertion at `k = 1`, including exclusion of equality.

Suppose the assertion holds for `k` at every depth at least `k`. For a
word of length `n >= k + 1`, a last move A or C gives a ratio below
`T(k+1)`. For a last move B, strict monotonicity makes comparison with
`T(k+1)` identical to comparing the preceding ratio with `T(k)`.
The preceding word has length at least `k`, so induction rules out equality
and requires exactly the stated B ending. The depth restriction matters.
The boundary triple itself attains equality at depth `k − 1` from the root.

Fixing the final `k` moves leaves `3^(n−k)` choices of prefix. For `k = 0`
all `3^n` words lie above zero. Subtracting consecutive counts gives
`3^(n−k) − 3^(n−k−1) = 2 × 3^(n−k−1)`. Only the all-B word remains
in the last interval.
