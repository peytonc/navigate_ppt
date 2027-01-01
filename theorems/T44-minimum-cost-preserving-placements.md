---
id: T44
type: theorem
title: Minimum Number of Cost-Preserving Placements
depends_on: [T38, T39, T40, T41, T43]
variables: [a, b, c, n, i, j, m, M, P]
---

## Summary

> Preserving only the triangle semiperimeters can save at most one
> placement. Only the first two complete layers can share a metric, and
> the starting triple determines whether they can.

## Definitions

Start with any primitive Pythagorean triple `(a, b, c)`. Put
`m = min(a, b)` and `M = max(a, b)` for this **starting** triple.
Number moves chronologically from 1 to `n`.

As in [T38](T38-multigenerational-triangle-conservation.md), layer `i`
groups the `3^n` words into triples by varying only move `i`. The prescribed
cost of each group is the perimeter of the parent just before move `i`.

A placement gives one metric on all `3^n` labels. It realizes a complete
layer if every group in that layer has its prescribed semiperimeter.
Individual distances may change, relaxing the requirement in
[T39](T39-metric-incompatibility-of-conserved-layers.md).

Let `P(n)` be the fewest placements such that each complete layer is
realized in at least one of them. Different placements may use different
metrics. Splitting one layer among several placements is excluded.

## Statement

### (a) Which layers can share a placement?

For `1 <= i < j <= n`, layers `i` and `j` admit a common metric if and
only if all three conditions hold.

- `i = 1`
- `j = 2`
- `21m >= 20M`

### (b) Minimum in general metric spaces

For `n = 1` one placement suffices. For every `n >= 2`,

```text
P(n) = n − 1    if 21m >= 20M
P(n) = n        if 21m < 20M.
```

### (c) Minimum in Euclidean spaces

If every placement must be Euclidean, the minimum is `n` for every
`n >= 1`. Individual layers can always be drawn in the plane.

The [one-ninth law](T41-one-ninth-law.md) counts individual compatible
grids. Realizing two entire layers requires every grid for that pair to
be compatible.

[Proof](../proofs/T44-minimum-cost-preserving-placements.md) · [Numerical checks](../tests/test_t44_minimum_cost_preserving_placements.py)
