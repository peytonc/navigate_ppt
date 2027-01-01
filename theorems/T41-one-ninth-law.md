---
id: T41
type: theorem
title: One-Ninth Law for Cost-Compatible Grandchild Grids
depends_on: [T01, T40]
variables: [a, b, c, m, M, n]
---

## Summary

> Start at any primitive Pythagorean triple. From generation 2 onward,
> exactly one parent in every nine has a cost-compatible grandchild grid.
> These are precisely the paths ending in BB.

## Definitions

Count the starting triple as generation 0 and write moves in chronological
order. A parent at generation `n` has its own nine grandchildren at
generation `n + 2`. Test that grid using
[T40(a)](T40-grandchild-grid-cost-compatibility.md). The shorter leg `m`
and longer leg `M` of the parent must satisfy `21m >= 20M`.

The count concerns local grids, each allowed its own metric. It imposes
no common placement across different grids. T40(b) still rules out a
Euclidean placement even for a single grid.

## Statement

For every starting primitive Pythagorean triple and every `n >= 2`, a
generation-`n` parent has a cost-compatible grid if and only if its last
two moves are both B.

Equivalently, fix any prefix of length `n − 2`. Among its nine two-move
extensions exactly one, BB, gives a parent whose grid is cost-compatible.
Thus the count and proportion at generation `n` are

```text
Compatible parents = 3^(n − 2)
Total parents      = 3^n
Proportion         = 1/9.
```

The proportion is exact at every such generation. At generations 0 and 1
the answer depends on the starting triple.

[Proof](../proofs/T41-one-ninth-law.md) · [Numerical checks](../tests/test_t41_one_ninth_law.py)
