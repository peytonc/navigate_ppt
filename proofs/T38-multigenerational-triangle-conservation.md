---
id: T38
type: proof
title: Multigenerational Triangle Conservation
---

## Proof

### Conservation and the layer total

[T18](../theorems/T18-sibling-right-triangle.md) gives the three separations immediately after move k.
[T19](../theorems/T19-shadow-separation.md)
preserves each of them when the same remaining moves are applied
to all three children. Since (2a)² + (2b)² = (2c)², the triangle
remains right-angled at B and has semiperimeter 2s.

There are 3^(k−1) parents at depth k − 1. For each parent,
there are 3^(n−k) possible continuations. Fixing the path before k
and the continuation after k leaves precisely three choices at k.
Every path occurs in exactly one such group for this k.

Summing 2s over all parents gives 2S(k−1). Multiplying by the number
of continuations proves the formula in [T38](../theorems/T38-multigenerational-triangle-conservation.md).

### Corollary A. Total across all layers

Appending A, B, or C to all three paths makes three copies of each
existing group. Varying the new last move adds the sibling triangles
formed by the children of all nodes at generation n. Their total
semiperimeter is 2S(n).

For the second formula, put F(n) = 2H(n) − S(n). By [T37](../theorems/T37-universal-generation-geometry.md),

```
S(n+1) = 5S(n) + 8H(n),
H(n+1) = 4S(n) + 7H(n).
```

Subtracting gives F(n+1) = 3F(n) + 6S(n). Hence

```
F(n+1) − 3T(n+1) = 3 × [F(n) − 3T(n)].
```

Since T(0) = 0, we get F(n) − 3T(n) = 3^n × F(0), as claimed.

### Corollary B. Universal limiting distribution

T37 gives S(n)/H(n) → L = (√33 − 1)/4. Consequently,

```
H(n+1)/H(n) = 4S(n)/H(n) + 7  →  6 + √33.
```

Also, H(n+1) ≥ 7H(n), so 3^n/H(n) tends to zero. Dividing the
formula in Corollary A by H(n) gives

```
T(n)/H(n)  →  (2 − L)/3 > 0.
```

Thus T(n+1)/T(n) also tends to 6 + √33. The fraction of T(n)
inherited from earlier layers is

```
3T(n−1)/T(n)  →  3/(6 + √33) = 6 − √33.
```

Write r = 6 − √33. The newest layer therefore has limiting share
1 − r = √33 − 5.

For fixed d and n > d, the layer born at generation n − d has
been copied d times, tripling at each step. Its share is

```
G(n,n−d)/T(n)
  = 3^d × [T(n−d) − 3T(n−d−1)] / T(n)
  → r^d × (1 − r).
```

Adding the first m terms of this geometric series gives 1 − r^m.
Since 0 < r < 1, the limiting shares sum to 1.
