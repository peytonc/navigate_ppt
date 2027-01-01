---
id: T39
type: proof
title: Metric Incompatibility of Conserved Layers
---

## Proof

### Two consecutive layers

Write `c_B` and `c_C` for the hypotenuses of the B-child and C-child. The [Berggren
transformations](../glossary.md#berggren-geometric-generators) of
[T01](../theorems/T01-linearized-state-transition.md) give

```text
c_B =  2a + 2b + 3c
c_C = −2a + 2b + 3c
c_B − c_C = 4a.
```

Use rows B and C and columns A and C of the [T21](../theorems/T21-grandchild-grid.md)
grid. Varying the second move gives the two A/C separations. Varying the first move
gives the two B/C separations.
[T38](../theorems/T38-multigenerational-triangle-conservation.md) preserves all four
under the common suffix `R`.

```text
D(BAR, BCR) = 2c_B
D(CAR, CCR) = 2c_C
D(BAR, CAR) = D(CCR, BCR) = 2a
```

In any metric space, applying the triangle inequality twice bounds the direct distance
by the length of the three-edge route. This would require

```text
2c_B <= 2a + 2c_C + 2a.
```

Subtracting the right side from the left gives

```text
2(c_B − c_C) − 4a = 8a − 4a = 4a > 0.
```

This proves Corollary B and rules out a common placement for consecutive layers.

### Any two distinct layers

Fix a prefix of length `i − 1` and call its triple `(a, b, c)`. Put `m = j − i − 1`.
Choose B for every intervening move and fix a common suffix `R` of length `n − j`.

Write `U` and `V` for the paths to the two parents immediately before move `j`. Append
`B B^m` and `C B^m` to the fixed prefix, respectively. Here `B^m` means `m` consecutive
B moves.

In geometric coordinates (odd leg, even leg, hypotenuse), the B-child minus C-child
difference from [T11](../theorems/T11-sibling-divergence.md) is

```text
(2a, 4a, 4a).
```

By linearity, as in [T15](../theorems/T15-differential-suffix-propagation.md), each
intervening B move maps a difference `(x, y, z)` to

```text
(x + 2y + 2z, 2x + y + 2z, 2x + 2y + 3z).
```

All three components stay positive and the third increases. Thus `c_U − c_V >= 4a`,
including the case `m = 0`.

In layer `j`, the A/C separations beneath `U` and `V` are `2c_U` and `2c_V`. In layer
`i`, the two connecting separations are still `2a`, since each pair has an identical
continuation after move `i`. Specifically, the direct edge from `UAR` to `UCR` exceeds
the route through `VAR` and `VCR` by

```text
2(c_U − c_V) − 4a >= 4a > 0.
```

Hence no two distinct layers admit a common placement.

### Counting placements

The theorem gives a lower bound of `n` placements. Within one layer the groups are
disjoint. Draw each group's B, C and A vertices at `(0, 0)`, `(2a, 0)` and `(0, 2b)`
using its own parent triple. The third side has length `2c` by the Pythagorean identity.
Translate the triangles apart so their vertices are distinct. One plane drawing per
layer therefore suffices, proving Corollary A.
