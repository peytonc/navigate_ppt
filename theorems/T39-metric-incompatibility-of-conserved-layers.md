---
id: T39
type: theorem
title: Metric Incompatibility of Conserved Layers
depends_on: [T01, T11, T15, T18, T19, T21, T38]
variables: [a, b, c, n, i, j, k, D, R]
---

## Summary

> Each layer can be drawn in the plane, but no two distinct layers can share
> one placement of the nodes while preserving all their prescribed side lengths.

[T21](T21-grandchild-grid.md) gives the rows and columns of the grandchild grid.
[T38](T38-multigenerational-triangle-conservation.md) preserves those triangles
under common continuations. Here we ask whether the rows and columns can
simultaneously have their prescribed lengths in a metric space.

## Definitions

Start with any primitive Pythagorean triple `(a, b, c)`, with odd leg `a`, even leg `b`
and hypotenuse `c`. Write moves in chronological order. For example, `BA` means take the
B-child, then its A-child.

At generation `n`, **layer k** groups the words of length `n` into triples by varying
only move `k`. If the prefix before that move reaches a parent with sides `(a, b, c)`,
[T18](T18-sibling-right-triangle.md), [T19](T19-shadow-separation.md) and T38 prescribe
the following separations for every common suffix `R`.

```text
D(BR, CR) = 2a
D(AR, BR) = 2b
D(AR, CR) = 2c
```

The common prefix is omitted. Here `D` denotes a prescribed separation. We assume no
triangle inequality for `D`.

A **placement** assigns one fixed point to each word of length `n` in a metric space. It
realizes a layer if every triangle in that layer has all three prescribed distances.

## Statement

For every generation `n >= 2` and every pair of layers `1 <= i < j <= n`, no placement
realizes both layers. This holds in every metric space, including Euclidean spaces of
any dimension.

### Corollary A. Minimum number of placements

Exactly `n` placements are necessary and sufficient to realize all `n` layers of
generation `n >= 1`, provided each complete layer must be realized in at least one
placement.

### Corollary B. The odd leg determines an exact excess of 4a

Choose any parent and any common suffix `R`, possibly empty. Consider the four
descendants `BAR`, `BCR`, `CAR` and `CCR`. The prescribed direct separation from `BAR`
to `BCR` exceeds the length of the route through `CAR` and `CCR` by exactly `4a`.

```text
D(BAR, BCR) − [D(BAR, CAR) + D(CAR, CCR) + D(CCR, BCR)] = 4a.
```

This excess depends only on the odd leg of the chosen parent. It measures the violation
for this particular route. Other choices of four nodes can give different excesses.

## Example from (3, 4, 5)

The B-child has hypotenuse 29 and the C-child has hypotenuse 17. With an empty suffix,
the prescribed direct separation from BA to BC is 58. The route through CA and CC has
length 46.

```text
Direct       BA to BC                    58
Via CA, CC   BA to CA to CC to BC        6 + 34 + 6 = 46
Excess                                   58 − 46 = 12 = 4 × 3
```

## What knowing the odd leg determines

Knowing `a` fixes the B/C separation `2a` under every common continuation and the excess
`4a` in Corollary B. It generally leaves the individual children undetermined.

For example, both `(15, 8, 17)` and `(15, 112, 113)` are primitive Pythagorean triples.
Their sibling triangles have side lengths `(30, 16, 34)` and `(30, 224, 226)` in BC, AB,
AC order. Both give the same B/C separation of 30 and the same four-node excess of 60.

The separate triangle placements used in Theorem 38 remain valid. The obstruction arises
when two complete layers must assign the same point to each shared node.

[Proof](../proofs/T39-metric-incompatibility-of-conserved-layers.md) · [Numerical checks](../tests/test_t39_metric_incompatibility_of_conserved_layers.py)
