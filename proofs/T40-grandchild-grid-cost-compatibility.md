---
id: T40
type: proof
title: Grandchild Grid Cost Compatibility
---

## Proof

Use the notation of [T40](../theorems/T40-grandchild-grid-cost-compatibility.md).

### The range of row costs

Adding the coordinates of each child given by the
[Berggren matrices](../glossary.md#berggren-geometric-generators) gives

```text
W_A =  5a − 5b + 7c
W_B =  5a + 5b + 7c
W_C = −5a + 5b + 7c.
```

The largest row cost is `W_B`. Its differences from `W_A` and `W_C`
are `10b` and `10a`. Thus the range is `Δ = 10M`.

### Necessity in every metric

Take two rows with corresponding vertices `x_j, y_j` for columns
`j = 1, 2, 3`. Write `d_j = d(x_j, y_j)`. The triangle inequality gives

```text
|d(x_j, x_k) − d(y_j, y_k)| <= d_j + d_k.
```

Sum over the three pairs and divide by two. Each connector occurs twice,
so the absolute difference of row semiperimeters is at most
`d_1 + d_2 + d_3`. Each connector is a side of a column triangle and hence
at most its semiperimeter `W`. Taking the two extreme rows gives `Δ <= 3W`.

### Sufficiency by construction

Suppose `Δ <= 3W`. Make a tree with three branches meeting at a junction,
one branch per column. For each row `i`, mark a point at distance
`h_i = W_i / 3` from the junction on each branch. The three heights are
positive and distinct because the two legs are positive and unequal.

Use path distance along the tree. Different columns in row `i` are
`2h_i` apart, giving semiperimeter `3h_i = W_i`. Each column lies along
one branch and has semiperimeter equal to its largest height minus its
smallest, namely `Δ / 3`.

Now add the following amount to the distance between any two labels
in different rows, leaving same-row distances unchanged.

```text
δ = (2/3)(W − Δ/3) >= 0.
```

The added term satisfies the triangle inequality. For endpoints in
different rows any two-edge route changes rows at least once. Adding
this term to the tree distance therefore preserves the metric axioms.
Each column gains `3δ/2` in semiperimeter, reaching exactly `W`.
All row semiperimeters remain unchanged.

### The threshold

Put `t = m/M`. The Pythagorean identity gives `c/M = sqrt(1 + t²)`.
Consequently `10M <= 3W` is equivalent to

```text
7 − 3t <= 3 sqrt(1 + t²).
```

Both sides are positive for `0 < t < 1`. Squaring gives
`49 − 42t + 9t² <= 9 + 9t²`, or `21t >= 20`. This proves part (a).

### The stronger Euclidean bound

Suppose a Euclidean placement exists. For the two extreme rows define
displacement vectors `u_j = x_j − y_j`. Each satisfies `||u_j|| <= W`.
The reverse triangle inequality for each pair of edge vectors gives

```text
2Δ <= sum over j < k of ||u_j − u_k||.
```

Expanding the squares yields

```text
sum over j < k of ||u_j − u_k||²
    = 3 sum over j of ||u_j||² − ||u_1 + u_2 + u_3||²
    <= 9W².
```

By Cauchy–Schwarz, `4Δ² <= 27W²`. But `Δ = 10M` and
`W <= (2 + sqrt(2))M < (7/2)M`. Thus

```text
27W² < (1323/4)M² < 400M² = 4Δ².
```

This contradiction proves part (b) in every Euclidean dimension.
