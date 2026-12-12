# Simultaneous rational approximation inside the kernel

## 1. Rate before extraction

Write $M=B+GA$ in the split basis of [the main proof](proof.md),
$\mathcal K=\ker_{\mathbb Z}[B\ A]$ and $n=58N$. In this note $R=295.062$,
$\eta=32.627$, $\varepsilon=e^{-RN}$ and
$$
       T(u,v)=(\varepsilon u,v-Gu),\qquad V=\operatorname{covol}(T\mathcal K).
$$
Use Euclidean volume in the span. The rate test for vectors of length
$\le e^{-\delta N}$ is $-\log V>58\delta N^2$ with a fixed positive
margin per $N^2$. A further congruence condition costs the log of its
index. We will use the following budget per $N^2$.

| Source | Contribution to $-\log V$ |
|---|---:|
| Prescribed-column estimate in Litsey's basis | $\ge6447.4755+o(1)$ |
| Change to the split basis | $1417\log 2+o(1)$ |
| Joint rational gcd in this basis | $\ge -24733/4-(14009/8)\log 2+o(1)$ |
| Net lower bound | $>32.627$ eventually |

Here are **finite certificates** of the actual rate $-(\log V)/n^2$
for the indicated dimensions. The first three use rounded shapes.
For all four we use $\varepsilon=2^{-w}$, $w=\lceil7.34n\rceil$.

| $(n,b,q,g,h)$ | $w$ | Open interval for the rate |
|---|---:|---:|
| $(8,1,0,1,0)$ | 59 | $(.251438,.251439)$ |
| $(12,2,1,1,1)$ | 89 | $(.325278,.325279)$ |
| $(16,2,1,1,1)$ | 118 | $(.249405,.249406)$ |
| $(58,9,3,5,3)$ | 426 | $(.105365,.105366)$ |

**Theorem C (conditional on the analytic estimate below).**
For each fixed $0<\delta<\eta/58$, there are at least
$$
   \left(\frac{\eta-58\delta}{R-\delta}-o(1)\right)N
   \tag{C1}
$$
linearly independent $(u,v)\in\mathcal K$ with
$\|u\|_2\le e^{(R-\delta)N}$ and $\|v-Gu\|_2\le e^{-\delta N}$.
In particular $u\ne0$ for each such pair.

Suppose in addition that $G$ has degree two, with
$G^2-rG+s=0$ for fixed $r,s\in\mathbb Q$. Take $\delta=1/16$.
For all sufficiently large $N$ there are at least $N/10$ independent
pairs satisfying these bounds and
$$
                B_Pv+A_P(rv-su)=0
                \tag{C2}
$$
on every one of the $I=\lfloor N/16\rfloor$ rows
$$
 P=t^i(1-t)^h(1+t)^{5N-I},\quad D=0,\qquad L\le i<L+I,\quad L=70N.
$$
Here $(B_P,A_P)$ means the same row combination of the two matrices.
These are admissible rows since $i\ge L$ and $i+5N-I<75N$.
For all sufficiently large prime indices $N$, the [prime theorem](prime.md)
proves that these $I$ conditions are independent on the rational kernel.

## 2. The real estimate with two different sets of column indices

**Analytic input (source statement checked, used as a hypothesis).**
Use the pointwise bounds in [Sean Litsey, v7, §§5–6][lit],
in particular Lemmas 5.2–5.6, the weight estimate of §5 and the
prescribed-column inequality in the [proof of Theorem 5.1][prescribed],
including the signed estimate there. The parameters are exactly
$(n,b,q,g,h)/N=(58,9,3,5,3)$. The estimates must hold uniformly
in the number, indices and nodes of prescribed columns, as used in
that proof. We have not repeated the energy proof or its formal checks.
The scalar estimate in the statement of Theorem 5.1 alone would
be insufficient.

In the source notation $\mathcal A_N$ is the physical matrix and
$\mathcal L_N$ the slope matrix, both before the row basis change.
Delete the physical columns indexed by $K\subset\{0,\ldots,n-1\}$
and insert the slope columns indexed by $J$ in any order, where
$|J|=|K|=a$. The sets may overlap. Put $\ell=\log(4/3)$ and
$\rho=278.376313578$. We claim the resulting determinant has modulus at most
$$
 \exp\left(-6447.4755N^2+\rho Na+
                \ell\left(\sum_{j\in J}j-\sum_{k\in K}k\right)
                +o(N^2)\right).
 \tag{C3}
$$

Here are the details of the change of indices. Expand each slope
column by the $53N$ quadrature nodes of §5.2. A summand places a
prescribed column at the missing index $k$ and multiplies it by
the quadrature weight with label $j$. For a node $t_a$ the
column factor $t_a^{22N}(1-t_a)^h$ is independent of both labels.
As in §5, pair the weight after removal of this common row factor
with the evaluations of $P_i(t_a)/(t_a^{22N}(1-t_a)^h)$.
The product is unchanged if the factor is returned to the evaluation
and divided out of the weight.

For clarity, these are the two parts of the bound in the proof of
Theorem 5.1, with that normalization. For the weight use the
contour and chord bounds of §5, with $y=j/n$ and node $t$.
The contribution to its log is at most
$$
      (j-10N)\ell + (3.2506+33.052+\widehat\delta(t))N+o(N).
$$
The determinant with prescribed values has log bounded by
$$
 -6447.4755N^2+58(3.935603)Na
  -N\sum_{\rm nodes}\widehat\delta(t)
  +\sum_{k\in K}\log\mathcal B_{3/4}(k)+o(N^2).
$$
Indeed the decay in that proof is
$58^2(2.255858836-\tfrac12\log 2)+24.64>6447.4755$.
The constant to the power $a$ is absorbed in the remainder.
The generalized Vandermonde sees exactly the retained physical
exponents, hence the missing label in $\mathcal B$ is $k$ even
when $j\ne k$. By Lemma 5.6,
$\mathcal B_{3/4}(k)\le4\exp((n-1-k)\ell)$.
Thus the node terms cancel and the sum of the two label-dependent
charges differs from the matched bound by $(j-k)\ell$.
Use
$$
  3.2506+33.052+48\ell<50.111339578,\qquad
  58(3.935603)+50.111339578=\rho.
$$
There are at most $(53N)^a$ summands. This proves (C3).

It follows that every maximal minor of $[M\ \varepsilon A]$
has modulus at most
$$
 \exp\left(-(6447.4755+1417\log2)N^2+o(N^2)\right).
 \tag{C4}
$$
In fact $\sum J-\sum K\le a(n-a)$ in sum notation, and
$R>\rho+58\ell$. The basis change from [the main proof](proof.md)
multiplies each minor in absolute value by
$2^{-(m-1)(m-2)/2-g(g+1)/2}$, where $m=n-g=53N$.
This is a single left multiplication common to both matrices.

[lit]: https://hexagonmath.org/pdf/2610.00187v7#page=28
[prescribed]: https://hexagonmath.org/pdf/2610.00187v7#page=36

## 3. Weighted volume and independent short pairs

Let $d_N>0$ generate the rational ideal of maximal minors of
$[B\ A]$ as a $\mathbb Z$-module. Full row rank gives
$$
 V=\frac{\sqrt{\det(MM^{\mathsf T}+\varepsilon^2AA^{\mathsf T})}}{d_N}.
 \tag{C5}
$$
To see this, complete an integral basis of $\mathcal K$ to a
unimodular basis of $\mathbb Z^{2n}$, possible because the quotient
is the free abelian image. The images of the complementary vectors
under $[B\ A]$ have determinant $\pm d_N$, by invariance of the
ideal under unimodular column operations and vanishing of all
other minors. Apply $T$ to the basis. Its volume is $\varepsilon^n$.
Project the transformed complementary vectors perpendicular to
$T\mathcal K$. Their projected volume is $\varepsilon^n/V$ by
orthogonal decomposition. On this complement the map
$[B\ A]T^{-1}=[\varepsilon^{-1} M\ A]$ multiplies volume by
$\varepsilon^{-n}$ times the numerator of (C5), and gives the
same images as before. This proves the formula.

Cauchy–Binet writes the radicand as the sum of squares of at most
$4^n$ minors. By (C4) and [the joint estimate (A1)](arithmetic.md)
we have $V\le e^{-\eta N^2}$ eventually.

More generally, suppose we work in a sublattice with log index
$\le(\xi+o(1))N^2$. In its $n$-dimensional span take the ball
of radius $e^{-\delta N}/2$. Its log volume is
$-58\delta N^2+o(N^2)$ by inscribed and circumscribed cubes.
Averaging the point count over translates by a fundamental domain
gives the ratio of ball volume to covolume, by tiling. Some
translate attains at least this average. Subtract one point from
all the others, including itself. We obtain at least
$$
             \exp((\eta-58\delta-\xi+o(1))N^2)
             \tag{C6}
$$
distinct lattice points of length $\le e^{-\delta N}$ if the
exponent has positive leading term. If their span has dimension
$d$ and the minimum distance is at least $m_0$, disjoint open
balls in that span of radius $m_0/2$ show that their count
is at most $(1+2e^{-\delta N}/m_0)^d$.
Taking $\xi=0$, $m_0=\varepsilon$ by integrality, proves (C1).
A nonzero pair at this scale cannot have $u=0$.

## 4. Propagating the relation to selected rows

Under the quadratic assumption put $G'=r-G$. For every
$(u,v)\in\mathcal K$,
$$
              Bv+A(rv-su)=(B+G'A)(v-Gu).
              \tag{C7}
$$
Indeed use $Bu=-Av$ and $GG'=s$. The left side is rational.
We will impose integrality on just the specified $I$ rows.

For each such row a common denominator for its entries in $B,A$
has log at most
$$
                 (78(2+\log2)+o(1))N .
$$
In detail the coefficients of the row combination are binomial
integers. Each monomial in $P$ has index $<H=78N$, at least $L$,
and exceeds all column exponents. The odd primes up to
$2\sqrt H$ together cost $o(N)$ by [§2 of the arithmetic
proof](arithmetic.md), the remaining odd primes up to $H$ cost
at most two powers each by (A9), and none larger occur. Apply
the prime number theorem. At two, $v_2(c_d)\ge-d$ and the
convergent moment sum of that same §2 give a loss at most
$H+O(\log H)$ powers in both matrices. Here $D=0$.
Clearing $r,s$ adds only $O(1)$ to the log. The map into
$\mathbb Q/\mathbb Z$ given by each coordinate of the left
side of (C7) has image size at most the resulting denominator.
The common kernel of these maps therefore has
$\xi=78(2+\log2)/16$ as a valid index charge in (C6).

Next bound the right side in the real norm. Write $k=5N-I$
and $a=k/N\in[79/16,5]$. The slope entry at $0\le j<n$ is
four times the constant term of
$$
 t^{i-b-j-q}(1-t)^h(t-1)^q(1+t)^k(1-t^{-2})^{-1/2}.
$$
Since $i-b-j-q\ge1$, this is four times the integral of the
polynomial factor against the probability measure
$dt/(\pi\sqrt{1-t^2})$ on $[-1,1]$, by the binomial moments.
Its modulus is bounded by $4e^{.052N}$ because
$$
 \frac1N\log\max_{[-1,1]}(1-t)^{6N}(1+t)^k
    =6\log\frac{12}{6+a}+a\log\frac{2a}{6+a}<.052 .
$$
The right side decreases with $a$ on this interval.
For the physical integral $M_P$ the same maximum bounds $|P|$
on $[-1,0]$. On $[0,1]$ we have
$$
 |P|\le ((70/73)^{70}(3/73)^3 2^5)^N<1.
$$
The remaining factors of the moment integral give a bounded
absolute integral, as $s^{b+j}(1-s)^q\le1$ and
$\int_0^1 ds/(1-ts)$ has only a logarithmic singularity at $1$.
Consequently the entries of $B_P+G'A_P=M_P+(G'-G)A_P$
are $O_{G'}(e^{.052N})$. For $\delta=1/16$ the right side of
(C7) on these rows is $O_{G'}(\sqrt n\, e^{(.052-\delta)N})=o(1)$
for every pair counted by (C6). It is integral, hence zero.

Finally the quadratic norm gives $m_0\gg_G e^{-RN/2}$.
In a nonzero coordinate pair $(x,y)$ of $(u,v)$ the product
$(y-Gx)(y-G'x)$ is a nonzero rational with bounded denominator.
If $\|T(u,v)\|_2=z$ the factors are bounded by $z$ and
$(1+|G-G'|)z/\varepsilon$, respectively. This proves the minimum
bound. Using it in the packing inequality gives more than $N/10$
independent pairs for large $N$, since
$$
   \eta-58/16-78(2+\log2)/16>(R/2-1/16)/10.
$$
This proves (C2). **Open.** The implication supplies only a
partial second system of equations. At large prime indices
exactly $n-I$ dimensions remain before imposing the size bounds. To
exclude degree two by this test one needs for example a bound
below $N/10$ on the rank spanned by pairs satisfying all these
equations *and* both size bounds, along unbounded indices.

## 5. Replay of the controls

Run `python3 -B capcheck.py` and add `--full` for $n=58$.
The [checker](capcheck.py) calculates the squared volume both
from the transformed integral basis and by (C5) at a dyadic
approximation to $G$. For the enclosure, expand
$(1+t^2)^{-1}=\sum_{j\ge0}2^{-j-1}(1-t^2)^j$ on $[0,1]$
inside the integral with weight $-\log t$ for $G$, obtained by
termwise integration of the alternating series. The integrals
of $(1-t^2)^j$ without and with this weight start at $C_0=D_0=1$
and integration by parts gives
$$
        C_j=2j C_{j-1}/(2j+1),\qquad
        D_j=(2j D_{j-1}+C_j)/(2j+1).
$$
After $w+36$ terms the tail is at most $2^{-w-36}$.
Rounding down at the same precision gives error $\le2^{-w-35}$.
The map from the approximate weighted coordinates to the exact
ones is a shear. It and its inverse have operator norm at most
$1+2^{-35}$. The error in log volume is thus at most $n2^{-35}$.
The checker uses the series for $2\operatorname{arctanh}((x-1)/(x+1))$
with a geometric remainder after reducing logarithms to $1\le x\le2$.
The finite controls do not certify the asymptotic analytic input.
