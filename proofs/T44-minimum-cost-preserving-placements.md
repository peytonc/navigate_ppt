---
id: T44
type: proof
title: Minimum Number of Cost-Preserving Placements
---

## Proof

### Reduce a pair of layers to disjoint grids

Fix `i < j`. Holding every move except `i` and `j` fixed gives one
nine-word grid as in [T43](../theorems/T43-multigenerational-cost-incompatibility.md).
The `3^(n−2)` grids partition the generation. Every group of layer `i`
is a column of one grid, and every group of layer `j` is a row of one grid.

A common metric restricts to a metric on each grid. Conversely, if all
grids admit their prescribed costs, choose a realizing metric on each.
Choose `H > 0` larger than every within-grid distance and assign distance
`H` to all pairs in different grids. A triangle meeting two grids has
sides `H, H, d` with `d < H`. A triangle meeting three grids has three
equal sides. Thus the combined distances define a metric, and no prescribed
group uses a distance between grids.

### Classify the pairs

If `j > i + 1`, T43 rules out every grid for the pair.

If `j = i + 1` with `i >= 2`, choose any prefix of length `i − 1` ending
in A. By the [proof of T41](T41-one-ninth-law.md) the triple at that prefix
has shorter-to-longer leg ratio below `3/4`, hence below `20/21`.
By [T40(a)](../theorems/T40-grandchild-grid-cost-compatibility.md), this
grid fails. One failure rules out the complete pair.

For `i = 1` and `j = 2` the prefix is empty. The only varying choice
between grids is the fixed suffix after move 2. By
[T38](../theorems/T38-multigenerational-triangle-conservation.md)
it changes none of the six costs. Thus T40(a) gives the starting-triple
condition `21m >= 20M` on every grid. The construction above joins them
whenever that condition holds.

### Count the placements

Each layer separately is realizable in the plane by the disjoint-triangle
construction of [T39](T39-metric-incompatibility-of-conserved-layers.md).
If no pair can share a placement, exactly `n` are needed. If the first
two layers can share, realize them together and give each remaining layer
its own placement. This uses `n − 1`, and no further saving is possible
because every other pair is incompatible.

For Euclidean placements T40(b) also excludes layers 1 and 2. Hence the
minimum is `n` in every case, including `n = 1`.
