# Simultaneous shifts in the mixed-moment kernel

## 1. Rate check and decision

For Catalan's constant $G=L(2,\chi_{-4})$ and a hypothetical quadratic equation $G^2-rG+s=0$ over $\mathbb Q$, the question is whether one can force additional exact moment equations on many **consecutive shifts of the same short pair**. The target is M3 and no rung is settled. The closest input is [the earlier joint-kernel proposal][prior], which gave one set of extra equations on $\lfloor N/16\rfloor$ rows and a rank lower bound $N/10$. Here we improve the arithmetic budget, pay for shifts, and prove a separate nonvanishing theorem about polynomial multipliers.

Let $N$ be a positive integer and
$$
 (n,b,q,g,h)=(58,9,3,5,3)N,\quad
 L=70N,\quad C=75N,\quad H=78N,\quad A_0=22N.
$$
Use the rational matrices $B,A$ in §2 and identify $u,v\in\mathbb Z^n$ with polynomials in $z$ in ascending coefficient order. Write $S$ for the right shift, multiplication by $z$ when the product has degree below $n$. Put
$$
 \mathcal K=\{(u,v):Bu+Av=0\},\qquad
 E_w=v-Gu,\qquad R=295.062 .
$$
Call $w=(u,v)$ short if
$$
            \|u\|_2\le e^{(R-1/16)N},\qquad
            \|E_w\|_2\le e^{-N/16}.
 \tag{1}
$$

**Theorem 1 (proved here, [algebraic proof](algebra.md)).** For a set of prime indices $N$ of natural density at least $53^{-3}$ among primes, the following holds for every number field of degree at most $52$. If $u\ne0$ and all $l+1$ shifts $S^j w$, $0\le j\le l<n$, fit without truncation and solve the first equations $Bu+Av=0$ over the field, then the separate vectors $S^i u,S^i v$ for $0\le i\le\lfloor l/159\rfloor$ are jointly independent. This excludes matching the polynomials $u$ and $v$ by low-degree multipliers, uniformly in their height. By (S2a) this also gives independence of the products $z^i u^j v^{m-j}$ for $0\le i\le\lfloor l/159\rfloor$, $0\le j\le m$, at every fixed or varying positive integer $m$.

**Theorem 2 (conditional).** Assume the uniform prescribed-column estimate (6) of §3 and suppose that $G$ has degree two with trace $r$ and norm $s$. Let $I,l$ be given by any row of the following table. For all sufficiently large $N$ there are at least the indicated number of independent integral pairs $w$ with both degrees $<n-l$. For each of them, every $S^j w$, $0\le j\le l$, is a short pair in $\mathcal K$ satisfying
$$
 B_i v'+A_i(rv'-su')=0,\qquad L+l\le i<L+l+I,
 \quad (u',v')=S^j w,
 \tag{2}
$$
where $B_i,A_i$ are taken on $P=t^i(1-t)^h(1+t)^{5N-I-l},\ D=0$.

| $I$ | $l$ | independent starting pairs |
| --- | --- | --- |
| $\lfloor N/16\rfloor$ | $0$ | $0.21N$ |
| $\lfloor N/8\rfloor$ | $0$ | $0.13N$ |
| $\lfloor N/16\rfloor$ | $\lfloor N/128\rfloor$ | $0.11N$ |

In the last case and on the prime set of Theorem 1 we can also select $560$ starting pairs obeying all these conditions such that **all**
$$
 S^i u_j,\ S^i v_j,\qquad
        1\le j\le560,\quad 0\le i\le t_*=\lfloor l/159\rfloor
 \tag{3}
$$
are linearly independent over $\mathbb Q$. Their number is $(1120/20352+o(1))N$.

**Corollary (conditional only on (6)).** Without assuming any degree for $G$, in the last case we can instead use pure rows $P=0$, $D=t^i(1-t)^h$ in (2). Then both $u'$ and $v'$ are annihilated by $B_i$. The starting rank is at least $N/18$ in this version, and (3) still holds on the same prime set. Every nonzero real combination of the polynomials in (3) has at least $I$ sign changes in $(0,1)$. The two versions can use different pairs.

**Threshold.** On weighting $w\mapsto (e^{-RN}u,E_w)$, the [two prime ranges](digits.md) gain $395/24$ in log volume per $N^2$ against the joint bound of [the earlier proposal][arith]. Let $\eta=49.08$. Under §3 the negative log covolume per $N^2$ eventually exceeds $\eta$, since
$$
 \eta<6447.4755+1417\log 2
       -24733/4-(14009/8)\log 2+395/24.
$$
For the last row of Theorem 2 take $\delta=1/15$ initially. Let
$$
 K_0=78(2+\log2),\qquad
 J=R+(R+70)+70+2(R+K_0+6).
$$
The log cost of the extra conditions per $N^2$ is at most
$\xi+o(1)$ with $\xi=9K_0/128+J/128$. The criterion is
$$
 \eta-58\delta-\xi>0 .
$$
The left side exceeds $16.75$, enough to select the pairs in (3). The proof below includes saturation, the index costs and the individual coefficient bounds. The mathematical input for the volume is a rational gcd of all joint maximal minors.

**Three scales.** The [replay](replay.py) uses the exact counts (D5) and the actual primes on both intervals. The gain is $\sum c_{N,p}\log(p)/N^2$. The balance uses this gain in the displayed exponent instead of its integral, before subtracting any safety margin. Logs are rounded. Other lower order terms are omitted. These are controls of the changed rates, independent of whether $N$ itself is prime. They give no finite threshold for Theorem 2.

| $N$ | $l$ | $t_*$ | gain | condition cost | balance |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 32768 | 256 | 1 | 16.463124 | 28.460690 | 16.763466 |
| 65536 | 512 | 3 | 16.436248 | 28.460690 | 16.736590 |
| 131072 | 1024 | 6 | 16.470231 | 28.460690 | 16.770573 |

**Decision.** A prospective degree-two contradiction can now attack the existence of the simultaneous families (3) or the rank thresholds above. For example, prove for each fixed trace and norm that the final shifted system with (1) spans fewer than $0.11N$ dimensions at unbounded indices. The supplementary equations currently leave a much larger rational space. No contradiction follows from their rank alone.

**Overlap.** The [unequal endpoint proposal](https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/proof.md) uses $128\mid N$ and different row parameters for a scalar irrationality measure. That prime schedule does not supply the $N=p$ specialization used here. Litsey v7 §4 already obtains a larger aggregate scalar corank saving using further intervals. The budget here uses only the two ranges proved in this package and counts them once. The earlier repository proposals are unreviewed for this use. None is assumed.

## 2. The split matrices

Use [OpenAI §2][oai] and [Litsey v7 §2][lit] at the parameters of §1. We include definitions and the moment calculation. The independent variables in the moments are $t,x$ and $s$ continues to denote the hypothetical norm. Put $c_i=[t^i]\,(1-t^2)^{-1/2}$, zero for odd or negative $i$. Row pairs consist of polynomials $P,D$ of degrees $<H$, orders at zero at least $A_0,A_0+1$ respectively, both divisible by $(1-t)^h$ and satisfying
$$
 D\equiv tP/\sqrt{1-t^2}\pmod{t^L}.
$$
Use the basis with $P=t^i(1-t)^h$ and $D=(1-t)^h[t^{i+1}/\sqrt{1-t^2}]_{<L}$ for $A_0\le i<C$, followed by $P=0,\ D=t^i(1-t)^h$ for $L\le i<C$. Indeed divide by the endpoint factor. The first $53N$ coefficients choose $P$, the contact fixes the second component below $L$, and $5N$ free tail coefficients remain. This also works after reduction at any odd prime.

In a raw column $b\le j<L$ take
$$
 M^{{\rm raw}}_j(P,D)=\int_{-1}^1\int_0^1
 \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\frac32{\bf1}_{t>0}D(t)\right)
 \frac{x^j}{1-tx}\,dx\,dt,\qquad
 A^0_j(P)=4\sum_i [t^i]P\ c_{i-j}.
$$
Put $B^0_j=M^{{\rm raw}}_j-G A^0_j$. Filter each array by taking the columns
$\sum_{a=0}^q(-1)^a\binom qa F_{b+j+a}$, $0\le j<n$. The resulting matrices are $M=B+GA$, $A$ and $B$.

For clarity, $m_i=\int_{-1}^1 t^i |t|/\sqrt{1-t^2}\,dt$ equals $2/((i+1)c_i)$ for even $i\ge0$ by integration by parts and zero for odd $i$. Put $m_{-1}=0$. For nonnegative $i,j$ the two unfiltered monomial integrals without the multiplier $-3/2$ are
$$
 M_0(i,j)=\sum_{a\ge0}\frac{m_{i+a}}{j+1+a},\qquad
 Z_0(i,j)=\sum_{a\ge0}\frac1{(i+1+a)(j+1+a)}.
$$
Integrating first in $x$ shows absolute convergence even at the endpoint, with at worst a logarithm against the integrable weight. Let $K^-_i=M_0(i,0)$ and $K^+_j=M_0(0,j)$. Then
$$
 i K^-_i=(i-1)K^-_{i-2}+m_{i-2}+m_{i-1}\quad(i\ge1),\qquad
 (j-1) K^+_j=(j-2)K^+_{j-2}+2/(j-1)\quad(j\ge2).
$$
Drop terms with a vanishing prefactor. In the first recurrence subtract the summands of the two $K$ terms using $(i+1)m_i=i m_{i-2}$. The difference is $m_{i+a-2}-m_{i+a}$. For the second recurrence pair summand $a-2$ in $K^+_j$ with $a$ in $K^+_{j-2}$ for $a\ge2$. The difference is $m_{a-2}-m_a$. Including the initial two summands gives the displayed recursion.

The initial values are $K^-_0=K^+_0=4G$ and $K^+_1=3\zeta(2)/2$. For the first, put $t=\sin\theta$ after integrating in $x$ and pairing opposite $t$. The integral of $\log((1+\sin\theta)/(1-\sin\theta))$ over $[0,\pi/2]$ equals $-4\int_0^1\log y/(1+y^2)\,dy$ by $y=\tan(\pi/4-\theta/2)$. This gives the Catalan series by integration. For the second use $\sum_{k\ge1} x^{2k}/(2k^2 c_{2k})=(\arcsin x)^2$ by the equation $(1-x^2)y''-xy'=2$ and zero data at zero. Let $x$ increase to one and use Euler's $\zeta(2)=\pi^2/6$.

Let $k^\pm$ denote the recursions above with zero initial data, and $H_i^{(a)}=\sum_{k=1}^i k^{-a}$. Define
$$
 \begin{aligned}
 M^0(i,j)&=\begin{cases}k^-_{i-j}&i\ge j,\\k^+_{j-i}&i<j\end{cases}
           -\sum_{a=0}^{\min(i,j)-1}\frac{m_{i-a-1}}{j-a},\\
 Z^0(i,i)&=-H_i^{(2)},\qquad
 Z^0(i,j)=\frac{H_i^{(1)}-H_j^{(1)}}{i-j}\quad(i\ne j).
 \end{aligned}
$$
Indeed $M_0(i,j)-M_0(i+1,j+1)=m_i/(j+1)$ gives
$M_0(i,j)=M^0(i,j)+4G c_{i-j}+\tfrac32\zeta(2)c_{j-i-1}$
by the recursions. Partial fractions give $Z_0(i,j)=Z^0(i,j)+{\bf1}_{i=j}\zeta(2)$. By contact the $\zeta(2)$ terms cancel and
$$
             B^0_j(P,D)=\sum_i \bigl([t^i]P\, M^0(i,j)-
                                      \tfrac32 [t^i]D\, Z^0(i,j)\bigr).
 \tag{4}
$$

## 3. Arithmetic, real hypothesis and weighted covolume

The arithmetic estimate is proved here. The quantitative conclusion uses a real prescribed-column estimate, stronger than scalar decay. Both Theorem 2 and the pure-row argument in §7 retain (6) as a hypothesis. The [mixed-minor estimate in the later proposal](https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/proof.md) has its own constants and is not used to discharge (6). Theorem 1 and the two-interval improvement in [the digit proof](digits.md) are independent of the real estimate.

**Arithmetic bound (proved here).** Let $\mathcal R_N$ be the primes on the two intervals of (D4), and $d_N$ the positive rational gcd of **all** $n$-minors of $[B\ A]$. The [outside-prime proof](outside.md) gives
$$
 -\sum_{p\notin\mathcal R_N}v_p(d_N)\log p
  +2n\sum_{p\in\mathcal R_N}\log p
 \ \le\ \left(\frac{24733}4+\frac{14009}8\log2+o(1)\right)N^2 .
 \tag{5}
$$
This is the precise prime-by-prime budget in the proof of [the joint minor estimate (A1), §§2–4][arith]. There the elementary loss is $2n$ for the primes used here, all below $29.5N$. A scalar determinant clearing would not suffice. By (D5),
$$
 -\log d_N\le \left(\frac{24733}4+\frac{14009}8\log2-\frac{395}{24}+o(1)\right)N^2 .
$$

**Real hypothesis.** In the original Chebyshev basis, let $P_{J,K}$ be the determinant after deleting columns $K$ from the physical matrix $M$ and inserting the columns $J$ of the slope matrix $A$, with $|K|=|J|=a$. There is no restriction relating the sets of indices, numbered from zero. Put $\lambda=\log(4/3)$ and $\log0=-\infty$. Assume uniformly
$$
 \log |P_{J,K}|\le -6447.4755N^2+278.376313578Na
        +\lambda\left(\sum_{j\in J}j-\sum_{k\in K}k\right)+o(N^2).
 \tag{6}
$$
This is the pointwise input (C3) of the [weighted proof][cap], inspired by [Litsey v7 §§5–6](https://hexagonmath.org/pdf/2610.00187v7#page=27). To specify its scope, the omitted physical labels enter the generalized Vandermonde of Lemma 5.6 and the inserted labels enter the quadrature weights. The signed prescribed-node estimate in the proof of Theorem 5.1 is needed in this approach. Theorem 5.1 for the scalar pencil by itself gives no such joint-minor estimate. We take (6) directly as a hypothesis. No conditional conclusion of the earlier package is invoked.

For (6), the original rows in order $0\le a<n$ are
$$
 (1-t)^h t^{C-1}
 \big(T_{|a-g|}(1/t),\operatorname{sgn}(a-g)U_{|a-g|-1}(1/t)\big),
$$
where $T,U$ are the Chebyshev polynomials of the two kinds, $U_{-1}=0$. They satisfy contact since the difference $tP/\sqrt{1-t^2}-D$ is
$t^C(1-t)^h (t/(1+\sqrt{1-t^2}))^{a-g}/\sqrt{1-t^2}$ by the Chebyshev identities. The first components for $a\ge g$ have triangular leading factors $1$ for $a=g$ and $2^{a-g-1}$ otherwise. Subtracting row $g+i$ from row $g-i$ leaves pure second components with leading factors of modulus $2^i$ for $1\le i\le g$. With $m=n-g$ the determinant multiplier from split to original is therefore, in absolute value,
$$
                   2^{(m-1)(m-2)/2+g(g+1)/2}=2^{1417N^2+O(N)}.
$$

Theorem 2 needs the rank of $[B\ A]$ for all large $N$. The slope part has rank $m$ on the first $m$ rows. Write $w=h+q$. Its entries there are $4(-1)^h[t^{i+h-b-j}]\,(1-t)^w/\sqrt{1-t^2}$ at row $i$, column $j$. A dependence with coefficients $a_i$ would give
$$
 \frac{(1-t)^w U}{\sqrt{1-t^2}}=V+O(t^{n+w+g}),\qquad
 U=\sum a_i t^{C-1-i},\quad\deg V<w+g ,
$$
by the vanishing of the coefficients from $H-b-n$ to $H-b-1$. Hence
$(1-t^2)(U'V-UV')+(t-w(1+t))UV$
has order at least $n+w+g-1$ by differentiation and degree at most $n+w-1$. It is zero. If $V\ne0$ this forces the quotient of the left side by $V$ to be constant, impossible by the irrational square root. If $V=0$ the contact forces $U=0$. The last $g$ rows of $A$ vanish, and the last $g$ rows of $B$ on the first $g$ columns give an invertible matrix. In fact after stripping $-3/2$ the entries are double integrals of $t^{L+i}(1-t)^h x^{b+j}(1-x)^q/(1-tx)$ on the unit square. Symmetrizing the expanded determinant in the two lists of variables multiplies the common positive weights by two Vandermondes and the determinant of $1/(1-t_i x_j)$, up to $(g!)^{-2}$. The Cauchy formula makes this positive almost everywhere. This proves full rank.

Set $\varepsilon=e^{-RN}$ and $T(w)=(\varepsilon u,E_w)$. The rank of the saturated lattice $\mathcal K$ is $n$ and the volume in its transformed span is
$$
        V=\operatorname{covol}(T\mathcal K)
        =\frac{\sqrt{\det(M M^{\mathsf T}+\varepsilon^2 A A^{\mathsf T})}}{d_N}.
 \tag{7}
$$
To see this, lift an integral basis of the free image of $[B\ A]$ to complementary columns for an integral basis of $\mathcal K$. These $2n$ vectors form a unimodular basis. Only the complement contributes a nonzero maximal minor after applying $[B\ A]$, so the image has determinant of modulus $d_N$ by invariance of the gcd under unimodular operations. The full volume after $T$ is $\varepsilon^n$. Project the transformed complementary columns orthogonally off the transformed kernel. Their volume is $\varepsilon^n/V$. The map $[B\ A]T^{-1}=[\varepsilon^{-1} M\ A]$ multiplies this projected volume by $\varepsilon^{-n}$ times the numerator in (7), and gives the original image volume. This proves (7).

By Cauchy–Binet the radicand is the sum of at most $4^n$ squares of maximal minors of $[M\ \varepsilon A]$. Since $\sum J-\sum K\le an$ in sum notation and $R>278.376313578+58\lambda$, the weight pays for both the $Na$ cost and the label differences in (6). In the split basis (5), (6) and the two-interval gain give $V\le e^{-\eta N^2}$ for all sufficiently large $N$.

## 4. Paying for shifts

For every entry of either split matrix the log of a **common** denominator is at most $(K_0+o(1))N$. Indeed, at odd primes $p>2\sqrt H$ at most two powers are needed by (D1). No primes $p>H$ occur, by the factorial and harmonic formulas and (D2). At smaller odd primes the factorial ratios $h_z$ there have valuations bounded in absolute value by $O(1+\log_p H)$ by the carry count. The same bound on losses follows for the entries by (D2) and (4). Thus odd primes cost $(156+o(1))N$ by the prime number theorem.

At two the moment series $\sum_{a\ge0}m_{i+a}/(j+1+a)$ converges in $\mathbb Q_2$ for the indicated monomial indices, with valuation at least $i-O(\log H)$, since $v_2(m_k)=k+1-s_2(k)$ at even $k$, where $s_2$ counts binary ones. The identities of §2 telescope there as well, giving $M^0(i,j)$ plus fixed dyadic-field multiples of $c_{i-j}$ and $c_{j-i-1}$. Since $v_2(c_i)\ge-i$ at nonnegative indices, the loss in $M^0$ is at most $H+O(\log H)$. In (4) the $P$ coefficients are integral and the $D$ coefficients lose at most $L$ powers, with $Z^0$ losing only $O(\log H)$. The same $H+O(\log H)$ bound holds on the slopes. This gives $K_0$. Fixed denominators of $r,s$ cost $O(1)$ more. Every split entry is bounded in real modulus by $e^{6N+o(N)}$ by §2, since the $\ell^1$ coefficient norms of $P,D$ are $O(H2^h)$, the filter has norm $2^q$, $c_i\le1$, and the two unfiltered kernels are absolutely integrable.

Take $\delta=1/16$ when $l=0$, and $\delta=1/15$ otherwise. The ball of radius $e^{-\delta N}/2$ in the $n$-dimensional transformed span has log volume $-58\delta N^2+o(N^2)$ by inscribed and circumscribed cubes. Some translate contains at least $\exp((\eta-58\delta+o(1))N^2)$ transformed lattice points by averaging over a fundamental domain. Differences of their preimages have norms at most $e^{(R-\delta)N}$ in $u$ and $e^{-\delta N}$ in $E_w$. We now keep a fiber of several maps before subtracting any one retained point. Counts of possible values below use diameters on the translate, so no bound on its center is needed.

For a coefficient vector $a$ set
$$
 \mu_j(a)=\int_0^1 x^{b+j}(1-x)^q a(x)\,dx .
$$
On polynomials of degree $<n-l$, $0\le j<l$, the common denominator divides $\operatorname{lcm}(1,\ldots,L)$, whose log is $(70+o(1))N$ by the prime number theorem, the higher prime powers contributing $o(N)$. Define $S$ provisionally with truncation for the translate. The first step below ensures all subsequent differences have no truncation.

* Keep common values of the top $l$ entries of $u$, at log cost at most $(R+o(1))Nl$. On differences these entries of $v$ also vanish since $v$ is integral and $\|E_w\|_2<1$.
* For each $0\le j<l$ keep common values of $\mu_j(u)$ at log cost at most $(R+70+o(1))N$ by the diameter, the common denominator for differences and $\|\mu_j\|\le\sqrt n$. Keep also common values of $\mu_j(v)$. After the preceding selection these differ by at most $\sqrt n e^{-\delta N}$, so log cost $(70+o(1))N$ suffices.
* For each $1\le j\le l$ keep common values of the two entries of $B S^j u+A S^j v$ corresponding to the first row ($i=A_0$) and the pure second row at $i=L$. The log cost is at most $2(R+6+K_0+o(1))N$ per shift, by the entry and denominator bounds.

Here and below keeping common values means taking a fiber of maximal cardinality. The first three steps cost at most $JNl+o(N^2)$. For any differences retained, they imply all of (S1). To see this, on a row pair $(P,D)$ divisible by $t$, the physical form $M$ and slope form have the identities
$$
 \begin{aligned}
 M(P,D;Sa)&=M(P/t,D/t;a)-c(P,D)\mu_0(a),\\
 A(P;Sa)&=A(P/t;a).
 \end{aligned}
 \tag{8}
$$
Here $M(P,D;a)$ means the row applied to $a$ and $c(P,D)$ is the integral in $t$ of the row weight of §2 divided by $t$. Use $tx/(1-tx)=1/(1-tx)-1$ and the slope coefficient formula. The identity for $B$ has the same subtracted term. The subspace on which $(P/t,D/t)$ is an admissible row is cut out by the coefficient of $t^{A_0}$ in $P$ and the coefficient of $t^L$ in $D-tP/\sqrt{1-t^2}$. Indeed the order of $D$ improves with that of $P$ by contact. The two exceptional rows above span a complement by their leading terms. Induct on the shift. Apply (8) off the complement using $\mu_0(S^{j-1}u)=0$, and use the two imposed equalities on the complement. This proves (S1).

## 5. The second equations and multiplicities

For each row $P_i=t^i(1-t)^h(1+t)^k$, $D=0$, $k=5N-I-l$ and $L\le i<L+I+l$, take the residue in $\mathbb Q/\mathbb Z$ of
$$
                B_i v+A_i(rv-su).
$$
These are integer combinations of the first-range rows since $i\ge L$ and $i+k<C$. The common denominator bound gives at most $\exp((K_0+o(1))N)$ values for each residue. Keep a largest common fiber and subtract one retained point from all the others, including itself. With
$$
 \xi=\frac{J l+K_0(I+l)}N
$$
we now have at least
$$
          \exp\bigl((\eta-58\delta-\xi+o(1))N^2\bigr)
 \tag{9}
$$
distinct pairs obeying the shift conditions. Each displayed second output is integral. For $G'=r-G$ it equals
$$
       (B_i+G'A_i) E_w=(M_i+(G'-G)A_i)E_w ,
$$
by $Bu=-Av$ and $GG'=s$.

We check that these integers vanish. The slope entry applied to column $j$ is four times the constant term of
$$
 t^{i-b-j-q}(1-t)^h(t-1)^q(1+t)^k(1-t^{-2})^{-1/2}
$$
at infinity. Since $i-b-j-q\ge1$, this is four times the integral of the polynomial factor against $dt/(\pi\sqrt{1-t^2})$ on $[-1,1]$, by the even moments. Put $a=k/N\in[39/8,5]$. The log supremum of $(1-t)^{6N}(1+t)^k$ there divided by $N$ is
$$
    6\log\frac{12}{6+a}+a\log\frac{2a}{6+a}<.059 .
$$
The expression decreases with $a$ on this interval. It also bounds $N^{-1}\log|P_i(t)|$ on the negative half. On $[0,1]$ use $|P_i(t)|\le ((70/73)^{70}(3/73)^3 2^5)^N<1$. The remaining absolute integral in the physical form is bounded uniformly by §2. Thus the second outputs are $O_{G'}(\sqrt n\,e^{(.059-\delta)N})=o(1)$ and vanish for all sufficiently large $N$.

The same equations at the common indices $L+l\le i<L+l+I$ hold for every shift up to $l$. Indeed $P_i/t=P_{i-1}$, so (8) reduces the shifted equations to the original ones because the moments $\mu_j(v)$ vanish. This proves (2). The pairs and all their shifts obey the norm bounds at exponent $\delta$ since the shifts have no truncation.

Two distinct points in the transformed lattice are separated by at least $c_G e^{-RN/2}$. For a nonzero difference take a nonzero coordinate pair $(x,y)$. The product $(y-Gx)(y-G'x)$ is nonzero rational of uniformly bounded denominator. For $a=\|T(w)\|_2$ the factors have moduli at most $a$ and $(1+|G-G'|)a/\varepsilon$ respectively, giving the separation. In the span of dimension $d$ of our points, disjoint open balls of half this separation around each transformed point are contained in the ball of radius $e^{-\delta N}$ plus that half separation. Comparing volumes in (9) gives
$$
        d\ \ge\ \left(\frac{\eta-58\delta-\xi}{R/2-\delta}-o(1)\right)N .
$$
This proves the three starting ranks of Theorem 2 with the strict margins checked by [the replay](replay.py).

## 6. Selecting independent coordinate shifts

Use the last row of Theorem 2, with $\delta=1/15$ at this stage. Distinct pairs counted in (9) have distinct $u$ because equal $u$ would give integral $v$ differing by less than one. In the projected span, any two $u$ have separation at least one and each has norm at most $e^{(R-\delta)N}$. The same ball count gives projected dimension at least
$$
      \left(\frac{\eta-58\delta-\xi}{R-\delta}-o(1)\right)N>N/18 .
$$
Choose a basis of the projected span from these vectors and lift them by their original pairs. Their rational span $W$ has dimension $d>N/18$ with injective first projection. All its elements satisfy (S1) and (2) and have the prescribed zero tail. We will bound sizes again after taking combinations.

For a prime of Theorem 1 and each nonzero $w\in W$, let $C(w)$ be the $n$ by $m$ matrix of (S2), $m=2(t_*+1)$. Every nonzero $a\in\mathbb Q^m$ gives an injective linear map $w\mapsto C(w)a$ by Theorem 1. We show we can select $b$ rational vectors whose concatenated matrices have full column rank whenever $bm\le d$.

Suppose the current columns span a rational space $U$ of dimension $j m$, $j<b$. If the next $w$ is bad, then $C(w)a\in U$ for some nonzero **rational** $a$, since all current matrices are rational. Normalize one nonzero coordinate of $a$ to one. A $d$ by $d$ minor of the matrix of $w\mapsto C(w)a$ is nonzero. On this chart, solving those $d$ equations expresses the $d$ coordinates of $w$ rationally in the $m-1$ parameters of $a$ and $jm$ parameters for an element of $U$. Their total is less than $d$. These rational functions are algebraically dependent over $\mathbb Q$ by transcendence degree, so all bad points on this chart lie on a proper polynomial zero set. There are only finitely many choices of the normalized coordinate and the minor. A finite union of such zero sets cannot cover $\mathbb Q^d$ since the field is infinite. This argument requires injectivity only at rational parameters. It proves the selection inductively.

Take $b=560$, since $560m/N\to1120/20352<1/18$. Some maximal minor of the concatenation is now a nonzero polynomial of degree at most $560m$ in the coordinates of the chosen pairs in the lifted basis. By univariate interpolation one variable at a time, the polynomial does not vanish everywhere on the integer grid $\{0,\ldots,560m\}$ in each coordinate. Select there. Each pair is integral, and the norm increases by a factor of at most $d\cdot560m$, polynomial in $N$. The slack $1/15-1/16>0$ absorbs this factor in both bounds of (1) for all sufficiently large $N$, uniformly over all shifts. This proves (3).

**Limit.** The exact extra equations are independent on the rational kernel on this prime set. Indeed the map $w\mapsto(Bu+Av,Bv+A(rv-su))$ is invertible since scaling by $p^2$ gives diagonal reduction with two invertible blocks by [the algebraic proof](algebra.md), away from the fixed denominators of $r,s$. Independent row combinations stay independent by surjectivity. This alone leaves dimension $n-I$ before imposing the shift constraints or size bounds. Neither the lifting nor the projected independence proves an upper bound on the dimension of the short span.

## 7. Pure second rows without a quadratic assumption

Use the last line of the table through §4 unchanged. In §5 take instead $P=0$, $D=t^i(1-t)^h$, $L\le i<L+I+l<C$. These are pure basis rows with no extra endpoint factor. We have $A_i=0$, $B_i u=0$ and $B_i v=B_i E_w$. Keep a common residue for $B_i v$ modulo the integers at the same upper cost. Each entry of $B_i=M_i$ is bounded by $3\zeta(2)/2$, since the powers and endpoint factors on the unit square are at most one and $\int_0^1\int_0^1(1-tx)^{-1}\,dt\,dx=\zeta(2)$. The resulting integral outputs therefore vanish by the bound on $E_w$. The shift formula (8) uses $t^{-1}D$ on the preceding index and $\mu_j(v)=0$, giving the common equations for all shifts. The count (9) and the projected rank and selection in §6 require no quadratic norm. This proves the rank $N/18$ and (3).

For a real combination $a(x)$ of the coefficient polynomials in (3) we have
$$
  \int_0^1 x^b(1-x)^q a(x) f_j(x)\,dx=0,
  \qquad f_j(x)=\int_0^1\frac{t^{L+l+j}(1-t)^h}{1-tx}\,dt,
  \quad 0\le j<I .
$$
At strictly increasing points of $(0,1)$ the evaluation determinant of any initial $m$ functions at $m$ points is strictly positive. Expanding and symmetrizing in the integration variables gives the integral of the positive weight times the Vandermonde in those variables and the Cauchy determinant, divided by $m!$. By the Cauchy formula the product is positive off the diagonals. If a nonzero $a$ has $m-1<I$ sign changes, use the determinant of the first $m$ functions evaluated at those $m-1$ points and one variable point $x$. Its sign switches precisely at the specified points by column permutations. After a possible overall sign its product with $a(x)$ is nonnegative and positive almost everywhere, contradicting the displayed orthogonality. The independence in (3) holds over the reals as well, by a nonzero rational minor.

**Replay.** Run `python3 -B replay.py` in this directory. The script checks the strict inequalities using the series for $2\operatorname{arctanh}((x-1)/(x+1))$ and a geometric tail for logarithms, computes the prime sums and reconstructs the finite-field seed certificates. It compares the three raw digit formulas with direct rational entries for 223,626 monomial cases, covering all $0\le i<78N$, $9N\le j<70N$ at $N=1$ with $p=19,23,29,41,59,73$, $N=2$ with $p=31,47,79,97$, and $N=5$ with $p=83$. For finite-field polynomials it prints the residues in ascending order without primitive rescaling. None of those polynomials is being evaluated at $G$. The finite displays use floating point only for illustration. The real estimate (6) remains a hypothesis.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/proof.md
[arith]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/arithmetic.md
[cap]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/cap.md
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf
[lit]: https://hexagonmath.org/pdf/2610.00187v7#page=8
