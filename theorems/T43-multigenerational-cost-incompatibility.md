---
id: T43
type: theorem
title: Multigenerational Cost Incompatibility
depends_on: [T01, T11, T15, T21, T38, T40]
variables: [a, b, c, M, W, P, S, R, X, Y, k, D]
---

## Summary

> When two varying moves have even one fixed move between them, no metric
> preserves the six prescribed grid semiperimeters. This holds for every
> choice of the intervening moves.

## Definitions

Write a word in chronological order as `P X S Y R`. Hold the prefix `P`,
intervening word `S` and suffix `R` fixed. Vary `X` and `Y` independently
over A, B and C. These nine words form a grid with rows indexed by `X`
and columns by `Y`. Put `k = length(S)`. Any fixed word may be empty.

Let `(a, b, c)` be the triple reached by `P` from any starting primitive
Pythagorean triple. Put `M = max(a, b)` and `W = a + b + c`.
By [T38](T38-multigenerational-triangle-conservation.md), every column
has prescribed semiperimeter `W`, and row `X` has prescribed semiperimeter
`W_X` equal to the perimeter of the triple reached by `P X S`.

As in [T40](T40-grandchild-grid-cost-compatibility.md), cost means the
numerical semiperimeter. Write `D = max(W_A, W_B, W_C) − min(W_A, W_B, W_C)`
for the range of the row costs.

## Statement

For every `k >= 0` and every such grid,

```text
W_B − W_A >= (10 + 8k)b
W_B − W_C >= (10 + 8k)a
D >= (10 + 8k)M.
```

For `k = 0` all three inequalities are equalities. This is the
[T21 grandchild grid](T21-grandchild-grid.md) with a common continuation.
A metric preserves all six costs exactly when `21 min(a, b) >= 20M`.

For `k >= 1` the range exceeds `3W`. No metric on the nine labels can
simultaneously realize all six costs, even with unrestricted individual
side lengths.

[Proof](../proofs/T43-multigenerational-cost-incompatibility.md) · [Numerical checks](../tests/test_t43_multigenerational_cost_incompatibility.py)
