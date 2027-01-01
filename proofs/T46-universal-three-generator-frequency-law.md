---
id: T46
type: proof
title: Universal Three-Generator Frequency Law
---

## Proof

Use the notation of [T46](../theorems/T46-universal-three-generator-frequency-law.md).
Sections I–III establish symmetry, persistence and the run-length law.
Sections IV–V convert block counts to elapsed moves. Section VI treats
adjacent pairs and maximal B runs.

### I. Finite statements from the angular formula

Use the endpoint vectors u and v from the [T45 proof](T45-prime-hypotenuse-suffix-extremes.md).
Keep the two coordinates in their original order and read the path
backwards, starting from the most recent move.
Set x=2||u||², y=||v||², d=u dot v. Initially (x,y,d)=(2,2,1).
The updates for prepending a letter are

```text
A    (x+2y+4d, y, d+y)
B    (x+2y+4d, 2x+y+4d, 3d+x+y)
C    (x, 2x+y+4d, d+x).
```

Switching x and y exchanges the A and C rules and preserves B.
The initial state is symmetric and f(w)=(4/π)arctan(1/d) depends
only on d. This proves the full word symmetry.

Given an ending w, the probabilities of the three earlier letters are
f(Aw)/f(w), f(Bw)/f(w), f(Cw)/f(w). These add to one by the angular
partition. Given Aw, the probability of one more A is

```text
arctan(1/(d+2y)) / arctan(1/(d+y)) > (d+y)/(d+2y) > 1/2.
```

The first inequality follows by strict concavity of arctan on positive
arguments. For w=A^j this tends to 1 because y=2 and d=1+2j.
For w=C^j it tends to 1/2 because x=2, d=1+2j and y=d²+1.
Symmetry proves the C statement.

For B use the determinant identity `xy=2(d²+1)` and put θ=arctan(1/d). Its conditional probability
is bounded by g(θ)/θ, where

```text
g(θ)=arctan(sin θ/(2 sqrt(2)+3 cos θ)).
```

Indeed x+y >= 2 sqrt(2(d²+1)). Since g(0)=0 and
g'(θ)=1/(3+2 sqrt(2) cos θ) increases, the largest ratio is at θ=π/4.
Equality holds at the empty word only.

### II. A finite interval that records block ends

The uniform angle in T45(a) is arctan(t), so the initial probability
density of the Euclid slope t in (0,1) is
4/[π(1+t²)]. Outside a countable set of boundaries the backwards
letters are the successive branches of the Romik map S. Its inverse
branches, in repository order, are

```text
A(t)=1/(2-t),      B(t)=1/(2+t),      C(t)=t/(1+2t).
```

Their images I_A, I_B, I_C are (1/2,1), (1/3,1/2), (0,1/3).
Romik [1, Theorems 3–4 and Section 3.3] proves conservativity
and ergodicity with invariant measure proportional to

```text
dμ(t) = h(t) dt,      h(t) = 1/[t(1-t)].
```

Use his return interval J=(1/5,2/3). The intervals for CC and
AA are (0,1/5) and (2/3,1) respectively. A visit occurs precisely at a B,
the last A of an A run or the last C of a C run in scanning order.
The first-return map U on J preserves `ν=μ|J/μ(J)` and is ergodic.
In the coordinate log(t/(1-t)), μ is ordinary length. Hence

```text
J_C=(1/5,1/3), J_B=(1/3,1/2), J_A=(1/2,2/3)
```

all have μ-mass log 2 and μ(J)=3 log 2. This proves equal block
shares by the ergodic theorem for U. Counting the possibly incomplete
blocks at the window edges changes each block count by at most two.
It remains to determine elapsed time per block. An ordinary finite
mean return-time argument would fail here.

### III. A conditional return-time identity

Start with t distributed according to ν. Write Y_i=U^i(t), and let
L_i be the number of S steps from Y_i to Y_{i+1}. The block starts
immediately after Y_i and ends at Y_{i+1}. Its type is given by
y=Y_{i+1}. A B block has length one.

For ν-almost every y in `J_s`, s=A or C, and integer r>=1, we claim

```text
Pr(L_i >= r | Y_{i+1}=y) = q_s(y)/(q_s(y)+r-1),

q_A(y)=y/(1-y),          q_C(y)=(1-y)/(2y).
```

To see this, fix a prospective length l>=1. The inverse branches for
the preceding visit are z composed with s^(l-1), for z a letter other
than s. These are exactly the possibilities because the l scanned
letters ending at y are all s and the preceding letter is different.
Write H_j(y)=h(s^j(y)) |(s^j)'(y)|. The invariant density equation for
S gives the joint density of y and length l. Specifically, put
`u = s^(l-1)(y)`. The sum over the two permitted preceding letters is

```text
Σ_{z ≠ s} h(z(u)) |z'(u)| = h(u) − h(s(u)) |s'(u)|.
```

Multiplying by `|(s^(l-1))'(y)| / μ(J)` gives the joint density
`(H_{l-1}(y) − H_l(y))/μ(J)`.
The marginal density of y is h(y)/μ(J). Direct substitution using

```text
A^j(y) = 1 - (1-y)/(1+j(1-y)),
C^j(y) = y/(1+2jy)
```

gives H_j(y)/h(y) = q_s(y)/(q_s(y)+j). Telescoping proves the claim.

Given either type, q has density 1/(q log 2) on (1,2). Integrating
the conditional tail gives

```text
(1/log 2) ∫_1^2 dq/(q+r−1) = log₂((r+1)/r).
```

Apply the ergodic theorem for U to the indicators of the block type
and of that type with length at least r. Their ratio gives the run
law in (e) along complete blocks. A growing window contains a diverging
number of complete blocks almost surely, with at most two boundary
runs affected. Subtracting successive tails gives the point masses.
The tail sum diverges, explaining how A and C runs can be as
numerous as B blocks while occupying many more positions.

### IV. The time scale and balance on a typical ending

For n complete return blocks, use the integer truncation level
K=ceil(n log n) for n>=2. For s=A,C let

```text
Z_i = 1{Y_{i+1} in J_s} min(L_i,K),   0 <= i < n.
```

The conditional tail and 1<=q<=2 give, uniformly in y,

```text
E[Z_i | Y_{i+1}=y] = 1{y in J_s} (q_s(y) log K + O(1)),
E[Z_i² | Y_{i+1}=y] = O(K).
```

The first estimate sums the tail. The second sums (2r-1) times that
tail for `r <= K`. The centered terms Z_i-E[Z_i|Y_{i+1}] are pairwise
orthogonal. For j > i the later centered term is a function of Y_{i+1},
since all subsequent visits and lengths are determined from there.
Thus the variance of their sum is O(nK), which is o((n log n)²).
Dividing the centered sum by n log n thus gives zero in probability
by Chebyshev's inequality. This uses no independence assumption.

Birkhoff's theorem applied to the bounded conditional coefficient
gives its limiting average as

```text
integral over J_s of q_s dν = 1/(3 log 2).
```

Here `log K / log n → 1`. The probability of any length exceeding K
among the n blocks is O(n/K) by the union bound, so truncation does not affect convergence
in probability. For both types the total letters of type s in these
n blocks, divided by n log n, converge in probability to 1/(3 log 2).
The B blocks have total length at most n, and their count divided by
n tends to 1/3. The total elapsed time divided by n log n therefore
converges in probability to a0=2/(3 log 2).

To invert this statement, choose any fixed `0 < δ < 1`. Take the integer
parts of (1-δ)k/(a0 log k) and (1+δ)k/(a0 log k) as two block counts.
At these indices the elapsed times divided by k converge in probability
to 1−δ and 1+δ respectively, since the logarithm of each index is
asymptotic to log k. With probability tending to one they bracket k. Counts
of each letter and block type through k are bounded by the counts at
these two times, up to window endpoints. Sending δ to zero proves
the letter and block limits in (c) and (d). The letter constant for
each of A and C is `1/(3 a0 log 2) = 1/2`. Each block constant is
`1/(3 a0) = (log 2)/2` from the three equal return masses.

These arguments started under ν. Under T45's angular distribution,
the first hit of J is finite almost surely and its distribution is
absolutely continuous with respect to ν. Indeed each finite iterate
is nonsingular on its countably many smooth branches. An event of
ν-probability tending to zero also has probability tending to zero
under any fixed absolutely continuous starting law. The finite initial
delay is negligible in probability on both scales. This transfers the
limits to T45. No almost-sure convergence of the individual letter
fractions along a single infinite trajectory is asserted.

### V. Why the expectations have the same constants

For each of the counts R_A, N_B, R_C we first bound the expected
number of new occurrences in any continuation of k steps, conditional
on the entire history so far. Scan backwards as in Section I. Mark an
A run as it starts in this scanning order. Immediately after an A,
the new d exceeds y, which stays fixed on further A steps. The
probability of at least j further A steps is

```text
arctan(1/(d+jy)) / arctan(1/d) >= 1/(1+j).
```

For C use x instead. Immediately after any B, choose the letter A or C
whose fixed coordinate is smaller. Call the smaller coordinate z.
Then z <= sqrt(2(d²+1)) <= 2d. The probability of j copies of that
letter is at least 1/(1+2j).

For a single one of the three counts, mark each occurrence in the
first k steps, plus the following repetitions just described, stopping
after at most k positions including the marked occurrence. Allow the
sample to extend to 2k-1 steps. These groups for the given count are
disjoint. For B there is no other B inside a marked repetition. For
A or C another start of the same run type is impossible inside it.
Each occurrence thus covers in conditional expectation at least

```text
H_k = sum from j=0 through k-1 of 1/(1+2j)
```

positions. The uniform expectation bound is `U_k=(2k-1)/H_k = O(k/log k)`.
If Z counts occurrences in k steps, condition just after each one to
count ordered-in-time pairs. Then `E[Z(Z-1)] <= 2 U_k E[Z]`. It follows
that Z log k/k is bounded in second moment for k>=2, hence uniformly
integrable. This upgrades the convergence in probability to convergence
in mean absolute error. Individual letter proportions are bounded
by one already. Symmetry now gives the two expectation expansions.

### VI. Adjacent pairs and ordinary B runs

Every pair except AA and CC starts at a visit to J in scanning order.
For a pair st in that order, integrate μ on `s(I_t)`, using the inverse
letter branch s from Section II. Evaluating the
endpoint log odds gives the following masses.

```text
AC, CA                  log(3/2) each
AB, BA, BC, CB          log(4/3) each
BB                      log(9/8)
```

For example, BB is the interval from 2/5 to 3/7, whose endpoint odds
are 2/3 and 3/4. Their ratio is 9/8. These seven masses sum to 3 log 2.
Reversing the scan only transposes this symmetric list. The ergodic
theorem at returns divides the masses by 3 log 2. The number of visits
multiplied by log k/k tends to (3 log 2)/2 by Section IV. This gives
the pair coefficients in (g). The total number of blocks bounds
all seven counts, so Section V also gives convergence in mean.

By [T41](../theorems/T41-one-ninth-law.md), the compatibility count differs
from the BB count by at most one, which disappears under this scaling.

The number R_B of maximal B runs is exactly N_B - N_BB. Its coefficient
is therefore (log 2 - log(9/8))/2 = log(16/9)/2. Dividing the three run
counts by their sum proves the ordinary-run proportions. Dividing N_B
by R_B proves the B run mean on the event of a nonzero denominator,
whose probability tends to one.

### VII. Taking the two limits together

By T45 every length-k ending has D(w) <= C (3+sqrt(8))^k for an
absolute constant C. If k tends to infinity with X and

```text
(3+sqrt(8))^k <= X^(3/10-ε),    0 < ε < 3/10 fixed,
```

T45(a) with ε/2 absorbs C. The resulting uniform relative error
transfers the convergence in probability and mean absolute error of
the normalized counts to triples with prime hypotenuse at most X
and path length at least k. Indeed the estimated frequencies sum to 1+o(1). After
normalization, expectations of nonnegative functions of the ending
are squeezed between 1-o(1) and 1+o(1) times their angular expectations.
This applies also to absolute errors. Exact mirror symmetry applies
to the limiting angular law. At finite X this argument does not give
the second-order corrections for the two expectations in (c) that
used exact symmetry.

## References

[1] Dan Romik, [The dynamics of Pythagorean triples](https://arxiv.org/abs/math/0406512).
Theorems 3–4 and Section 3.3 supply the invariant measure, interval model
and ergodic return map on J. Section 4.2 discusses sampling by hypotenuse.

[2] J. Aaronson, M. Thaler and R. Zweimüller, [Occupation times of sets
of infinite measure for ergodic transformations](https://doi.org/10.1017/S0143385704001051)
(2005). This is related background on occupation times. Sections III–V
above use the explicit return tails for this map.

The A and C run probabilities have the classical Gauss–Kuzmin form.
This application to T45 makes no claim of priority.
