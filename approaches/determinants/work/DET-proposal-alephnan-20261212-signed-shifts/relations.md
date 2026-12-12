# Nonvanishing tests with linear combinations

Use [the main proof](proof.md) and its notation. The tests
below separate the arithmetic of small linear combinations
from the missing nonzero pairing.

## 1. A quotient controlled by the trace

Take the parameters of (1), also fixed real $a,b$ as in
the volume argument. We require $A>a$, $B>b$, $a+b>0$,
and use $\rho\le\rho'$. For this section a column pair
$(v,u)\in\mathcal K$ over $\mathbb Z[1/2]$ and an integral
row pair $(a',b')\in\mathcal L$ have bounds
$$
 \begin{aligned}
 \|v\|&\le e^{(\rho-a)n},& \|u-Gv\|&\le e^{-an},&
 \nu(v)&\ge k-\lfloor l n\rfloor,& \nu(u-\eta v)&\ge k,\\
 \|b'\|&\le e^{(\rho'-b)n},& \|a'+G b'\|&\le e^{-bn},&
 &&\nu(a'+\eta b')&\ge k'.
 \end{aligned}                                                     \tag{T1}
$$
Here $k=\lceil\sqrt n\rceil$, $k'=\lceil\kappa n\rceil$.
The strict volume inequalities supply exponentially many such
pairs separately, in the sense of log count $\gg n^2$.
Indeed use the proof of §4 of the main argument with slightly
stronger decay parameters, before imposing any trace conditions.
This count allows the same boundary equations for degrees
$O(\sqrt n)$.

At each $n$ concatenate **any finite list** of evaluations.
For each evaluation choose a pair of each type in (T1) and
an integral matrix $O$ with operator norm $\exp(o(n))$
uniformly in the list, such that $(Ov,Ou)\in\mathcal K$.
Take the three arrays
$$
 S_i=2b'^t Ou-r b'^t Ov,\qquad Q_i=b'^t Ov,\qquad P_i=a'^t Ou.
$$
The index $i$ now identifies one evaluation. We impose **no**
individual equation $S_i=0$.

Allow a common positive odd divisor $D_n$ of all the
coordinates of $v,b'$, meaning divisibility in
$\mathbb Z[1/2]$, with $\log D_n\ge(g-o(1))n$.
One can always take $D_n=1$ and $g=0$.
Put
$$
             H=\rho+\rho'+l\log2-a-b-g .
$$
Take any fixed $\beta>0$ satisfying
$$
        \beta<a+b,\qquad
        \rho-a-b+\beta<2g+\kappa\log 2.                            \tag{T2}
$$
Form the rational span
$$
 W=\operatorname{span}_{\mathbb Q}
   \{x\in\mathbb Z^{\dim S}: x^t S=0,\ |x|_1\le e^{\beta n}\},
$$
where $\dim S$ here denotes the length of the list and $|x|_1$
is the sum of absolute values.

**Conditional conclusion.** If $F(X)=X^2-rX+\sigma$ is the
minimal polynomial of $G$ and $F(\eta)\ne0$, then for all
large $n$,
$$
              S,Q,P\in W^\perp,\qquad
              \dim W^\perp\le 1+\lfloor H/\beta\rfloor             \tag{T3}
$$
for the parameters below. The dimension estimate holds whenever
$H\ge0$, independently of the two hypotheses on $F$.

Indeed take any of the generating $x$. Write
$q=x^t Q,p=x^t P$. By expanding the same products as in (8)
and summing, the trace condition cancels the middle terms.
The identities with $X=\eta$ and $X=G$ hold with the left
sides summed using $x_i$. Hence $p,q$ are integers as before,
$q$ is divisible by $D_n^2$, and
$$
 |p-\theta q|\le e^{(\beta-a-b+o(1))n},\qquad
 |q|\le e^{(\rho-a-b+\beta+o(1))n},\qquad
 \nu(p-\theta_2 q)\ge k+k'.
$$
The size bound uses $2G\ne r$, which follows for an irreducible
quadratic. The first inequality in (T2) gives $p=-\sigma q$.
The dyadic inequality now gives (6), so nonzero $q$ would have
size at least $D_n^2 2^{k+k'-\nu(F(\eta))}$. The second strict
inequality in (T2) excludes this, proving $p=q=0$.

For the dimension, multiply $S$ by
$\operatorname{den}(r)\,2^{\lfloor l n\rfloor+1}/D_n$.
This gives an integer array by (T1), of height at most
$e^{(H+o(1))n}$. On any fixed $s$ coordinate axes independent
modulo $W$, the integer box with entries from zero to
$\lfloor e^{\beta n}/s\rfloor$ maps injectively under this
integer linear form. A collision would give a forbidden
dependence. The box has $e^{(s\beta+o(1))n}$ entries and
the integer values have size at most $e^{(H+\beta+o(1))n}$.
This proves (T3).

## 2. Sizes and a falsifiable consequence

Here are choices satisfying the strict inequalities. The second
line is **conditional on the stated odd divisibility** in
addition to the hypotheses in (T3). We make no use of such a
divisibility in the main theorem.

| $g$ | $\rho$ | $\rho'$ | $l$ | $\kappa$ | $a$ | $b$ | $\beta$ | Dimension bound |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2.287 | 5.17 | 9.7 | 3.3 | 1.59694 | −1.28153 | .31532 | 44 |
| $5/3$ | 4.58 | 4.67 | 8.1 | 1.8 | 2.15 | −.92 | 1.22 | 10 |

The [rational rate check](checks.md) verifies $A>a,\ B>b$
and (T2) in both cases. In the first line a stronger independent
odd divisibility, if available, can itself force $Q$ to vanish
on these relations from the real size estimate alone.
The second line allows a magnitude of $q$ up to
$\exp((4.57+o(1))n)$ before using the dyadic mismatch,
above the input odd rate $10/3$.

More explicitly, choose coordinate axes maximal with the
property that no nonzero integral relation **supported on them**
annihilates $S$ with length at most $e^{\beta n}$. The same
box proof bounds their number by the indicated dimension.
For any omitted position $i$, adjoining it gives such a relation
with a nonzero coefficient of that position. Thus (T3) forces
each triple $(S_i,Q_i,P_i)$ to be a linear combination of the
chosen triples with a common integer denominator and numerators
of absolute values at most $e^{\beta n}$, by using **the same**
relation on all three arrays. A failure of this bounded
representation at unbounded indices suffices to exclude the
unmatched quadratic. Alternatively it suffices to exhibit one
short trace relation failing on $Q$ or $P$.

The dimension here concerns the annihilator of scalar relations
on concatenated outputs. It does not bound the dimension of a
space of input pairs. The present volume bounds cannot force a
one-dimensional quotient by this counting estimate for
$0\le g\le5/3$. Indeed $D(x)\le x$ on $[0,C]$ and
$5-(10-l)^2/24\le5/6+l$, so
$$
 H\ge2\Lambda-(5/3)\log2-g>3.89 .
$$
But $\beta<A+B\le 2D-2\Lambda+(35/6)\log2<1.72$.

## 3. A nonzero test at a relaxed row size

**Proved here.** For any fixed selected $w$ of design II, one
can achieve the graph equations, the entire list of trace
equations (4), the same dyadic row accuracy and a nonzero
$q$ in (5) with one integral $z$ if the two real row bounds
are replaced by $e^{17.7n}$. In fact the two vectors of $p$
and $q$ over $O\in\mathcal B_{2d}$ can be made independent.
This supplies a nonzero test with controlled exponential
growth, well outside the required real budget.

Let $D_n$ here be
$2^{2n+k'}\operatorname{lcm}(1,\ldots,2n)^2$ and take
$b'=D_n t$, $a'=-M^t b'$ with any integer column $t$.
This gives an integral row, with both terms of $a'+\eta b'$
having valuation at least $k'$. Indeed by (L1)–(L2) the entries
of $H_0$ are dyadically integral, so $\nu(M_{ij})\ge-2-w_i\ge-2n$.
At an odd prime $p$ put $e=\lfloor\log_p(2n)\rfloor$.
The diagonal entries involve $c_i T'_i$ at $X=0$ and cost
at most $2e$ by [the entry formulas](local.md#2-odd-primes).
For $i\ne j$ write $h=\nu_p(i-j)$. The factorial counts
for $\nu_p(c_i)$ and $\nu_p(c_j)$ agree through the first
$h$ summands, since each summand at power $p^s$ depends only
on the residue there and belongs to $\{0,1\}$. It follows
that $\nu_p(c_i/c_j)\ge h-e$. Since $c_i T_i$ and $c_j T_j$
cost at most $e$, the off-diagonal entries of
$M_{ij}=-c_i(T_j-T_i)/(4(j-i))$ cost at most $2e$ also.
Finally the same prime number theorem gives
$$
                \log D_n=(4+(2+\kappa)\log2+o(1))n .
$$

Take integer points $t$ in $[0,e^{hn}]^n$ with $h=8.6$.
We require the row boundary equations and (4).
The former can be evaluated on $t$ with integral coefficients
of height $\exp(O(n))$ by [the commutator calculation](boundary.md).
They cost $o(n^2)$ in the log count. For (4) divide out
$D_n$ before counting. Each remaining value has denominator
dividing $\operatorname{den}(r)2^{10n+1}$ and magnitude at
most $\exp((h+\rho-a+.005+o(1))n)$ by the main column bounds.
Put $j=(2d+1)^2=n/1000+o(n)$. Taking differences in a
largest common fiber gives a set of log cardinality at least
$$
            hn^2-jn(h+\rho-a+.005+10\log2)-o(n^2).
$$
The span of the differences has dimension greater than
$n-2j$ by packing, since $h>\rho-a+.005+10\log2$.
The resulting row pairs have norm at most
$\exp((h+4+(2+\kappa)\log2+o(1))n)$ by the polynomial bound
on $M$. The exponent is strictly below $17.7$. Every pair
is in the trace kernel, and (8) still gives integrality
and the dyadic estimate for all products in (5).
The map to the $j$ by two array of $p,q$ on
this kernel has kernel of dimension $n-3j$ by (3).
Hence the span of its images has dimension greater than $j$.

For $j\ge2$ a space of $j$ by two matrices all of rank at
most one has dimension at most $j$. Indeed fix a nonzero
rank-one matrix. Every other rank-one matrix in the space
must share its row line or its column line, since otherwise
the sum has rank two. The space lies in the union of two
subspaces and thus in one of them, with dimension at most
$\max(j,2)$. Consequently some minor of size two is a
nonzero polynomial on the selected span. Interpolation on
coefficients $0,1,2$ in a basis from the finite set realizes
it. The resulting factor of at most $2n$ in the norm fits
the stated allowance. Smallness of the real error in (5)
is lost, which is exactly why this argument does not exclude
degree two.
