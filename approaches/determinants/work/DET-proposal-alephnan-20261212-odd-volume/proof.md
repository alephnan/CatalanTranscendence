# Exact odd costs on the nonnegative Catalan grid

## 1. Rate check

For $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$ with the
primitive character modulo four, use the signed determinant
construction with **no negative labels**. The two rate tests
here concern its rational matrices (1). Both use natural logs.

* **Minor volumes.** The proposed upper charge at odd primes
  on all maximal minors of $R$ is $(8/3+\log2)n^2+o(n^2)$.
  A better lattice budget would require a strictly smaller
  leading constant after common content. In graph coordinates
  the corresponding threshold for $S$ is $8/3$. Both are sharp.
* **Pairing.** The two graphs used in (4) admit a universal
  odd divisor of their input pairing. For a cap
  $|q|\le\exp((c+o(1))n)$ on **integer** pairings, divisibility
  alone forces $q=0$ if the divisor's log rate exceeds $c$.
  The exact rate with the separate linear restrictions in
  Theorem 2 is $10/3$. Thus, for instance, a cap with $c=3.63$
  leaves room in this comparison. This does not produce
  an admissible small nonzero pairing.

The [finite checks](controls.md) use the exact odd denominators
of all minors jointly, after any common cancellation. Entries
below are $\log D_{k}(A)/n^2$ for $k=n/2,n$ and
$\log g_n/n$ for unrestricted rational input spaces, with
the integrality requirements in (4) retained.

| $n$ | $R$ half | $R$ full | $S$ half | $S$ full | pairing |
|---:|---:|---:|---:|---:|---:|
| 16 | 1.739068 | 2.443972 | 1.265513 | 1.970417 | 1.965128 |
| 32 | 1.962642 | 2.836552 | 1.430475 | 2.275163 | 2.455647 |
| 64 | 2.122018 | 3.078071 | 1.516331 | 2.461729 | 3.016292 |

## 2. Objects and results

Take $T_0=0$, $T'_0=4X$ and iterate the recurrence
$$
 T(z+1)=\frac{2z+2}{2z+1}\left(T(z)+\frac1{2z+1}\right)
$$
and its formal derivative at the nonnegative integers.
Write $c_i=\binom{2i}i/4^i$. For $0\le i,j<n$, set
$$
\begin{aligned}
 H(X)_{ij}&=
  \begin{cases}
   (T_i-T_j)/(i-j),&i\ne j,\\
   T'_i,&i=j,
  \end{cases}
 & H(X)&=H_0+X H_1,\qquad H_1=4\operatorname{diag}(1/c_i),\\
 R&=[H_0\ \ H_1], & S&=[M\ \ I_n],\quad M=-H_1^{-1}H_0 .
\end{aligned}                                                        \tag{1}
$$
The formula for $H_1$ follows by iterating the homogeneous part.
This is the nonnegative specialization of the construction
in [#166, §2](https://github.com/alephnan/CatalanTranscendence/blob/2a9f043f533d9b3adff410f3d555b2a67b6ea258/approaches/determinants/work/DET-proposal-alephnan-20261212-dyadic-slopes/proof.md),
an unreviewed comparison. We use no theorem about the period
evaluations.

For $A=R,S$ and $0\le k\le n$ let $D_k(A)$ be the odd part of
the least common denominator of all $k$-rowed square minors
of $A$, with $D_0=1$. Each matrix contains a diagonal block
whose entries have nonpositive valuation at every odd prime,
so the exponent of $p$ in $D_k$ is exactly the maximum pole
order $-\nu_p$ over those minors. Normalize $\nu_p(p)=1$.

**Theorem 1 (proved here, rung none).** For every sequence
$k/n\to\theta\in[0,1]$,
$$
 \begin{aligned}
  \lim\frac{\log D_k(S)}{n^2}
     &=J(\theta)=4\theta-\tfrac32\theta^2+
                              \tfrac23(\theta-1/2)_+^2,\\
  \lim\frac{\log D_k(R)}{n^2}
     &=J(\theta)+\int_0^2\min(\theta,h(x))\,dx,                       \tag{2}\\
 h(x)&=
 \begin{cases}
  1/2-(x/2)\operatorname{dist}(1/x,\mathbb Z),&0<x\le 2/3,\\
  x/2,&2/3<x<1,\\
  1-x/2,&1\le x\le2 .
 \end{cases}
 \end{aligned}
$$
At $x=0$ take the continuous extension. At $\theta=1$ the limits
are $8/3$ and $8/3+\log2$ respectively.

We give the [local reduction](local.md) and
[Smith calculation](smith.md) separately. Here is the integration.
At an odd prime let the pole orders of the Smith pivots be
in descending order, so $D_k$ uses the sum of the first $k$.
For every fixed $\epsilon>0$, uniformly on
$\epsilon\le x=p/n\le2$ and all sufficiently large $n$, the
counts below are correct up to $O_\epsilon(1)$. Put $e=0$ for
$R$ and $e=1$ for $S$. Count $nh(x)$ pivots of order $3-e$
and then use these further counts divided by $n$,
$$
 \begin{array}{c|ccc}
             &2&1&0\\ \hline
 0<x\le 2/3 &1-h(x)&0&0\\
 2/3<x<1    &2(1-x)&3x/2-1&0\\
 1\le x\le 2&0&h(x)&1-2h(x).
 \end{array}                                                        \tag{3}
$$
If two costs agree combine their counts. Thus at fixed
$\theta$ the extra charge for $R$ is $\min(\theta,h(x))$
per $n$. Replacing $k/n$ by $\theta$ incurs a uniform $o(1)$
in the normalized local charge. Primes above $2n$ cost zero.
The part below $\epsilon n$ costs
$O(\epsilon n^2)+o(n^2)$ by [the entry bounds](local.md).

The [prime number theorem, DLMF §25.16(i), (1), (3)](https://dlmf.nist.gov/25.16)
gives $\sum_{p\le y}\log p=y+o(y)$ after discarding higher
powers of total weight at most $\sqrt y\log y$.
The source statement was checked. Apply step approximation
on $[\epsilon,2]$ and let $\epsilon$ decrease to zero.
For $S$ the three integrals are
$$
 \frac43\theta,\qquad
 \int_{2/3}^1\left(\theta+\min(\theta,2-3x/2)\right)\,dx,\qquad
 \int_0^1\left(\min(\theta,y)+\min(\theta,y/2)\right)\,dy.
$$
Their sum gives $J$. For full minors, the exact difference
of the log charges also follows by multiplying every full minor
by $\det H_1$ up to sign. The added odd cost is
$\sum_{i<n}\log(\binom{2i}i/2^{s_2(i)})$ with $s_2$ the binary
digit sum. Indeed the factorial formula gives this power of
two, and $4^i/(2i+1)\le\binom{2i}i\le4^i$. Thus the extra
rate is $\log2$. This proves Theorem 1.

**Theorem 2 (proved here, rung none).** Let $V_n,W_n$
be any two rational subspaces of $\mathbb Q^n$, each of
codimension $o(n)$, with no coefficient-height bound.
Put $D=\operatorname{diag}(0,\ldots,n-1)$. Use all pairs
of inputs chosen independently by
$$
 \begin{array}{lll}
 v\in V_n\cap\mathbb Z^n,& Mv\in\mathbb Z^n,& MDv\in\mathbb Z^n,\\
 u\in W_n\cap\mathbb Z^n,& M^t u\in\mathbb Z^n,& M^t Du\in\mathbb Z^n .
 \end{array}                                                        \tag{4}
$$
Let $g_n$ be the odd part of the positive gcd of all $u^t v$.
It exists for all sufficiently large $n$, and
$$
                        \lim\frac{\log g_n}{n}=\frac{10}{3}.          \tag{5}
$$
The [pairing proof](pairing.md) also gives the exact same
odd divisibility on allowing powers of two in denominators,
and a universal divisor of log rate $5/3$ on each input.
Subspaces can include any additional homogeneous linear
identities imposed separately at the stated codimensions.
Equation (5) does not apply to extra conditions coupling the
inputs, or to a selection by archimedean size or dyadic error.
Neither theorem excludes an algebraic degree of $G$.
