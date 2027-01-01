---
id: T43
type: proof
title: Multigenerational Cost Incompatibility
---

## Proof

### Propagate the two differences

Subtract the [Berggren child triples](../glossary.md#berggren-geometric-generators)
immediately after the first varying move. In geometric coordinates the
differences of [T11](../theorems/T11-sibling-divergence.md) are

```text
B-child − A-child = 2b (2, 1, 2)
B-child − C-child = 2a (1, 2, 2).
```

By linearity, as in [T15](../theorems/T15-differential-suffix-propagation.md),
the common word `S` acts on each difference by the same matrices.
Keep the scalar factors outside and let `(x, y, z)` denote either
unscaled vector as it evolves.

### A lower bound for every intervening word

Initially `x, y >= 1` and `z >= max(x, y)`. Write `u = z − x` and
`v = z − y`. Direct substitution gives the following update table.
The last column is the change in `x + y + z`.

| Move | x' | y' | z' − x' | z' − y' | Change in sum |
| --- | --- | --- | --- | --- | --- |
| A | x + 2v | 2x + z + v | x + z | v | 4x + 6v |
| B | x + 2y + 2z | 2x + y + 2z | x + z | y + z | 4x + 4y + 6z |
| C | 2y + z + u | y + 2u | u | y + z | 4y + 6u |

Every move preserves the inequalities and increases the sum by at least
4. The initial sum is 5, so after `k` moves the sum is at least `5 + 4k`.
Multiplying by `2b` and `2a` gives the two row-cost differences in
[T43](../theorems/T43-multigenerational-cost-incompatibility.md).
Both are positive, hence row B has the largest cost. Taking the larger
difference gives the bound on `D`.

### Apply the metric constraint

[T38](../theorems/T38-multigenerational-triangle-conservation.md)
preserves the prescribed column costs under the continuation `S Y R`
and the row costs under `R`. The argument for necessity in
[T40](T40-grandchild-grid-cost-compatibility.md) uses only the three
column semiperimeters and the triangle inequality. It requires `D <= 3W`.

For `k >= 1`, the bound above gives `D >= 18M`. Since `a, b <= M` and
`c <= sqrt(2)M`, we have `3W <= 3(2 + sqrt(2))M < 18M`. This is impossible.

For `k = 0` the difference sums are exactly 5 before rescaling.
All six costs are those of T40, so its necessary and sufficient condition
applies unchanged.
