---
id: T40
type: theorem
title: Grandchild Grid Cost Compatibility
depends_on: [T01, T18, T21, T38, T39]
variables: [a, b, c, m, M, W, W_A, W_B, W_C]
---

## Summary

> Can geometric information cost be conserved when geometric distance cannot?

Two primitive Pythagorean triples, `(195, 748, 773)` and `(627, 364, 725)`,
have different side lengths and the same semiperimeter, 858. The harder
question is whether six triangles sharing nine vertices can all keep their
semiperimeters at once.

[T39](T39-metric-incompatibility-of-conserved-layers.md) rules out keeping
all the original distances. If only the six semiperimeters must be kept, a
metric exists exactly when the shorter leg of the parent is at least
`20/21` of the longer leg. No Euclidean placement achieves this.

## Definitions

Start at any primitive Pythagorean triple `(a, b, c)` with odd leg `a`,
even leg `b` and hypotenuse `c`. Set

```text
m = min(a, b)      M = max(a, b)      W = a + b + c.
```

Arrange the grandchildren as in [T21](T21-grandchild-grid.md). The first
move selects a row and the second selects a column. For each child
`i` in `{A, B, C}`, write `W_i = a_i + b_i + c_i` for its perimeter.

By [T18](T18-sibling-right-triangle.md) and
[T38](T38-multigenerational-triangle-conservation.md), each row has
semiperimeter `W_i` and each column has semiperimeter `W`. These values
are the costs of independent shared bits in the separate planar triangles
of T38.

A grid is **cost-compatible** if there is a single metric on the nine
distinct labels giving all six prescribed semiperimeters. For three labels
`x, y, z` we use

```text
s(x, y, z) = (d(x, y) + d(y, z) + d(z, x)) / 2.
```

Only these six values are prescribed. Individual edge lengths may change.
The input triples are primitive Pythagorean triples. The new distances
need only satisfy the metric axioms, which allow equality in the triangle
inequality. In a general metric, “cost” here means this numerical
semiperimeter. The planar tensor interpretation of T38 requires a separate
Euclidean realization.

## Statement

### (a) General metric spaces

For every starting triple, the following conditions are equivalent.

1. The grandchild grid is cost-compatible.
2. `max(W_A, W_B, W_C) − min(W_A, W_B, W_C) <= 3W`.
3. `10M <= 3W`.
4. `21m >= 20M`.

The boundary is included.

### (b) Euclidean spaces

For every starting triple, no placement in a Euclidean space of any
dimension preserves all six prescribed semiperimeters simultaneously.

[T41](T41-one-ninth-law.md) counts the parents satisfying part (a) at
each depth of any subtree.

[Proof](../proofs/T40-grandchild-grid-cost-compatibility.md) · [Numerical checks](../tests/test_t40_grandchild_grid_cost_compatibility.py)
