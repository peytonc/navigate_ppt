---
id: T47
type: proof
title: Arithmetic Invariance of Angular Distribution
---

## Proof

Use the notation of [T47](../theorems/T47-arithmetic-invariance-of-angular-distribution.md).
Write s for the number of entries of E and r for their sum. Both are fixed.

### 1. Count directions before folding by conjugation

The Euclid parameters satisfy c = m² + n² with m > n > 0 coprime
and of opposite parity. Work with the direction of m + in modulo
π/2, so multiplication by a Gaussian unit has no effect.

Only primes p ≡ 1 mod 4 can divide c. Indeed c is odd and a prime
3 mod 4 dividing a sum of two squares would divide both coordinates.
Call primes 1 mod 4 split primes. For each such p choose one Gaussian
prime above it and denote its angle by θ_p. Its conjugate has angle −θ_p.

By unique factorization in the Gaussian integers, each power p^e
in c must be assigned wholly to one of these two conjugates.
Using both would make the coordinates divisible by p. Conversely,
each such choice for every prime gives a primitive representation
of odd norm c. For c with pattern E there are thus 2^s directions
modulo π/2. Conjugation pairs them with no fixed point, since a
primitive point of odd norm greater than one lies on neither an axis
nor a diagonal. Each pair gives one triple.

Let M(X) count integers c <= X of pattern E supported on split primes.
It tends to infinity by varying one prime with the others fixed.
There are 2^s M(X) directions, counted with multiplicity, and
N_E(X) = 2^(s−1) M(X) nodes.

### 2. A uniform bound for the prime sums

Fix a nonzero integer h. By the Weyl criterion on the circle of
circumference π/2, it suffices to show that the mean of exp(4ihθ)
over these directions tends to zero.

Let P(Y) count split primes up to Y. For every exponent e in E put

```text
B_e(t) = sum over split primes p <= t of
         [exp(4ih e θ_p) + exp(−4ih e θ_p)].
```

Hecke's angular equidistribution theorem [1, equation (1.1)] gives
B_e(t) = o(P(t)), since the product h e is nonzero. In passing from prime ideals
to the two directions per split prime, the inert primes of norm p²
and the ramified prime above 2 have negligible weight. There are
O(√t + 1) of them, while P(t) is asymptotic to t/(2 log t) by the
prime number theorem in arithmetic progressions.

Consequently, uniformly over e in E and 0 <= L <= Y,

```text
|B_e(Y) − B_e(L)| = o(P(Y))     as Y → ∞.
```

Indeed, beyond any sufficiently large fixed threshold the two
endpoint sums are each at most ε P(Y) in absolute value. Below that
threshold they are bounded by a constant. The finite set E allows
one threshold for all its entries. The bound uses the full upper
count P(Y), even when the interval (L,Y] contains few primes.

### 3. Sum the errors over all groups

Group each c by its largest prime p, writing c = d p^e with p
strictly larger than every prime of d. For each distinct value e
in E, d ranges over products of split primes of pattern E with
one copy of e removed. Use d = 1 for the empty pattern. Put

```text
L = largest prime of d, or 1 if d = 1,
Y = (X/d)^(1/e).
```

Retain only groups with L < Y. Since d <= Y^(r−e), every such group
has Y >= X^(1/r). For any fixed assignment of conjugates for d, its
direction contributes a complex multiplier of modulus one to the
sum for p. The sum for p is exactly B_e(Y) − B_e(L). There are
2^(s−1) assignments for d. The bound in Section 2 therefore holds
in every group with one common error coefficient tending to zero.

The key estimate, summed over retained pairs (e,d), is

```text
sum P(Y) <= 2s M(X)     for all sufficiently large X.
```

To prove it, temporarily allow every split prime p <= Y except
those dividing d. At most s−1 primes are excluded, so at least
P(Y)/2 choices remain uniformly for large X. Each choice gives
an integer d p^e counted by M(X). Each resulting integer can occur
at most s times, since specifying the distinguished prime recovers
both e and d. This proves the estimate even for repeated exponents.

Thus the total exponential sum is o(2^s M(X)). Dividing by the
number of directions and applying the Weyl criterion proves uniform
distribution modulo π/2. No independence of the prime angles was
assumed.

### 4. Pass to tree endings

Folding conjugate pairs into (0,π/4) gives the uniform probability
measure of density 4/π there. Each interval has two reflected copies
of equal width before folding. The [T45 proof](T45-prime-hypotenuse-suffix-extremes.md)
identifies the ending w with the open Euclid-angle interval of width
arctan(1/D(w)). Its endpoints have limiting measure zero. Multiplying
the width by 4/π proves the formula.

For a finite union the share is a weighted average of finitely many
shares with the same limit. For any fixed total r there are only
finitely many partitions of r. For unrestricted triples, Romik [2,
Lemma 7] gives uniform arc length for (a/c,b/c). The corresponding
angle is twice the Euclid angle, hence H_w/H tends to the same
positive f(w). Dividing S_w/S by H_w/H proves the relative-frequency
claim. Finally, at each fixed length the entire finite law agrees in
the limit with the law used in T46, which proves the iterated-limit
claim.

## References

[1] Zeév Rudnick and Ezra Waxman, [Angles of Gaussian primes](https://arxiv.org/abs/1705.07498),
equation (1.1), for Hecke's theorem on prime ideal angles.

[2] Dan Romik, [The dynamics of Pythagorean triples](https://arxiv.org/abs/math/0406512),
Lemma 7, for the distribution of unrestricted primitive triples.

This proof applies classical equidistribution results to the tree
intervals of T45. It makes no claim of publication priority.
