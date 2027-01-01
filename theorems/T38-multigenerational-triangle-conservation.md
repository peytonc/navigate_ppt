---
id: T38
type: theorem
title: Multigenerational Triangle Conservation
depends_on: [T18, T19, T37]
variables: [a, b, c, s, n, k, S, H, D, G, T, d, m, r]
---

## Summary

> Vary one move in a path and hold all other moves fixed. The three
> resulting nodes form a right triangle with twice the side lengths
> of the PPT immediately before that move. Each additional generation triples
> the number of copies while preserving their side lengths.

## Definitions

Choose any primitive Pythagorean triple (PPT) as generation 0. Write each path in the order
the moves are taken, numbering them from 1 to n.

For a PPT (a, b, c), let a be the odd leg, b the even leg, c the
hypotenuse, and s = (a + b + c)/2. As in [T37](T37-universal-generation-geometry.md), let S(n) be the sum
of s over generation n and H(n) the sum of c over that generation.

We use the separation between nodes defined in [T19](T19-shadow-separation.md). For nodes with
PPTs (a, b, c) and (a', b', c'), this separation can be written as

```
D = √[2(cc' − aa' − bb')].
```

For each group below, the three separations are the sides of one
right triangle. Its semiperimeter is distinct from the sum of the
three individual PPT semiperimeters.

## Statement

For n ≥ 1 and 1 ≤ k ≤ n, group the paths of length n by varying only
move k. Call this collection of groups layer k. For example, the
paths AAC, ABC, and ACC form one group in layer 2 of generation 3.

### (a) Conservation of each triangle

Suppose the first k − 1 moves reach the parent (a, b, c). Label the
three final nodes A, B, and C according to their choice at move k.
For every common sequence of moves after k, their separations are

```
BC = 2a,     AB = 2b,     AC = 2c.
```

As in [T18](T18-sibling-right-triangle.md), the right angle is at B. The semiperimeter is a + b + c = 2s.
Each parent in generation k − 1 contributes exactly 3^(n−k) copies
of this triangle to layer k of generation n.

### (b) Exact layer total

Each layer partitions the 3^n nodes into 3^(n−1) groups of three.
Let G(n,k) be the sum of their triangle semiperimeters. Then

```
G(n,k) = 2 × 3^(n−k) × S(k−1).
```

### Corollary A. Total across all layers

Let T(0) = 0. For n ≥ 1, let T(n) = G(n,1) + ... + G(n,n).
This total counts each group once in its layer. Each node belongs
to one group in every layer.

```
T(n+1) = 3T(n) + 2S(n).
```

Equivalently, the two generation totals from T37 suffice to give

```
T(n) = [2H(n) − S(n) − 3^n × (2H(0) − S(0))] / 3.
```

### Corollary B. Universal limiting distribution

Count backward from the newest layer. Let d = 0 denote the last
move, d = 1 the next-to-last move, and so on. For every fixed
integer d ≥ 0, as n increases,

```
G(n,n−d) / T(n)  →  (√33 − 5) × (6 − √33)^d.
```

The limiting shares are the same for every starting PPT.

```
Newest layer                74.4563%
One layer earlier           19.0189%
Two layers earlier           4.8581%
Three layers earlier         1.2410%
```

For any fixed integer m ≥ 1, the newest m layers together have
limiting share 1 − (6 − √33)^m.
In the limit, the newest three account for about 98.3333% of the
total semiperimeter across all layers.

## Example. Generation 3 from (3, 4, 5)

The root's children have separations 6, 8, and 10. Their triangle
has semiperimeter 12. The three children's own PPTs have
semiperimeters 15, 35, and 20, giving S(1) = 70.

T37 gives S(0) = 6, S(1) = 70, and S(2) = 822. Each layer groups
the same 27 nodes into nine triangles. An underscore marks the move
that varies in one sample group from each layer.

```
Layer 1    _AA    G(3,1) = 2 × 9 ×   6 =   108
Layer 2    A_A    G(3,2) = 2 × 3 ×  70 =   420
Layer 3    AA_    G(3,3) = 2 × 1 × 822 = 1,644
```

```
T(3) = 108 + 420 + 1,644 = 2,172.
```

The newest layer contributes 1,644 / 2,172 ≈ 75.6906% at generation 3.
Its share approaches 74.4563% as the generation increases.

## Interpretation in arithmetic tensor geometry

Represent each group separately in a plane with B at (0, 0),
C at (2a, 0), and A at (0, 2b). A bit shared by these three sites
has geometric cost 2s. Assigning an independent bit to each group
makes G(n,k) and T(n) sums of these costs. The theorem itself
requires only the PPT separations and generation totals.

[OpenAI, Arithmetic tensor geometry, section 1.1](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026)

[Proof](../proofs/T38-multigenerational-triangle-conservation.md) ·
[Numerical checks](../tests/test_t38_multigenerational_triangle_conservation.py)
