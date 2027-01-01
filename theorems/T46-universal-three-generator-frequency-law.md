---
id: T46
type: theorem
title: Universal Three-Generator Frequency Law
depends_on: [T45, T41]
variables: [w, k, X, f, N_A, N_B, N_C, R_A, R_B, R_C, N_UV, r]
---

## Summary

> Under the limiting distribution of [T45](T45-prime-hypotenuse-suffix-extremes.md),
> A and C each occupy half of a long ending in the limit. B has vanishing
> share, yet its count grows on the scale k/log k. Counting runs changes
> the proportions because long A and C runs are common.

| Counting rule | A | B | C |
| --- | ---: | ---: | ---: |
| Individual letters | 1/2 | 0 | 1/2 |
| Maximal A runs, individual B moves, maximal C runs | 1/3 | 1/3 | 1/3 |
| Maximal runs of every letter | 35.33% | 29.33% | 35.33% |

## Definitions

From the standard root `(3,4,5)`, fix a length `k >= 1`. Give a word w of
length k probability `f(w)` from T45(a). This is its limiting share among
triples with prime hypotenuse at most X as X tends to infinity. Then
let k grow. The proof also gives a range for taking both limits together.

The same angular law applies to all primitive triples sampled by a
hypotenuse bound. Uniform sampling in one complete generation at depth
at least k gives each ending probability `3^(-k)` instead.

Write words chronologically. For each letter U, let `N_U` count its
occurrences and `R_U` its maximal runs within the window. Count
adjacent pairs `N_UV` with overlaps. For example, `AAABBCCBA` has
three B moves and two B runs. The middle counting rule in the table
gives six blocks, namely `AAA, B, B, CC, B, A`.

All logarithms are natural unless the base is given. Random limits
below are in probability. The scaled counts in (c), (d) and (g) also
converge in mean absolute error. Define a ratio as zero if its
denominator vanishes. For the ratios below that event has probability
tending to zero.

## Statement

### (a) Exact A/C symmetry

Swapping A and C everywhere while keeping B fixed preserves `f(w)`.
This holds even conditional on the positions of all the B moves.
In particular, for every k,

```text
E N_A = E N_C = (k − E N_B)/2.
```

### (b) Conditional probabilities

Given w, the probability that the immediately preceding letter is U
equals `f(Uw)/f(w)`. When w starts with A this probability for A is
strictly greater than 1/2. The same holds for C when w starts with C.
Over all such contexts, each repetition probability has infimum 1/2
and supremum 1. For every w, including the empty word,

```text
f(Bw)/f(w) <= 4 arctan(1/7)/π = 0.18066894...
```

Only the empty word attains the bound.

### (c) Individual letters

```text
(N_A, N_B, N_C)/k → (1/2, 0, 1/2).

E N_B ~ (log 2)/2 × k/log k
E N_A = E N_C = k/2 − ((log 2)/4 + o(1)) × k/log k.
```

The second-order expansion concerns expectations. No almost-sure
limit for the letter proportions along a single infinite path is claimed.

### (d) Three equally frequent block types

Let `c0 = (log 2)/2`. Counting B individually gives

```text
(log k / k) (R_A, N_B, R_C) → (c0, c0, c0).
```

Dividing by the total number of blocks gives the three equal shares.

### (e) A and C run lengths

For every fixed positive integer r, the fraction of A runs with length
at least r converges to `log₂(1 + 1/r)`. The same holds for C. The
limiting fraction with length exactly r is `log₂((r+1)²/(r(r+2)))`.
This limiting distribution over runs has infinite mean.

### (f) Maximal runs of all three letters

The sample mean B run length `N_B/R_B` tends to `log 2 / log(16/9)`.
Grouping consecutive B moves too gives

```text
(R_A, R_B, R_C) / (R_A + R_B + R_C)
    → (log 2, log(16/9), log 2) / (2 log 2 + log(16/9)).
```

### (g) Adjacent pairs and compatible parents

For each listed pair the quantity `(log k / k) N_UV` tends to the
specified value.

```text
AC, CA                 (1/2) log(3/2)
AB, BA, BC, CB         (1/2) log(4/3)
BB                     (1/2) log(9/8)
```

The remaining counts satisfy `N_AA = N_A − R_A` and `N_CC = N_C − R_C`.
In particular, `N_BB/N_B → log₂(9/8)`, about 16.99%.

By [T41](T41-one-ninth-law.md), each internal BB marks a parent with
a cost-compatible grandchild grid at the second B. Only the first
position can depend on a move outside the window or the depth-one
exception. The count of compatible parents at the k successive
positions thus differs from `N_BB` by at most one and has the same
scaled limit. T45's 3.10485% concerns the single final node. T41's
1/9 concerns one complete generation.

## Numerical checks

The validator enumerates words and checks equality of the integer
dot products for A/C mirror pairs. The following means use the angular
probabilities, rounded to six decimal places.

```text
Length       A           B           C
   1      0.409666    0.180669    0.409666
   3      1.264898    0.470204    1.264898
   6      2.582914    0.834173    2.582914
   9      3.920979    1.158042    3.920979
  12      5.270739    1.458522    5.270739
```

A separate simulation with seed 4603 sampled the angular transitions.
One million completed blocks gave 333,311 A runs, 333,379 individual
B moves and 333,310 C runs. The fractions of runs reaching length r were

```text
   r      A observed    C observed    Limit
   2       0.584043      0.585380     0.584963
   3       0.414892      0.416075     0.415037
  10       0.136776      0.137347     0.137504
 100       0.014362      0.014119     0.014355
```

Run from the repository root to reproduce the example.

```bash
python3 tests/test_t46_universal_three_generator_frequency_law.py --length 12 --blocks 1000000
```

The simulation illustrates the predictions under the angular model.
The limiting claims rely on the proof.

[Proof and references](../proofs/T46-universal-three-generator-frequency-law.md) · [Numerical checks](../tests/test_t46_universal_three_generator_frequency_law.py)
