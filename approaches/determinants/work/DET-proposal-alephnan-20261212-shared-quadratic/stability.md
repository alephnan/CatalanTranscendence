# Stability under exponentially small perturbations

We use the notation in the [main note](proof.md). The estimates
here are needed for [simultaneous separation](separation.md).
For the fixed common quadratic one may omit them.

**Claims (proved here).** With $n=4a$ and fixed $c>11\log2$,
$$
\begin{array}{ll}
 \log|\Delta_n(\alpha)|\le(-D+o(1))n^2
          & (|\alpha-G|\le e^{-15n/2},\ \alpha\in\mathbb C),\\
 |\Delta_n(\beta)|_2=|\Delta_n(\eta)|_2>0
          & (|\beta-\eta|_2\le e^{-cn},\
                           \beta\in\overline{\mathbb Q}_2).
\end{array}                                                          \tag{16}
$$
Both hold uniformly for all sufficiently large $n$.
Use the extension of the normalized dyadic absolute value.
In either field expand the determinant of $H$ after adding a
scalar times $L=[X]H$. The terms of order $k$ are products of a
$k$-row minor of $L$, a complementary minor of $H$ at the target
and the $k$th power of the perturbation, up to signs.

## 1. Two

Delete $k$ rows and $k$ columns in [formula (6)](dyadic.md).
The loss of valuation is at most
$$
                         10kn+O(k\log(n+2)).
$$
Indeed the initial term drops by $k$, the binary sum by at most
$2kn$, the quadratic term by at most $4kn$ and $2\nu V_n$ by at
most $2kn$. In each of the two node lists, deleting a single
label $i$ loses at most $n+O(\log(n+2))$. Count the other
original labels congruent to $i$ modulo $2^\ell$, at most
$n/2^\ell+O(1)$ up to the diameter. This works through all
successive deletions.

Every entry of $L$ has valuation at least $-n-O(\log(n+2))$.
For off-diagonal entries take the minimum of the valuations
of the two coefficients in the numerator, using
$[X]T_{-j}=-4j c_j$ with $j\le n/2$. Thus the terms of
order $k\ge1$ in the expansion at $\eta$ exceed the full
valuation by at least
$$
           kn(c/\log2-11)-O(k\log(n+2))>0 .
$$
The constant term alone realizes the minimum, proving the
second assertion.

## 2. The real place

For $k$ arbitrary deletions from either list, the remaining
minor of order $n-k$ at $G$ has log absolute value at most
$$
                    -D n^2+\frac{36}5 kn+o(n^2)                     \tag{17}
$$
uniformly. Use [the proof of (R6)](analytic.md) with $n-k$
particles, still scaling every coordinate and empirical measure
by $1/n$. Take a subsequence with $k/n\to\lambda$ and with
the two deleted node measures converging weakly to $s,s'$.
They have mass $\lambda$ and are dominated by $\mu,\mu'$
respectively. The chordal formula has the same weight
exponents, the prefactor is $n^{-2(n-k)}/(n-k)!$ and the
same counts control all near collisions. The retained node
and particle measures have mass $1-\lambda$. This includes
the case of mass zero. The bound (R6) on the normalized
limsup now reads
$$
 \frac14 E(\mu-\mu'-s+s')+
             E\left(\rho-\nu+\frac{s+s'}2\right)
$$
with $\rho$ still of density at most one on the nonnegative
axis. We may again assume finite self-energy.

For the first term use $E(s-s')\le0$. The ordinary logarithmic
potential of $\mu-\mu'$ on the node set has magnitude at most
$(1+\log8+\log(5/4))/4$. Indeed it is the difference of
integrals over two intervals of length $1/4$. Each is at least
$-(1+\log8)/4$, its value at the midpoint, and at most
$\log(5/4)/4$ by the diameter. The additive chordal constant
cancels against $s-s'$. The first term therefore exceeds
$-F$ by at most $\lambda(1+\log8+\log(5/4))/4$.

For the second term use $\xi,\mathcal U$ from (R7) for (R2).
The signed measure
$\rho-\nu+(s+s')/2-\xi$ has mass zero and on $(-\infty,b)$
equals $\rho-1_{[0,b]}dx+(s+s')/2$. Since $\mathcal U$ is
nonnegative on $[0,b]$ and zero for $x\ge b$, exactly the
same energy comparison bounds this term by
$$
                     E(\xi)+2\lambda\sup_{x<b}\mathcal U(x).
$$
By the displayed weights after (R8), $\mathcal U(x)$ is at
most $J(b-x,121/96)$, as all the subtracted terms are
nonnegative. We have $J(t,y)\le(5/2)y$ for all $t,y>0$.
Indeed for $z=\sqrt{t/y}>1$ its ratio to $y$ is
$2z-2(z^2-1)\operatorname{atanh}(1/z)\le2/z$.
For $0<z<1$ the ratio is $2z+2(1-z^2)\operatorname{atanh}z$.
Its maximum is $2/z_0$ at the unique solution
$z_0\operatorname{atanh}z_0=1$, with $z_0>4/5$ since
$(4/5)\log3<1$. At one the ratio is two by continuity.

The total increase per $\lambda$ is bounded above by
$$
       \frac{1+\log8+\log(5/4)}4+5\cdot\frac{121}{96}<\frac{36}5.
$$
Using $-F+E(\xi)=-D$ proves (17). The error is uniform, since
any violating sequence has a subsequence as just considered.

The entries of $L$ have at most polynomial growth by their
explicit formulas in the dyadic note. All minors of $L$ and
the number of expansion terms are thus at most $\exp(o(n^2))$
by the permutation bound and binomial counts. Combining
(17) with the factor $|\alpha-G|^k\le \exp(-15kn/2)$ gives
the first line of (16).
