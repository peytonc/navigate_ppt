---
id: T45
type: theorem
title: Unified Prime Counting and Divisor Theorem
depends_on: [T01, T02]
variables: [n, X, a, G_n, A_n, N_n, H, Q, d, m, r, j, h]
---

## Summary

> Through depth n, exactly π(2n+3) − 1 nodes have a prime odd leg.
> Every prime power on an odd leg occurs on the all-A branch. On that
> branch, a single count of ordered pairs gives four arithmetic identities.

## Definitions

Start at `(3,4,5)` at depth zero. For an integer `n >= 0`, put `X = 2n + 3`.
Let `G_n` contain every node at depths 0 through n, and let `A_n` be the
n+1 nodes on the all-A branch through depth n. Write `a` for the odd leg.
By [T02](T02-trivial-path-existence.md), the odd legs on `A_n` are
`3, 5, ..., X`. Odd legs elsewhere in `G_n` may exceed X.

- `π(x)` counts primes at most x, including 2 when `x >= 2`.
- `ω(a)` counts distinct prime divisors of a.
- `Ω(a)` counts prime factors of a with multiplicity.
- `τ(a)` counts positive divisors of a, including 1 and a.

## Statement

### (a) Counts over the entire tree through depth n

Let `N_n(condition)` count nodes in `G_n` satisfying the condition.
Let `H(X)` count odd prime powers `r^j <= X` with prime base r and
integer exponent `j >= 2`. Then

```text
N_n(a is prime) = N_n(Ω(a) = 1) = N_n(τ(a) = 2)
                = N_n(ω(a) = 1) − H(X)
                = π(X) − 1.

H(X) = Σ_{j >= 2, 3^j <= X} [π(X^(1/j)) − 1].
```

Each subtraction of 1 in a prime count excludes 2. The root bound
includes equality, and an empty sum is zero. At depth n alone the count
of prime odd legs is `π(2n+3) − π(2n+2)`, either zero or one.

### (b) Ordered pairs on the all-A branch

Form all ordered pairs of positive odd integers `(d,m)` with
`3 <= d m <= X`. Each row counts the pairs satisfying its condition.

| Count | Condition |
| --- | --- |
| π(X) − 1 | d is prime and m = 1 |
| Σ over A_n of ω(a) | d is prime |
| Σ over A_n of Ω(a) | d is a prime power, including primes |
| Σ over A_n of τ(a) | All pairs |

The last three sums count divisor occurrences on `A_n`. The same odd
leg can occur at several nodes in the full tree.

### (c) Equivalent sums

Let `Q(y) = floor((floor(y) + 1)/2)` count positive odd integers at most
`y >= 0`. Put `h = floor(sqrt(X))`. Below, r ranges over odd primes, j
over positive integers and d over positive odd integers.

```text
Σ_{A_n} ω(a) = Σ_{r <= X} Q(X/r)
Σ_{A_n} Ω(a) = Σ_{r^j <= X} Q(X/r^j)
Σ_{A_n} τ(a) = (Σ_{d <= X} Q(X/d)) − 1
             = 2 (Σ_{d <= h} Q(X/d)) − Q(h)^2 − 1.
```

## Example

At `n = 21`, `X = 45` and `π(45) = 14`. Through depth 21, exactly 13
nodes have prime odd legs. Those same nodes satisfy `Ω(a) = 1` and
`τ(a) = 2`. Exactly 16 nodes satisfy `ω(a) = 1`, including the three
additional odd legs 9, 25 and 27.

Across the 22 nodes on `A_21`, the sums of ω, Ω and τ are 28, 33 and 62.
For 45 alone the divisors are 1, 3, 5, 9, 15 and 45. The prime divisors
are 3 and 5, and the prime-power divisors are 3, 5 and 9. Thus
`ω(45) = 2`, `Ω(45) = 3` and `τ(45) = 6`.

[Proof](../proofs/T45-unified-prime-counting-and-divisor-theorem.md) · [Numerical checks](../tests/test_t45_unified_prime_counting_and_divisor_theorem.py)
