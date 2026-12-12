# Exact controls

Run from this directory with Python 3.10 or later and the
standard library only.

```sh
python3 -B replay.py
python3 -B single.py
```

[The output](output.txt) records the determinant residues,
the moment tests and the normalized log rates.
[The records](records.json) give the integers behind the
rates, including all local exponents and witness seeds.

## 1. Finite determinant lemma

[The arithmetic module](matrix.py) uses rational arithmetic
for (1) with $X=0$ and its derivative. It computes $w$ and
its derivative from these values. For $2\le m<50$ for $F_m$
and $1\le m<50$ for $K_m$, `coarse()` computes every required
determinant by elimination modulo $1000003$, checking primality
by trial division and each denominator by inversion. All
residues are nonzero. This finite certificate completes the
[nonvanishing proof](local.md).

## 2. Moment controls

[The replay](replay.py) computes both moment lists in (8)
at $(n,p)=(96,167),(144,227),(240,383)$. At node $i$,
it takes the derivative of the numerator after removing the
double pole, using
$$
 \frac{d}{dZ}\log((Z-i)^2 W(Z))\Big|_{Z=i}=
  2\sum_{j\in B}\frac1{i-j}-2\sum_{j\in A\setminus\{i\}}\frac1{i-j}.
$$
This denotes the logarithmic derivative in the finite field.
It checks (10) on all monomials through degree $2d-2$ for
both functionals and the row rank of the two moment blocks
of height $\lfloor d/8\rfloor+1$ and width $d$ in (9) with
$X=0$. With $l=b$ the joint ranks are $18,22,36$.
With $l=44,70,119$ the ranks are $10,12,18$.
The latter choices put the retained labels strictly below $n/2$.
For every interval tested the replay also splits the low labels
into seven consecutive parts. It checks all denominators, weight
ratios and congruences modulo $p^6$ for the replacement in
[the height theorem](heights.md). These tests check normalization.
The [unbounded lemma](pearson.md) has a separate proof.

## 3. Bounds with four trace equations

Take $r=e=1$, $V=W=\mathbb Q^n$ in [the theorem](proof.md),
using (3) and (4) without the additional commutation equations.
Write $M=X/D'$ with $X$ integral, $D'>0$ minimal.
For each odd prime $p\le 2n$ set $a=\nu_p(D')$.
The local input lattice for $v$ before the trace equations
is cut out by
$$
               Xv\equiv XDv\equiv0\pmod {p^a}.
$$
For $u$ use $X^t$. The function `generators` stacks the two
systems. At a unit pivot it retains $p^a$ times the corresponding
basis vector as a solution and substitutes for its coefficient
in the others. When there is no unit it divides all coefficients
and the modulus by $p$. This generates the entire solution lattice
by induction on the dimension and the exponent. The least
valuation of a dot product across the two lists of generators
therefore gives the unrestricted local minimum, a lower bound
for the trace problem.

For each upper bound, take an integer column combination $v$
and five integer row combinations $u_j$, with coefficients
given by `combo` from the saved seed. Form the $4$ by $5$
matrix with entries
$$
      u_j^t O(2X-D'I_n)v,\qquad O=I_n,D,U,DU.
$$
Its signed maximal minors divided by their gcd give an
integer kernel vector, using only candidates with a nonzero
minor. Take $u$ to be the resulting combination of the five
rows. The program checks the four trace equations exactly,
both pairs of congruences and $\nu_p(u^t v)$ directly.
Multiplying away denominators prime to $p$ gives global
admissibility without changing the tested valuation. Thus
each recorded quadruple `[prime, lower, upper, seed]` bounds
the local minimum even though the pairs vary with $p$.

For every $p>2n$, (3) is automatic on $p$-integral vectors.
Set $v=e_0$. In the four vectors $O(2M-I_n)e_0$ use the
consecutive coordinates $1,\ldots,4$ and $2,\ldots,5$.
In that order the two determinants equal
$$
             \frac{2599}{40642560000},\qquad
             -\frac{891739601}{811160469504000000}.
$$
Their reduced numerators have gcd $23\le 2n$ in all four
sizes. One minor is thus a unit. Set $u_0=1$, use that
minor to solve (4) over the $p$-integral rationals, and set
all remaining coordinates to zero. This gives upper cost
zero at every such prime.

The products $L,U_0$ of the prime powers using the lower
and upper exponents satisfy $L\mid\gamma_n\mid U_0$. The
rates in [§1](proof.md) are $\log L/n$ and $\log U_0/n$
rounded to six decimals. For $1\le y\le2$ the replay
uses the odd log series through degree $31$ in $z=(y-1)/(y+1)$
with remainder between zero and $2z^{33}/(33(1-z^2))$, after
extracting powers of two. Both endpoints round identically.
These are bounds on the actual odd gcd. We make no claim
of exact finite equality for the coupled problem.

## 4. Array controls

Under the same four trace equations, at
$(n,p)=(16,5),(32,13),(48,23),(64,31)$ the witness loop
also checks the [joint pairing array](span.md). It runs
successive seeds from one, testing the same exact membership
and trace equations and divisibility of the four entries by
$p^4$. At each size the four-coordinate vectors divided by
$p^4$ attain rank four modulo $p$ within $24$ seeds.

## 5. Clearing factors and height rates

At $n=16,32,48,64$ the program checks the displacement for
$D$ on all entries and (12) on its entire indicated range.
It checks $A_n$ on the full
matrix $M$ and $B_n$ on all columns $j<n/2$. The normalized
log rates of [§1](heights.md) are as follows.

| $n$ | $\log A_n/n$ | $\log B_n/n$ |
|---:|---:|---:|
| 16 | 5.245140 | 4.262988 |
| 32 | 5.152406 | 4.305702 |
| 48 | 5.042033 | 4.246336 |
| 64 | 5.277087 | 4.358414 |

The rational log series also checks $C_1<4.387$ and the
row rate below $13.44$ in the asymptotic proof, together with
the numerical comparison in (20). No effective
starting size for (18) is asserted.

## 6. One odd pairing per size

[The second replay](single.py) constructs a single pair at each
size of §3 with the same four trace constraints. Write
$D'=2^t D_0$ with $D_0$ odd. Combine local columns as in §3
with seed one, multiplying each by $D_0/p^{\nu_p(D_0)}$
and summing modulo $D_0$. Call the resulting integer vector
$v_0$. Use the same construction for twelve row candidates
with seeds $6,\ldots,17$, and include $D_0 e_i$ for
$i=0,\ldots,4$.

For a candidate $y$ use the five entries
$y^t O(2X-D'I_n)v_0$ for the four operators, followed by
$y^t v_0$. The first five candidates give a nonsingular
integer matrix of such rows, with determinant of absolute
value $d$. Successive Bézout steps on the five entries,
carrying along the coordinates of $y$, work modulo $d$.
The program checks the final discrepancy from a last-axis
target is divisible by $d$ and solves for an exact correction
on the first five candidates by Cramer's rule. This gives
one row $y$ with trace zero and $Q=y^t v_0>0$.

Finally the program checks the original equations **directly**
for the inputs
$$
       v=v_0/2^{t+\nu_2(Q)},\qquad u=2^t y,\qquad
       q=u^t v=Q/2^{\nu_2(Q)} .
$$
The products with $X$ on $v_0,Dv_0$ are checked modulo $D_0$
and those with $X^t$ on $u,Du$ modulo $D'$. It verifies the
four trace equations and the claimed odd dot product by
integer arithmetic. Thus the way candidates were chosen is
irrelevant to these certificates. [The outputs](single.txt)
include the dyadic power, maximum bit length of a row
coordinate, the attained odd $q$ and $\log q/n$ rounded
as in §3. No minimality is claimed. The examples check
normalization independently of the asymptotic argument of
[the single-pair theorem](single.md).
