# The two delayed prime factors

This proves parts 2 and 3 of [Theorem 1](proof.md). Throughout,
rational valuations use $\nu(p)=1$.

## 1. A local dilation

Put $z=e^{i\theta_0/2}$ in the notation of (3). Near $x=0$,
$$
 z^2=\sqrt{1-s^2}+is,\qquad z=1+2ix+O(x^2),\qquad
 W(z)=\frac{1+i}{2z}+\frac{1-i}{2}z=w .
$$
For each odd prime the series for $z-1$ in $x$ has integral local
coefficients and a unit linear term. Consider the rational function
$$
 C(z)= W^{24}\bigl(2/(1+W)\bigr)^8(2W^2-1)^{-5}.
$$
It takes the value one at $z=1$. At zero its leading term is
$-i z^{-6}$. All its nonzero finite zeros and poles have order as
roots of unity dividing $24$. Indeed $W=0$ gives $z^2=-i$,
$W=-1$ gives $-1,-i$, and $2W^2-1=1-i(z^2-z^{-2})$ has its zeros
at $z=e^{2\pi i j/24}$, $j=7,11,19,23$. Write
$$
 C(z)=c z^d\prod_\lambda(1-\lambda z)^{e_\lambda},\qquad
 c=-i,\quad d=-6,\quad e_\lambda\in\mathbb Z,\quad \lambda\ne1 .
$$
Here each $\lambda$ is the reciprocal of a zero or pole. Put
$$
 f(Z)=\int_1^{1+Z}\log C(z)\,\frac{dz}{z},\qquad
 A(x)=\frac{3}{2i}f(z(x)-1).
$$
Since $L(x)=76x^2+O(x^3)$, $A(x)=76x^3+O(x^4)$. In particular
$f$ starts at degree three, with initial coefficient a unit for
$p\ge5$ not dividing $76$.

Fix $p\ge5$ and work in the free finite $\mathbb Z_p$-algebra
$\mathcal O=\mathbb Z_p\otimes_{\mathbb Z}\mathbb Z[\zeta_{24}]$
for a primitive $24$th root. On its rationalization use $\nu$ for
the largest $j$ giving membership in $p^j\mathcal O$, and set
$\nu(0)=+\infty$. This agrees with rational valuations on scalars
by the power basis. We only use divisibility by $p^j$, multiplication
by units and comparison of terms of different orders. The automorphism
$\sigma$ sending each root to its $p$th power preserves this filtration
by the [cyclotomic Galois group](letters.md#orbits). Each
$1-\lambda^{p^h}$ is a unit since the product of $1-\xi$ over all
nonidentity $24$th roots is $24$.
With $\sigma$ acting
on coefficients write $\phi(Z)=(1+Z)^p-1$. We claim
$$
               f(Z)-p^{-2}(\sigma f)(\phi(Z))\quad
               \text{has integral coefficients}.                   \tag{6}
$$
The scalar $3/(2i)$ has deliberately been kept outside $f$.

### Proof of (6)

For $h\ge1$ put
$$
   V_h(X)=\frac{\sum_{1\le j\le p^h,\ p\nmid j} X^j/j^2}{1-X^{p^h}}.
$$
Modulo $p^h$ this is the series
$\sum_{j\ge1,\ p\nmid j}X^j/j^2$ at zero, by splitting into consecutive
periods. In particular $V_{h+1}-V_h$ is zero modulo $p^h$ after
multiplication by the two polynomial denominators. Thus these rational
functions also converge coefficientwise to an integral series $V(X)$
around $X=\lambda$.

In that expansion the logarithmic derivative operator gives
$$
 X\frac{dV}{dX}=-\frac1p\log\frac{(1-X)^p}{1-X^p}.
$$
To see this, the equality holds at zero by the formal log series.
The quotient on the right is $1+pR$ with $R$ a rational function
integral away from the denominator $1-X^p$. Hence the right hand side
modulo any $p^h$ is a finite rational expression, using
$\nu(p^{k-1}/k)\to+\infty$. The derivative of $V_h$ and this finite
expression agree modulo $p^h$ upon clearing their denominators by
the identity at zero. All the denominators are units at $\lambda$,
giving the claimed equality there.

Apply the result at $X=\lambda z$ and add with weights
$-e_\lambda$. Since $c^p=\sigma c$, the product in the logarithm
is $C(z)^p/(\sigma C)(z^p)$. Its two factors take the value one
at $z=1$, so the resulting derivative with respect to $\log z$ is
$\log C(z)-p^{-1}\log(\sigma C)(z^p)$. This is exactly the
derivative on the left of (6) with $Z=z-1$. Subtracting the constant
of the integral series gives (6).

## 2. Per-index costs

For $m\ge0$ let
$$
 d_p(m)=\sum_{h\ge1}\bigl({\bf1}_{m\ge 2p^h}+{\bf1}_{m\ge3p^h}\bigr).
$$
We show $\nu([Z^n]f)\ge-d_p(n)$ by induction. For $m\le n$ the
coefficient $[Z^n]\phi^m$ is divisible by
$p^{\max(0,\lceil(pm-n)/(p-1)\rceil)}$ since each factor contributing
a power other than $Z^p$ costs one $p$ and reduces the degree by at
most $p-1$. For terms $3\le m<n$ of the second summand of (6) use
the following alternatives.

* If $n\ge pm$, $d_p(n)\ge d_p(m)+2$.
* If $(m-1)p<n<mp$, the coefficient supplies at least one $p$.
  Also $d_p(n)\ge d_p(m)+1$. Indeed among the thresholds reached at
  $pm$ at most one can fall in $((m-1)p,pm]$, as all are distinct
  multiples of $p$.
* If $n\le(m-1)p$, the coefficient supplies at least two factors of
  $p$, and $d_p(n)\ge d_p(m)$.

For $m=n\ge3$ the unknown coefficient appears in (6) together with
$p^{n-2}$ times its conjugate. A valuation below $-d_p(n)$ could
not cancel in this difference. This proves the induction. In
particular the same bound holds after composition with $z(x)-1$ and
multiplication by $3/(2i)$.

At $n=2p$ the third alternative for $m\ge3$ gives integrality,
since all lower indices are integral. At $2p+1$ the term $m=3$
contributes $3p/p^2$ times the conjugate initial coefficient.
All $m\ge4$ contribute integrally. At $3p$ the same $m=3$ contributes
$p^{-2}$ times this unit, and all $m\ge4$ have valuation at least
$-1$. These conclusions include the diagonal term, whose coefficient
has the extra factor $p^{n-2}$. Thus the first costs are exact at
$2p+1$ and $3p$ if $p\nmid76$. Composition preserves the first
occurrence of each cost because the linear coefficient is a unit.

### Small primes and the companion

Write $h_j=j[x^j]L$. For $j\ge1$,
$$
       h_j=(24-5b_j)(-1)^{j+1}+6,\qquad
       b_j=(3+2\sqrt2)^j+(3-2\sqrt2)^j .
$$
The recurrence $b_{j+2}=6b_{j+1}-b_j$, $b_0=2,b_1=6$ shows
$b_j\equiv 2$ for even $j$ and $6$ for odd $j$ modulo $8$.
Thus $8\mid h_j$. In $[x^n]A$ the possible denominators come from
$3h_j/(jn)$ with $1\le j<n$, using integrality of $T/(1-x)$.
At two the loss in replacing $D(n)^2$ by $D(n/2)D(n/3)$ is
at most three factors, already supplied by $h_j$. At three take
$3^d\le n<3^{d+1}$ with $d\ge1$. If $n\ge2\cdot3^d$, the loss is
one. Otherwise $j,n$ cannot both be divisible by $3^d$ and the
loss of two is covered by this saving and the factor three.
The smaller indices are immediate.

The companion $B$ clears with $D(n/4)^2$ since $t$ is integral with
order one. This divides $D(n/2)D(n/3)$ and gives no pole at the two
specified indices. Multiplication by $T$ or $\sqrt Q$ and addition
of $XT$ preserve the bounds in their stated coefficient rings. For
$Y_0$ the two first occurrences are unchanged since $T(0)=1$.
This proves part 2.

## 3. Polynomial dependence

First assume integral data. For each term using at most $m$ factors
of $U$ with total index at most $N$, fix a prime power $p^h$. Count
one charge per factor reaching $2p^h$, then one more for reaching
$3p^h$. To pay $2j$ charges needs total index at least $3jp^h$, and
$2j-1$ charges need $(3j-1)p^h$. This follows by pairing two charges
in one factor wherever possible. Summing the resulting bound over $h$
proves the multiplier in Theorem 1. Clearing fixed rational data
only changes the constant.

For the reverse inequality put
$P_j(x,Z)=[w^j]P(x,Z+w)$ and $r_j=\operatorname{ord}_0 P_j(x,U)$
for $1\le j\le m$. Each order is finite by functional transcendence.
For all sufficiently large primes, through the range
$3mp+\max r_j+1<p^2$, write
$$
      U=U_0+p^{-1}U_1+p^{-2}U_2
$$
by splitting coefficients of valuations $\ge0,-1,-2$ respectively.
The three series are locally integral after the indicated factors
are taken out. The second and third start at $2p+1,3p$ with unit
coefficients. The initial terms of $P_j(x,U_0)$ agree with those
of $P_j(x,U)$ and are units for all sufficiently large primes.

In the expansion by these $P_j$, the first coefficient of valuation
$-(2j-1)$ is at $(3j-1)p+1+r_j$ and the first of valuation $-2j$
is at $3jp+r_j$. For the odd cost one must use one $U_1$ and $j-1$
copies of $U_2$ in the degree-$j$ term. Its multiplier $j$ is a unit.
For the even cost use $j$ copies of $U_2$. Smaller powers cannot
reach the required cost. Any term of higher power reaching at least
that cost starts later by order at least $p-O_P(1)$, since each
additional factor either splits a double charge into two singles
or adds more charges. This proves both first occurrences including
absence of any larger cost before them.

Each of the $2m$ thresholds supplies one more $\log p$ to the prefix
logarithm. Summing over primes and using
$\sum_{p\le u}\log p=u+o(u)$ gives (2), since the same prime number
theorem gives $\log D(u)=u+o(u)$ in the upper bound. The higher
prime powers contribute $O(\sqrt u\log u)$ there. This concludes
the proof.

## Sources and scope

The division by Frobenius in (6) is related to the
[2-functions of Schwarz, Vologodsky and Walcher, abstract](https://arxiv.org/abs/1702.07135).
Here the basepoint is $z=1$, so the substitution on $Z$ is
$(1+Z)^p-1$, and the proof includes the re-expansion needed at the
torsion arguments. The prefix argument in §3 uses the idea in
[trace-series, §6](https://github.com/alephnan/CatalanTranscendence/blob/77b17daef3df97bae7b5f4b42705fc0f2fde7b29/approaches/periods/work/PER-proposal-alephnan-20261211-trace-series/proof.md).
That unreviewed comparison has a single double pole at the first
threshold. The proof here treats a single charge and a double charge
at different indices. No repository theorem is assumed.

**Source statement checked.** The prime number theorem is used in the
form of [Selberg (1949), (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf).
The [DLMF Basel identity](https://dlmf.nist.gov/25.6.E1) is used in
(4)'s endpoint calculation. CDT's
[Theorem 2.8.4](https://arxiv.org/html/2408.15403v2) is a comparison
for its two-lcm condition. Its continuation and cut assumptions are
separate and have not been verified here.
