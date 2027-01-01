---
id: T37
type: proof
title: Universal Generation Geometry
---

## Proof

### From one parent to a generation

Apply the three [Berggren matrices](../glossary.md#berggren-geometric-generators)
to one parent `(a, b, c)`. Adding the two legs of each child gives
the middle column below.

| Child | Sum of legs | Hypotenuse |
| --- | --- | --- |
| A | `3a - 3b + 4c` | `2a - 2b + 3c` |
| B | `3a + 3b + 4c` | `2a + 2b + 3c` |
| C | `-3a + 3b + 4c` | `-2a + 2b + 3c` |
| Total | `3(a + b) + 12c` | `2(a + b) + 9c` |

Substitute `a + b = 2s - c`. The hypotenuses sum to `4s + 7c`.
Half the sum of both columns gives the total semiperimeter of the
three children,

```
(5(a + b) + 21c)/2 = (5(2s - c) + 21c)/2 = 5s + 8c.
```

Sum over the parents in generation `n`. Each child contributes once,
giving the two equations in [T37](../theorems/T37-universal-generation-geometry.md).
The calculation used no particular starting triple.

### Corollary A

Apply the equations twice and collect terms.

```
S(n+2) = 57 S(n) + 96 H(n) = 12 S(n+1) - 3 S(n)
H(n+2) = 48 S(n) + 81 H(n) = 12 H(n+1) - 3 H(n).
```

### Corollary B

Set `x(n) = S(n)/H(n)`. Division of the two equations gives

```
x(n+1) = (5 x(n) + 8)/(4 x(n) + 7).
```

A positive fixed point satisfies `4L^2 + 2L - 8 = 0`, so
`L = (sqrt(33) - 1)/4`. To prove convergence, subtract the same
fraction evaluated at `L` and simplify.

```
x(n+1) - L = 3 (x(n) - L) / ((4 x(n) + 7)(4L + 7)).
```

Every triangle satisfies `a + b > c`, hence `s > c` and `x(n) > 1`.
Also `L > 1`. The multiplier of the error is positive and less than
`3/121`. The error keeps its sign and its magnitude is bounded by
`(3/121)^n` times the initial magnitude, which tends to zero.
