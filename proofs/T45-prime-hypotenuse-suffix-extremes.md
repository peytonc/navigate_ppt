---
id: T45
type: proof
title: Extremal Suffix Frequencies for Prime Hypotenuses
---

## Proof

Use the notation of [T45](../theorems/T45-prime-hypotenuse-suffix-extremes.md).

### From words to prime counts

The Euclid coordinates give (a,even leg,c)=(m²-n²,2mn,m²+n²).
The three moves in the statement follow from [T01](../theorems/T01-linearized-state-transition.md) by setting p=m-n and q=m+n.
For the slope t=n/m, the forward maps are

```text
A: 1/(2-t),     B: 1/(2+t),     C: t/(1+2t).
```

On `0 < t < 1` their open images are respectively (1/2,1), (1/3,1/2)
and (0,1/3). The root slope is 1/2. The reduced slope 1/3 cannot
represent a primitive triple since its two coordinates are both odd.
Thus every non-root triple belongs to precisely one open image, and
the root belongs to none. Repeatedly removing the last letter proves
that ending in w is equivalent to the slope being strictly between
the slopes of u and v. This also deals with paths shorter than w.

Every move has determinant ±1. Thus |det(u,v)|=1, and the angle between
the two rays has width δ(w)=arctan(1/D(w)). This is the angle in the
(m,n) plane. The acute angle opposite the even leg is twice the Euclid angle.

Each rational prime c = 1 mod 4 has a unique representation m²+n²=c
with m>n>0. Its two coordinates are coprime and of opposite parity.
Conversely every prime hypotenuse occurs this way. This is the classical
two-square theorem with uniqueness, or equivalently unique factorization
in the Gaussian integers. The sector 0 < arg(m+in) < π/4 chooses exactly
one of the two conjugate prime ideals above c, up to units. The prime 2
is on the excluded diagonal. Hence P(X) is the number of primes <= X
congruent to 1 modulo 4.

Use the Gaussian prime sector theorem of Ricci as stated on page 1 of [Stucky](https://arxiv.org/abs/2008.11325),
also the full-radius case of [2, Theorem 1.1]. In an angular interval of
width δ >= X^(-3/10+η), for fixed η>0, the sum of Gaussian von Mangoldt
weights for norms <= X is asymptotic to 2δX/π uniformly in direction.
The weight on a prime ideal is the log of its norm.

For clarity about the uniformity in (a), arctan(1/D) >= 1/(2D) for
D >= 1. We can take η = ε/2 for all large X. A boundary ray contributes
at most O(sqrt(X) log X) in weight by counting lattice points. Higher
prime ideal powers contribute O(sqrt(X) log² X) even in the full circle,
since there are O(Y) ideals of norm <= Y and O(log X) exponents.
Inert primes of norm p² and the ramified prime are negligible as well.
These errors are o(δX) throughout the stated range.

Here is a direct removal of the log weight. In our sector the number
of lattice points of norm <= Y is O(δY + sqrt(Y) + 1), by covering the
sector by unit squares and bounding the area of its boundary strip.
Take Y = X/(log X)^3. The contribution below Y is o(δX/log X) in count
and o(δX) in weight. Above Y the log weights are uniformly (1+o(1))log X.
This gives the first formula in (a). For the empty word D=1, so
P(X) ~ X/(2 log X). Division gives f(w).

### Comparing A and C at fixed B positions

Build an ending from right to left, prepending one earlier letter at
each step. Thus prepending A to w replaces (u,v) by (u+v,v), since
A u0=u0+v0 and A v0=v0. Prepending C gives (u,2u+v), and prepending
B gives (u+v,2u+v).

Let `x <= y` be the sorted values of `2||u||²` and `||v||²`, and `d = u dot v`.
Initially (x,y,d)=z0. The determinant identity gives

```text
xy = 2(d²+1),    (x+y)/2 >= sqrt(2(d²+1)) > sqrt(2) d.
```

Squaring the preceding endpoint updates and sorting gives these rules
for z=(x,y,d)^T.

```text
B                  Tz = (2x+y+4d, x+2y+4d, x+y+3d)^T
Smaller A,C choice Gz = (x, 2x+y+4d, x+d)^T
Larger A,C choice  Fz = (y, x+2y+4d, y+d)^T
```

Here G,F are the smaller and larger choices in every coordinate.
Indeed Fz-Gz=(y-x)(1,1,1)^T. All three matrices have nonnegative
entries. If two states are ordered coordinatewise and the third
coordinates differ strictly, every update preserves both properties.
Thus for any fixed locations of B, the minimum D uses G throughout
and the maximum uses F throughout. Once a non-B step has occurred,
`x < y` holds forever. There is no further tie in choosing A or C.

In the original, unsorted coordinates G keeps the smaller coordinate
fixed. Repeating G without an intervening B repeats the same letter.
F keeps the larger coordinate and makes the other one strictly larger,
so repeating F alternates letters. It remains to optimize the locations
of the B moves. This step is essential because T and F do not commute.

### Minimum D with b copies of B

Let e=(0,0,1) be a row vector. For j >= 0 write

```text
e T^j = (α_j,α_j,β_j).
α_0=0, β_0=1,
α_{j+1}=3α_j+β_j,   β_{j+1}=8α_j+3β_j.
```

In particular β_j²-8α_j²=1 and α_j>0 for j>0. On vectors (t,t,s)^T,
T sends (t,s) to (3t+4s,2t+3s). It follows by induction that

```text
t_{i+j} = β_j t_i + 4α_j s_i.
```

Write G=I+N. The entries of N are nonnegative. Expand the product of
the b copies of T and h copies of I+N. The term with no N contributes
s_b to D. For one selected N, let i be the number of T steps already
applied and j the number still to come, so i+j=b. Its contribution is

```text
e T^j N T^i z0
  = α_j(2t_i+4s_i) + β_j t_i
  = t_b + 2α_j t_i.
```

All terms involving two or more copies of N are nonnegative. Therefore

```text
D >= s_b + h t_b + 2 Σ α_j t_i,
```

where the sum runs over the h non-B positions with i,j defined above.
There is a strict penalty if any non-B step precedes a T in the
right-to-left construction. Applying all b copies of T first, then h
copies of G, keeps x=t_b fixed during the G steps and adds t_b to d
each time. It attains s_b+h t_b. On reversing to chronological order,
the only minimizers are the two constant-letter blocks followed by B^b.

### Maximum D with b copies of B

Only F and T remain. We prove that, in order of application, moving
the last T that precedes an F past the remaining block of F steps
strictly increases D. This comparison includes any T steps after the
block, so it can be used repeatedly.

For r >= 1 put C_r = T F^r - F^r T. The two rows needed are

```text
e C_r       = (-u_r, v_r, 0),
(1,1,0) C_r = (-2v_r, 2v_r, -4(v_r-u_r)),
```

with v_r > u_r > 0. Here u_r and v_r are scalar coefficients unrelated
to the endpoint vectors. For a verification, at r=0,1,2 the pairs are
(0,0), (1,3), (4,8), respectively, by multiplication. Since the
characteristic polynomial of F is (z+1)(z²-4z+1), every entry of C_r
satisfies

```text
a_{r+3} = 3a_{r+2} + 3a_{r+1} - a_r.
```

Thus both row identities follow from the three initial cases.
The sequences u_r and v_r-u_r start with 0,1,4 and 0,2,4. For either sequence, the recurrence gives
`a_{r+3} - a_{r+2} = 2a_{r+2} + 3a_{r+1} - a_r > 0` inductively.

If the right-to-left construction has a T followed later by an F, take
the last such T. The rest of the construction is F^r then T^i, with
r >= 1. Let z=(x,y,d)^T be the state before that T. The gain in D from
performing F^r first, then that T and the final i copies of T, is

```text
e T^i C_r z
  = (v_r-u_r) [β_i (x+y)/2 - 4α_i d]
    + [β_i(u_r+v_r)/2 + 2α_i v_r] (y-x).
```

The first bracket is strictly positive because (x+y)/2 > sqrt(2)d
and β_i² = 8α_i²+1. The second term is nonnegative since y >= x.
This proves strict improvement. Each exchange reduces the number of
T-before-F pairs in application order. At the unique maximizing order,
all F steps precede all T steps. Thus D = [T^b F^h z0]_3.
Chronologically the B block comes first, followed by alternating
letters. This proves the classifications and all equality cases.

### Size of the difference

Write λ=3+sqrt(8), μ=2+sqrt(3). Use U ≍ V to mean upper and lower
bounds by fixed positive constant multiples, independent of h and b.

The two-coordinate recurrence for the minimum gives t_b ≍ s_b ≍ λ^b.
The matrix F has a strictly positive power (F² is positive) and its
largest eigenvalue is μ by the characteristic polynomial above. Hence
each coordinate of F^h z0 is ≍ μ^h by the Perron–Frobenius theorem,
including h=0 after adjusting constants. The row e T^b has nonnegative
entries and row sum ≍ λ^b by its recurrence. Consequently

```text
min D ≍ (h+1)λ^b,     max D ≍ μ^h λ^b.
```

For D >= 1, 1/(2D) <= arctan(1/D) <= 1/D. This proves (c).

A useful uniform consequence follows from (a). For a fixed ε>0 with
`2ε < 3/10`, if λ^b μ^h <= X^(3/10 - 2ε), the prime count asymptotic
holds simultaneously for all endings in the class. This gives a range
of increasing word lengths without checking each angular width. It
does not rank finite counts when two main terms are extremely close.

## References

[1] Dan Romik, [The dynamics of Pythagorean triples](https://arxiv.org/abs/math/0406512)
(2008), Section 4.2, Lemma 7 and Theorem 8. This gives the angular
distribution for all primitive triples ordered by hypotenuse.

[2] Joshua Stucky, [Gaussian Primes in Narrow Sectors](https://doi.org/10.1093/qmath/haab009),
The Quarterly Journal of Mathematics 72 (2021), 1357–1377.
Page 1 of the [preprint](https://arxiv.org/abs/2008.11325) states the Ricci
estimate used in (a). Theorem 1.1 treats short norm intervals as well.

[3] Byungchul Cha and Dong Han Kim, [Intrinsic Diophantine approximation
on the unit circle and its Lagrange spectrum](https://doi.org/10.5802/aif.3522),
Annales de l'Institut Fourier 73 (2023), 101–161. Related work on Romik
digits, intervals and matrices.
