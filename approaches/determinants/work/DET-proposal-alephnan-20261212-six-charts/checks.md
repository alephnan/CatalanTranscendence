# Replay and author checks

From this directory run the following with Python 3.10 or later
and the standard library. The development run used Python 3.14.7.

```sh
python -B replay.py | diff -u output.txt -
```

The finite partition and logarithmic bounds in
[charts.py](charts.py) are part of the proof. They use exact
integer or rational arithmetic and verify the strict inequalities
in [the rate check](proof.md). The five coefficient pairs in
[certificates.json](certificates.json) are **finite certificates**
for the controls alone. The rounded logarithms printed for these
pairs are for comparison. [The replay](replay.py) uses no rounded
values in its assertions.

## Primitive pairs

At $r=2,3,4,8,16$ the replay computes the six rational pairs in
(10) and compares both coefficients after every change of parameters.
It checks the simple residues sum to zero. The numerator and positive
denominator of $y/x$ give $Y_r,X_r$ in primitive normalization.
The records give the coefficients of $X_r Z-Y_r$ in ascending order,
the degree, maximum absolute coefficient, sum of absolute coefficients,
an outward rational interval at $G$ and the valuation at $\eta$.
All intervals exclude zero.

For the real intervals use
$$
 G=\int_0^1\frac{-\log u}{1+u^2}\,du
   =\sum_{j<N}2^{-j-1}
      \int_0^1(1-u^2)^j(-\log u)\,du+R_N,\qquad 0<R_N<2^{-N}.
$$
This follows by geometric expansion in $(1-u^2)/2$ and integration
of the positive remainder. For $s>0$, successive integrations by
parts give
$$
 \int_0^1 u^{s-1}(1-u^2)^j\,du
      =\frac{2^j j!}{s(s+2)\cdots(s+2j)}.
$$
The negative derivative at $s=1$ yields the summand integral as
$\sum_{i=0}^j(2i+1)^{-1}/((2j+1)c_j)$. The replay takes
$N=112r+40$, converts the rational enclosure to the linear form
and rounds outward to integer multiples of a power of ten.

For the dyadic check let $k$ be the predicted primitive valuation
from (4), increased by one for $\nu(X_r)=1$. Compute $2\eta$
modulo $2^{k+1}$ by the recurrence
$$
 S_j=(2j+1)^{-2}+\frac{2(j+1)}{2j+1}S_{j+1},\qquad S_{k+1}=0.
$$
Here $S_0$ sums the first $k+1$ terms, using
$c_j/c_{j+1}=2(j+1)/(2j+1)$. The omitted terms vanish modulo
$2^{k+1}$ since $\nu(1/c_j)\ge j$. The replay checks
$(X_r/2) S_0-Y_r\equiv2^k\bmod 2^{k+1}$.

## Arithmetic challenge

For every prime above $\max(78,\sqrt{78r})$ through $78r$
with $p\nmid r$, the replay also compares the valuations of
the exact rational pair against $P(r/p),X(r/p)$ in (18)
and checks the forced leading divisor. At $r=16$ the predicted
joint costs are exact on all 182 such primes and improve the
base-representation bounds on 17 of them. At $r=8$ the costs
are exact on 92 of 93 primes. This is a check on a sufficient
bound. It gives no asymptotic assertion of equality after full
content removal. The independent normalization in Theorem 2
uses the integral pairs (5) and keeps that divisor.
