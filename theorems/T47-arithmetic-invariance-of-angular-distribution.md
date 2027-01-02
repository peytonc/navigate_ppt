---
id: T47
type: theorem
title: Arithmetic Invariance of Angular Distribution
depends_on: [T45, T46]
variables: [E, w, X, D, f, N_E, N_E_w]
---

## Summary

> When primitive Pythagorean triples are counted by hypotenuse, every
> fixed pattern of prime multiplicities gives the same limiting distribution
> of tree endings. In particular, the proportion of semiprimes within
> any fixed ending is asymptotic to their proportion in the whole tree.

## Statement

Count each primitive triple once, with odd leg first, from the root
`(3,4,5)`. Fix a nonempty multiset E of positive integers. A hypotenuse
has pattern E if the exponents of its distinct prime divisors, in any
order, form E. For instance, (2) means a prime square and (1,1) means
a product of two distinct primes.

Let N_E(X) count these nodes with hypotenuse c <= X. Let N_E,w(X)
count those whose chronological path ends in the fixed word w over
A, B, C. A path shorter than w contributes only to the denominator.

As X tends to infinity, for every fixed E and w,

```text
N_E,w(X) / N_E(X)  →  f(w) = (4/π) arctan(1/D(w)).
```

As in [T45](T45-prime-hypotenuse-suffix-extremes.md), D(w) is the dot
product of the images of (1,0) and (1,1) under the Euclid moves of w.
The empty word has D = 1 and f = 1.

## Consequences

1. **Semiprimes.** The formula holds separately for (2) and (1,1),
   and for their union. More generally it holds for every fixed finite
   union of patterns, including every fixed total number of prime factors
   counted with multiplicity.
2. **Relative frequency.** Let S and H count semiprime nodes and all
   nodes, respectively, with subscript w restricting either count to w.
   Then `(S_w(X)/H_w(X)) / (S(X)/H(X)) → 1`. Some endings contain more
   nodes than others. No fixed ending has a persistent proportional
   advantage for semiprimes.
3. **Long endings.** Taking X to infinity first and then the word length
   to infinity gives the limiting laws of
   [T46](T46-universal-three-generator-frequency-law.md) in each class.
   This theorem supplies no rate for a word length growing with X.

The sampling rule matters. The result concerns a hypotenuse bound.
It gives no distribution at a fixed generation or for one hypotenuse.

## Numerical check

The validator compares the observed shares of all 27 three-move endings
with f. Total variation is half the sum of absolute differences in shares.
For this comparison only, the four semiprime paths shorter than three
moves are excluded at each bound shown.

```text
X             Semiprime nodes   Eligible nodes   Total variation
    100,000             7,184            7,180         1.177437%
  1,000,000            68,944           68,940         0.361360%
 10,000,000           651,210          651,206         0.102357%
100,000,000         6,136,719        6,136,715         0.032894%
```

At the largest bound, 609 nodes have pattern (2) and 6,136,110 have
pattern (1,1). The combined data mainly reflect the latter class.
The proof covers both classes separately.

[Proof and references](../proofs/T47-arithmetic-invariance-of-angular-distribution.md) · [Validator](../tests/test_t47_arithmetic_invariance_of_angular_distribution.py)
