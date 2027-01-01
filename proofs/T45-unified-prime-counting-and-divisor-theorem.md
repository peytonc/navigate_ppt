---
id: T45
type: proof
title: Unified Prime Counting and Divisor Theorem
---

## Proof

Use the notation of [T45](../theorems/T45-unified-prime-counting-and-divisor-theorem.md).

### (a) Where prime powers occur

In [T01](../theorems/T01-linearized-state-transition.md) the root pair
is `(1,3)` and `a = pq`. Each move preserves `1 <= p < q` and
coprimality. For the order, in particular, `2q − p > q`. For the gcd,

```text
gcd(p, 2p+q) = gcd(q, 2q+p) = gcd(q, 2q−p) = gcd(p,q).
```

A preserves the first coordinate. B and C replace it by the previous
second coordinate, which exceeds 1. Once either occurs both coordinates
remain greater than 1. They are coprime, so their product has at least
two distinct prime divisors. Hence all prime and prime-power odd legs
occur on the all-A branch.

By [T02](../theorems/T02-trivial-path-existence.md), that branch lists
each odd integer from 3 through X once. This gives `π(X) − 1` primes.
For `a >= 3`, each of `Ω(a) = 1` and `τ(a) = 2` characterizes primes.
The condition `ω(a) = 1` includes all prime powers. Each higher odd
prime power has a unique prime base r and exponent `j >= 2`. At a fixed
j the possible bases are the odd primes through `X^(1/j)`, and there
are none if `3^j > X`. Summing gives H(X).

At depth n the only possible prime odd leg is `2n+3`. The difference
`π(2n+3) − π(2n+2)` counts that integer exactly when it is prime.
At the root this gives `π(3) − π(2) = 1`, excluding the even prime 2.

### (b) Counting pairs

Fix a node in `A_n`. Its positive divisors d correspond bijectively to
ordered pairs `(d,a/d)`. Every pair in the statement occurs at exactly
one such node. Keeping all pairs counts τ(a). Restricting d to primes
counts ω(a). A prime occurring to exponent e contributes the e possible
first coordinates `r, r^2, ..., r^e` under the prime-power condition,
giving Ω(a). Finally, a prime d with `m = 1` contributes exactly one pair
when a itself is prime. Summing over the branch proves the four counts.

### (c) Summing by first coordinate

For fixed d there are `Q(X/d)` admissible odd second coordinates before
excluding `(1,1)`. This pair occurs only in the unrestricted sum. Remove
it once to obtain the divisor total.

Alternatively, any pair with `d m <= X` has at least one coordinate at
most h, since `(h+1)^2 > X`. Count pairs with `d <= h`, double by
symmetry, then subtract the `Q(h)^2` pairs with both coordinates at
most h. All these pairs satisfy the upper bound because `h^2 <= X`.
Again remove `(1,1)` once.
