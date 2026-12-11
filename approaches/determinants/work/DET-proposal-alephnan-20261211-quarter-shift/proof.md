# A quarter progression crossing the origin

## 1. Rate check

The target is irrationality of more rational translates of $G=L(2,\chi_{-4})$ by multiples of $\pi^2$. The criterion compares a denominator exponent $\Lambda$ and a decay exponent $D$ for a family of integer-scalable determinant polynomials of degree at most $r$. For every sufficiently large integer $r$ we require a common multiplier $\le\exp((\Lambda+o(1))r^2)$ and absolute values $\le\exp((-D+o(1))r^2)$ within $\exp(-\rho r)$ of the target. At least one polynomial must be nonzero at each rational argument. The threshold is **$D-\Lambda>0$**. Section 2 proves that this gives an irrationality exponent at most $\rho/(D-\Lambda)$.

**Theorem (proved here, submitted for review).** In each row and for each sign, every sufficiently large positive integer $q$ and every integer $p$ satisfy
$$
 |G\pm c\pi^2-p/q|>q^{-M}.
$$
The table uses exact rational upper bounds $L$ for $\Lambda$ and lower bounds $D$ for the available decay. It has $\rho<M(D-L)$ in every row.

| $c$ | weights | $1000(\delta,g,h,\alpha)$ | $1000(d_0,g_0)$ | $D$ | $L$ | $D-L$ | $\rho$ | $M$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1/48$ | $(1,-3,2)$ | $(99,7,111,75)$ | $(99,7)$ | 3.31244 | 3.27833 | 0.03411 | 7.14250 | 209.4 |
| $13/144$ | $(3,-1,-2)$ | $(74,0,117,87)$ | $(74,0)$ | 3.45891 | 3.39118 | 0.06773 | 7.27140 | 107.4 |
| $1/16$ | $(1,-4,3)$ | $(1,100,115,50)$ | $(6,75)$ | 3.56290 | 3.49918 | 0.06372 | 7.35930 | 115.5 |
| $5/48$ | $(1,0,-1)$ | $(64,0,172,83)$ | $(64,172)$ | 3.62681 | 3.19494 | 0.43187 | 7.58779 | 17.57 |

**What changes.** Sean Litsey [L, §§2–8](https://hexagonmath.org/pdf/2612.00901v1) introduced the moving-pole Löwner construction with nonnegative speeds. The closest repository predecessor is [#124, §§1, 4, 6](../DET-proposal-alephnan-20261211-moving-pole-slopes/proof.md) at `911a02b79f7af729b75ed60541571262508b1b17`. Its exploratory $s=v/u=-3$ search with the quarter pole fixed reported a best margin near $-0.0208$. It obtained the $1/16$ pair conditionally. [L, Theorem 1.3(i)] states $247.841$ for the $13/144$ pair after rational scaling and $18.856$ for the $5/48$ pair.

Here the quarter shift is **negative**, $-\lceil\delta r\rceil$. This delays the first positive prime hit by $\delta$ in the scaled variable. It also adds negative-index terms to the rational corrections and positive real sites to the energy problem. The gain comes from enlarging certain intervals on which a matrix loses rank. For example, take the first row with $a=1/4$, $p\equiv1\bmod4$ and the limiting ratio $p/r=0.7$. The first positive quarter hit moves from $0.175$ to $0.274$. A class starting at $0.175<y<0.274$ has two common nodes. The first now sees no hits and the second sees one hit in each progression. The simple-pole sum there is $4-6+2=0$ and the square sum is $16-12+2=6$. Thus its block in §3 is $\operatorname{diag}(0,-6)$. Both kernels contribute at $\lambda=0$. For weights $(1,s,-1-s)$ its off-diagonal entry becomes $3+s$, so the rank loss disappears for $s\ne-3$.

The changed test for the first two rows is
$$
 \tfrac12(V(1)+V(b))-V(0)-V(-g)-V(\delta)
       -2(V(-h)-V(J))>\Lambda(-\delta,g,h,\alpha).
$$
Here $b=1+2\alpha$. The [field calculation](field.md) expresses $V$ using elementary logarithms. Its auxiliary locations $d_0,-g_0$ can differ from the actual endpoints. Formula (6) there charges all active progressions, omitting the half progression in the last row. Section 3 certifies the right side. The four positive margins warrant proceeding. Section 3.4 shows exactly which rational weight ratios pass this test for the first three parameter choices. M2 remains open.

**Three finite sizes.** Use the undeleted minor $P$, first pole $1/4$, and its attached number $\xi$ from §2. The unique rational $k$ with $kP$ primitive integral and positive-leading includes all content removal. Columns give $(\log|k|,-\log|P(\xi)|,-\log|kP(\xi)|)/r^2$, rounded. For any nonzero minor $|k|$ is at most the common clearing integer. The primitive coefficient length (sum of absolute values) is at most $\exp((L+o(1))r^2)$ too, since each entry has coefficient length $O(\log r)$ by the fixed pole spacing, and expansion costs only a factorial. The approximation criterion uses the degree and local decay.

| $c$ | $r=12$ | $r=18$ | $r=24$ |
| --- | --- | --- | --- |
| $1/48$ | 2.327726, 2.422302, +0.094576 | 2.574833, 2.686901, +0.112069 | 2.791115, 2.905417, +0.114302 |
| $13/144$ | 2.504480, 2.729477, +0.224997 | 2.939980, 3.012679, +0.072699 | 2.921288, 3.060239, +0.138951 |
| $1/16$ | 2.748068, 2.794236, +0.046168 | 2.932272, 2.984630, +0.052358 | 2.993858, 3.041133, +0.047275 |
| $5/48$ | 2.484280, 2.969931, +0.485651 | 2.438708, 2.878433, +0.439724 | 2.728868, 3.259310, +0.530442 |

[Both signs and exact-record digests](finite.txt) include a negative gain $-0.011388$ at $r=12$, $a=3/4$, $c=1/16$. Here $\lceil\delta r\rceil/r=1/12$ while $\delta=1/1000$. The finite values check the definitions. Only the asymptotic inequalities decide the test.

## 2. Determinants, nonvanishing and the exponent

Write $(u,v,w)$ for the weights, $a\in\{1/4,3/4\}$, $(a_j)=(a,1/2,1)$ and $(c_j)=(u,v,w)$. The number is
$$
 \xi=\sum_j c_j\sum_{k\ge0}(a_j+k)^{-2}
     =\pm8uG+(u+v/2+w/6)\pi^2,
$$
where the plus sign is for $1/4$. Indeed the odd inverse-square sum is $\pi^2/8$ by the Basel sum, and its two mod-four parts differ by $G$. Thus dividing by $\pm8u$ gives exactly the two signs for each listed $c$. In particular the coefficient of $\pi^2$ after dividing by $8u$ for the first class is $(5+2v/u)/48$.

Let $(K_j)=(-\lceil\delta r\rceil,\operatorname{round}(gr),\operatorname{round}(hr))$, $m=\operatorname{round}(\alpha r)$, rounding ties to even, and $N=r+m$. Use common nodes $C=[0,r)\cap\mathbb Z$. Of the next $2m$ integers put every other one, starting at $r$, in the row set $R$ and the rest in the column set $Q$, each set also containing $C$. Define
$$
 \phi(z)=\sum_j\frac{c_j}{z+a_j+K_j},\quad
 f(t)=\sum_{l=0}^{t-1}\phi(l),\quad
 e(t)=\sum_j c_j\sum_{k=0}^{K_j+t-1}\frac1{(a_j+k)^2}.
$$
All sums to a negative count $n$ mean minus the sum from $n$ through $-1$. Only the nonintegral quarter class can have negative count. In row $t$, column $s$, take $(f(s)-f(t))/(s-t)$ off the diagonal and $X-e(t)$ on it. Delete both copies of $I\subset C$, $|I|\le1$, and call the determinant $P_I\in\mathbb Q[X]$. Its degree is at most $r$.

**Nonvanishing.** We give the argument for these shifts, adapting [L, Theorem 3.1]. Fix any real $x$ and set $f'(t)=x-e(t)$ as prescribed derivative data. The value and derivative increments are $\phi(t),\phi'(t)$. Each kernel of the full matrix identifies with the same space of pairs of polynomials $B,H$ of degree $<N$ satisfying
$$
 H=fB\quad\text{at all nodes},\qquad H'=fB'+f'B\quad\text{on }C.
$$
Indeed a column vector $z$ gives $B=\sum_{s\in Q} z_s\prod_{j\in Q\setminus\{s\}}(X-j)$, and $H$ by replacing $z_s$ with $f(s)z_s$. Interpolation gives the inverse from $B(s)$. The other conditions are exactly the matrix equations, by evaluating off $Q$ and differentiating on $C$. The left kernel uses $R$ instead.

For any two pairs, $BH_* - B_*H$ vanishes at all nodes, doubly on $C$, hence identically by degree. If the dimension is at least two, the top coefficient pairs are proportional, so some nonzero pair has both degrees $\le N-2$. Write $\phi=S/T$ with denominator of degree at most three and numerator of degree at most one because $u+v+w=0$. Then
$$
 T(z)\big(H(z+1)B(z)-H(z)B(z+1)\big)-S(z)B(z)B(z+1)
$$
has at least $2N-2$ zeros with multiplicities from consecutive nodes. Indeed there are $r+2m-1$ consecutive pairs and the derivative increments give a second zero at each of the first $r-1$. Its degree is at most $2N-3$ since the two highest possible degrees in the difference cancel. Thus $H/B$ has forward difference $\phi$ ($B=0$ forces $H=0$). This is impossible. In each integer-translation class where a rational function has poles, its difference has at least the two extreme shifted poles. Each active class of $\phi$ has just one. In the two-pole row, omitting the zero weight gives even smaller degree bounds.

In corank one, $B$ cannot vanish throughout $C$. Otherwise divide both polynomials by $\prod_{t\in C}(X-t)$. The derivative conditions preserve the value equations there. The same difference test now has degree $\le 2m-1$ and at least $r+2m-1$ zeros. Thus some common index has both corresponding kernel coordinates nonzero. The adjugate in corank one is a nonzero multiple of the right and left kernel outer product, giving a nonzero singly deleted minor. Corank zero uses $I=\varnothing$.

**Criterion.** By §3 there is an integer $k_r\ge1$ clearing all $P_I$ with $\log k_r\le(L+o(1))r^2$. By [the decay proof](field.md) the bound in §1 holds for every $I$ uniformly in the stated neighbourhood. Choose $M'$ strictly between $\rho/(D-L)$ and $M$, then choose $\eta>0$ small with $\rho/(D-L-\eta)<M'$. For $q$ large take $r=\lceil\log q/(D-L-\eta)\rceil$. If $|\xi-p/q|\le q^{-M'}$, then $q^{-M'}\le e^{-\rho r}$. Choose $I$ by nonvanishing. The nonzero integer $q^r k_r P_I(p/q)$ has modulus at most $\exp((-\eta+o(1))r^2)$, a contradiction. A violation for the normalized shift at exponent $M$ would give one for $\xi$ at $M'$ by multiplication by $\pm8u$ for all sufficiently large $q$. No coprimality is needed.

## 3. Signed prime hits and a common multiplier

This section derives the needed variant of [L, §4 and Appendix B]. Put $T_0=1+\alpha$, $x=p/r$ for an odd prime $p$, $n=N-|I|$ and $A=p^2$ times the deleted matrix. The valuation of a polynomial means the least valuation of a coefficient. The denominators in a single summand of an entry involve at most two factors of size $O(r)$ after the fixed rational classes are cleared. Thus primes $p\le\sqrt{6r}$ cost $O(r\log r)$ each in log denominator, or $o(r^2)$ altogether. Above this cutoff, $p^2$ exceeds all relevant numerators and node differences for large $r$, so $A$ is $p$-integral. No prime above $5r$ contributes, by the rates in §1. We bound the saving $v_p(\det A)$ from the default cost $2n$.

### 3.1. Rational blocks

We take the default cost for $x<x_*=2\alpha/17$. For $x_*\le x\le5$ group the rows and columns of $A$ by residue mod $p$. Entries between different residues vanish modulo $p$ because their divided differences lose at most one power of $p$.

Write $\theta_j=B_j/q_j\in(0,1]$ for $a_j=A_j/q_j$ in lowest terms, where $pB_j\equiv A_j\pmod{q_j}$. The possible triples are $(i/4,1/2,1)$, $i=1,3$, equally weighted by the prime number theorem. Switching the quarter class interchanges them. The integers $k$ at which $a_j+k$ has numerator divisible by $p$ are exactly those with $a_j+k=p(\theta_j+l)$ for integral $l$. The zero denominator at $a_j=1,k=-1$ is never in an oriented sum.

Define $V_t,E_t$ by summing $c_j/(\theta_j+l)$ and $c_j/(\theta_j+l)^2$ over these hits in the **oriented** ranges from $0$ to $K_j+t-1$. Thus $pe(t)$ need not be integral, but $p^2e(t)\equiv E_t\bmod p^2$ and $p(f(s)-f(t))\equiv V_s-V_t\bmod p$. Using a common origin for the $V_t$ cancels the initial sums. In a residue block with local indices $k,j$ (nodes separated by $(j-k)p$), define $B$ by
$$
 B_{k,j}=(V_s-V_t)/(j-k)\quad(k\ne j),\qquad B_{k,k}=-E_t .
$$
In fact the corresponding block of $A$ equals $B$ **modulo $p^2$**. For distinct nodes in this block, between them each progression traverses whole periods modulo $p$. In each period the reciprocals of all nonzero residues sum to zero modulo $p$. The non-hit contribution to the difference is therefore divisible by $p$, and multiplication by $p/(j-k)$ gives the claim. Traversing a negative starting index is harmless since the quarter progression avoids zero.

### 3.2. Two lower bounds

For each block take its right and left rational kernels $K,K'$. The following two lower bounds for the saving use all blocks.
* Sum $\dim K$ over the blocks.
* Fix a **single** $\lambda\in\mathbb Q\cup\{\infty\}$ for this prime. In each kernel restrict vectors $z$ by $\sum(V_t-\lambda)z_t=0$, or $\sum z_t=0$ at infinity. Sum both restricted dimensions over all blocks.

For the first bound use kernel vectors as new columns. For the second, change both bases using restricted vectors. A rational subspace admits such a basis extending to a $p$-integral invertible matrix, since its intersection with the localized standard lattice is saturated. Each selected row or column is divisible by $p$. At an intersection in the same block use the congruence modulo $p^2$. Across blocks with residues $a',b'$ the transformed entry is, modulo $p^2$,
$$
 \frac p{b'-a'}\left((\textstyle\sum y)(\textstyle\sum Vz)-
                  (\textstyle\sum Vy)(\textstyle\sum z)\right)
$$
for selected row and column vectors $y,z$. The bracket vanishes exactly. One power can therefore be removed simultaneously from every selected row and column.

### 3.3. Exact integration

Let $\sigma=(-\delta,g,h)$ and $y\in(0,x)$ be the first scaled representative of a residue class. Its nodes have coordinates $y+jx<b$ for integers $j\ge0$, common below $1$. Since $p$ is odd, the noncommon ones alternate between rows and columns. Within an interval of fixed block data, consecutive representatives flip the starting parity. The two orientations transpose the block and occur equally up to $O(1)$ counts. For the first bound in §3.2 we may therefore average the two unrestricted dimensions, and for the second the sum is unchanged.

In the limiting block the count of signed hits for progression $k$ at the first node is
$$
 n_k=\left\lceil(y+\sigma_k)/x-\theta_k\right\rceil.
$$
Use the oriented sum over $0\le l<n_k+j$ at the $j$-th node. For example, if $n_k=-1$, the first sum subtracts the term $l=-1$. Omit zero-weight progressions. This count follows by cutting the hit lattice at the endpoint $a_k+K_k+t$ and at $a_k$ in the original coordinate. The bounded rounding and endpoint shifts affect only $O(1)$ classes for each prime, since $x\ge x_*>0$ bounds the number of periods. This also covers the deletion and exact ties, including near a change of order of cuts.

[arithmetic.py](arithmetic.py) implements this count. The affine cuts in $y$ are $0,1,b,x\theta_k-\sigma_k$ reduced modulo $x$. Two exchange order only where their difference is an integral multiple of $x$. The program enumerates all these $x$ by taking the integer range of the difference divided by $x$ between $x_*$ and $5$. On each open cell the ordered cuts are affine and each interval of representatives has constant block data. Its length times $r$ counts the classes up to $O(1)$. Thus only finitely many rational matrices occur. All finitely many boundary primes can be charged the default cost.

For $x>2\alpha$ there is at most one noncommon node per class. Compute both kernels exactly. Map $z$ to $(\sum z,\sum Vz)$. A zero image leaves the dimension unchanged for all $\lambda$. A two-dimensional image costs one dimension for all $\lambda$. A line costs one except at its projective slope. Consequently adding the interval lengths for equal slopes to the generic saving tests every candidate.

For $x_*<x<2\alpha$ we can avoid computing larger matrices. Mark each interval where the number of noncommon nodes is odd. There the block is rectangular with one extra row or column. The first bound gives half the sum of the marked lengths after parity averaging. The second gives at least the **longest single** marked length. Indeed choose any nonzero vector in the forced kernel for that interval, then a $\lambda$ preserving it (its image slope, or any $\lambda$ if the image is zero). The same choice works for every copy, even after transposition. We count no further restricted vectors.

In each range the code integrates the maximum of the specified affine lower bounds on the saving divided by $r$, splitting at all pairwise intersections. Call the integrals over $[x_*,5]$ for $i=1,3$ respectively $S_1,S_3$.

By the [prime number theorem for fixed progressions, §2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2), for either unit class mod four the mass $\sum_{p\le t}\log p$ is $t/2+o(t)$ (prime powers of order at least two contribute $o(t)$). Partial summation on the fixed cells, with the $O(1)$ losses costing $O(r)$ in total, gives a common integer multiplier of log size at most $(\Lambda+o(1))r^2$ with
$$
 \Lambda=10 T_0-\tfrac12(S_1+S_3).
$$
Indeed take the least common multiple of the coefficient denominators across all allowed $I$. The same upper costs apply to each, including at bad classes where a uniform $O(1)$ is sufficient. The code also checks the saving per $r$ never exceeds $2T_0$ on the cells, so taking positive parts of costs causes no further term.

### 3.4. Which other rational weights pass?

**Proposition (proved here with a finite certificate).** Fix any of the **first three** rows' rates and trial locations. Let the three weights be proportional to $(1,s,-1-s)$, $s\in\mathbb Q\setminus\{0,-1\}$. Use exactly $D_0$ of [equation (6)](field.md#energy-inequality-and-site-cost) and $\Lambda$ of §3.3, including the small-ratio rule there. The strict inequality $D_0>\Lambda$ holds exactly at these ratios.

| Fixed row | All passing $s$ | Upper bound on $D_0-\Lambda$ outside the list $F$ below |
| --- | --- | --- |
| 1 | $-3,-1/3$ | $-0.07203$ |
| 2 | $-3,-1/3$ | $-0.06845$ |
| 3 | $-4$ | $-0.11805$ |

Scaling all weights by a fixed nonzero rational preserves the dimensions and just rescales finite projective slopes. Clearing this fixed denominator costs $O(r)$ in the log. The field estimate is unchanged with all sites active. So we can normalize the first weight to one. Consider the finite list
$$
 F=\{-5,-4,-3,-7/3,-2,-1,-2/3,-4/9,-1/3,-7/27,0,1/3,1\}.
$$
We verify its sufficiency, without requiring that every member be exceptional. For $x<2\alpha$ the chosen saving uses no weight information. For $x>2\alpha$ the partition into blocks is also independent of $s$. We **upper bound** the saving outside $F$, in the direction that gives a lower bound for this particular $\Lambda$.

* In a singleton class a common node has no kernel unless $E=0$. If $E=0$ the two dimensions are one each. A noncommon singleton has total dimension one. Whenever a kernel is nonzero, the restriction preserves its full dimension exactly at $\lambda=V$. Both $E$ and $V$ are affine in $s$. The code checks that each isolated zero of a common singleton's $E$ and each isolated coincidence between contributing singleton tags $V$ in one cell lies in $F$. Consequently the contributing tags outside $F$ can be grouped by identical affine coefficients.
* For every block with at least two nodes the oriented matrix has full column rank for all rational $s$ outside $F$. To certify this, take a maximal square minor, trying the first rows then the last if necessary. After a common scaling the entries are integer affine polynomials. Interpolating the determinant up to the number of columns gives its exact coefficients. For each of the 209 distinct block types a nonzero minor is found. Divide out all linear factors at the listed ratios, including repetitions, clearing denominators and removing content. Thirteen residual polynomials are constant. Each of the rest has a witness prime $\ell\le97$ where the leading coefficient survives and no residue is a root. A rational root in lowest terms would have denominator dividing the leading coefficient and would reduce to such a root. This rules out all other rational exceptions to the rank assertion.

For these larger blocks the total kernel dimension is thus the number of noncommon nodes, zero or one. Allow every such dimension for **every** $\lambda$, while still requiring a single tag among the singletons. Take the maximum with the unrestricted parity average and integrate as before. This relaxed calculation gives the last column. The eleven members of $F$ with all weights active are tested separately by the original unrelaxed rule. See [weights.py](weights.py) and the intervals in [output.txt](output.txt). They separate each margin from zero and give the middle column.

This settles the weight-only question at these three choices. Other shifts, sharper prime bounds or a different field can change the answer. In particular, a negative entry here is no lower bound for the true denominator of a determinant.

## 4. Verification and dependencies

[replay.py](replay.py) verifies the rational integrals, the [field bounds](field.md) and the strict final inequalities. The [saved output](output.txt) records each component. [finite.py](finite.py) separately interpolates the row-cleared determinants with fraction-free elimination, checks an additional point and removes the gcd. With `--details` it emits each primitive coefficient vector in ascending order with positive leading sign, its multiplier, degree, height, length and dyadic intervals at $\xi$ and $G$. Both intervals use the recorded power of two as denominator. Only the value at $\xi$ enters the rate comparison. Each line in [finite.txt](finite.txt) ends with the SHA-256 of the exact JSON record without its newline. The logs there are numerical summaries only.

For the intervals the script uses Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ with alternating remainders. For $G$ expand $1/(1+x^2)$ in powers of $(1-x^2)/2$ against $-\log x$ on $[0,1]$, giving $G=\sum_{k\ge0}D_k/2^{k+1}$ with tail at most $2^{-K}$ after $K$ terms. Here $C_k,D_k$ integrate $(1-x^2)^k$ against $1,-\log x$ respectively. Integration by parts gives $C_0=D_0=1$, $(2k+1)C_k=2kC_{k-1}$ and $(2k+1)D_k=2kD_{k-1}+C_k$. Integer floors and ceilings enclose the recurrence and interval Horner evaluation.

[primes.py](primes.py) checks the actual undeleted matrices of §1 at odd primes $\sqrt{M_*}<p\le M_*$. Here $T=r+2m$ and $M_*$ is the maximum of $T$ and the absolute reduced numerators of $a_j+k$ at $k=\min(0,K_j),K_j+T-1$ for active classes. Directly enumerating the hits, it checks the congruences modulo $p^2$ entry by entry and both kernel bounds against $2N-v_p(k)$ for the primitive multiplier $k$. The records give $(p,\text{predicted saving},\text{actual saving},\text{negative hit})$. All 394 bounds hold, 377 with equality. At $(r,p)=(12,7),(24,11)$ for the first row with $a=1/4$ a negative hit occurs. Both actual savings exceed the prediction by one. This finite diagnostic shares the kernel projection code with the integral calculation.

The optional `--deletions` check takes $r=12,18$ and all eight choices of row and sign. For each choice it tests the full determinant and every single deletion. All 256 primitive polynomials retain degree $r-|I|$ modulo 65537. Their gcd in each of the sixteen groups is constant in that field, so there is no common complex root within a group. Indeed a primitive common factor over $\mathbb Q$ would survive with its degree intact by Gauss's lemma and the leading coefficients. The same prime tests, now including these deletions, give 3502 equalities among 3646 bounds. These are checks of the finite matrices only. Combine `--deletions --details` for the exact records.

**Credit and status.** [L] is Sean Litsey, *Löwner determinants with moving poles and irrationality measures*, [hexagon:2612.00901v1](https://hexagonmath.org/2612.00901v1), original method and proof strategy, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We adapt §§2–7, including the nonvanishing argument, the two kernel bounds, contour determinant estimate and free-arc argument. The signed hits, sites crossing zero and explicit logarithmic trial above and in [field.md](field.md) require separate justification. The preprint is unreviewed here. No preprint theorem, tabulated curve or formal build is assumed. The external arithmetic input is the classical fixed-modulus prime number theorem as specified above.

The source comparison uses `Litsey-moving.catalan-lines` (statement checked at `fe3b5abcf1024f6a8de7fff023a392ad07505226`). At the #124 revision pinned in §1 the relevant records are `DET-20261211.moving-pole-sixteenth` (conditional), `DET-20261211.moving-pole-content` and `DET-20261211.moving-pole-generic-gap` (finite certificates). The previous package informed the choice of weights and the diagnostics. Its breakpoint and kernel routines were used in a separate exploratory cross-check. This proof and its replays assume no unreviewed repository theorem and import no previous package code. All checks here are by the author, with independent review and admission pending.
