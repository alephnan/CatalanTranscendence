# How a denominator exception persists across intervals and depths

Use the intervals, heights and positive depths of [Theorem 5](mixed-exponent.md). For $0\le\rho\le1$ put $k_n(\rho)=\max(1,\lfloor\rho n\rfloor)$. Let $d(\rho)$ be the limsup of $\log^+(b_{n,k_n}/B_{n,k_n})/\log B_{n,k_n}$ on this single schedule. Here $B_{n,k_n}=Q_{n,k_n}$ eventually, including at $\rho=1$.

**Theorem 6 (proved here).** The function $(1+\rho)d(\rho)$ is 1-Lipschitz on $[0,1]$, and

$$
 \Delta_+=\max_{0\le\rho\le1}d(\rho)
          =\sup_{\rho\in(0,1)\cap\mathbb Q}d(\rho).
$$

On any one of these schedules, suppose either ratio $b/Q,Q/b$ exceeds $Q^\delta$ infinitely often for some $0<\delta<1$. For each $0<\delta'<\delta$ and $1<c<(1+\delta)/(1+\delta')$, each sufficiently large such $n$ has

$$
 b_{t,k_t(\rho)}\ge Q_{t,k_t(\rho)}^{1+\delta'}
 \qquad(n\le t\le cn)
$$

with at most two indices omitted. The upper natural density of these large minima is at least $(\delta-\delta')/(1+\delta)$. In particular a fixed-power exception anywhere at arbitrarily large indices is equivalent to fixed-power large minima throughout arbitrarily long consecutive blocks on some fixed rational slope in $(0,1)$. The lengths of these blocks can be taken proportional to their starting indices. Theorem 4 also gives a positive lower density of near-critical indices at each fixed tolerance on each such slope. [Theorem 4, unconditional recurrence](critical-denominators.md)

### Separation at two intervals

For a direct finite example of the mechanism, take the minimizing fractions of two disjoint intervals $I_n$ and $I_{n+2}$ at a common depth $k$. The determinant of their numerator-denominator pairs is a nonzero multiple of $2K$. Indeed it equals $K$ times the difference of two odd products. Their distance is at most $r_{n+3}-r_n$. Hence

$$
 b_{n,k}\,b_{n+2,k}\ \ge\ \frac{2K}{r_{n+3}-r_n}.
$$

The one-interval skip avoids the common endpoint of adjacent closed intervals.

### A single rational direction controls all later intervals

Assume $K w_n\le1$ and either $b/Q$ or $Q/b$ is at least $Q^\delta$. Use the centered homogeneous vector $(q,D)$ of (2) in Theorem 5, with $\lambda\ll Q^{-\delta}$, and set $z=1-D/q$. For every $t\ge n$, every positive depth $\ell$, and every admissible $s=1-D'/q'\in I_t$ distinct from $z$, one has

$$
 2^{\min(k,\ell)}
 \le |Dq'-qD'|
 \le q'\bigl(|D-(1-G)q|+|q|\,|G-s|\bigr)
 \ll q'K\lambda/Q.
$$

The last inequality uses $|G-s|\le G-r_n\ll w_n$ on the entire forward tail. Consequently

$$
 b_{t,\ell}\gg Q^{1+\delta}\,2^{-(k-\ell)_+}
 \quad\text{whenever }z\notin I_t. \tag{4}
$$

The increasing intervals have disjoint interiors, so at most two $t$ can contain $z$, even as $\ell$ varies. Formula (4) uses no parity, sign or coprimality condition on the homogeneous vector.

### Arbitrary precision sequences and fixed rational slopes

Take any sequence with $n\to\infty$ and $\max(b/B,B/b)\ge B^\delta$. By (1) of Theorem 5 it eventually lies in $Kw_n<1$ and satisfies

$$
 k\log 2\le\frac{1-\delta}{1+\delta}\log(1/w_n)+O(1).
$$

Pass to a subsequence with $k/n\to\rho\in[0,1)$. For any $\sigma\in[0,1]$ choose $t$ from $\{n,n+1,n+2\}$ with $z\notin I_t$. Then $\ell=k_t(\sigma)$ satisfies $\ell=\sigma n+O(1)$. We have $\log_2 Q=(1+\rho)n/2+o(n)$ at the original index and $\log_2 Q_{t,\ell}=(1+\sigma)n/2+o(n)$. Dividing (4) by $Q_{t,\ell}$ and taking logarithms gives

$$
 (1+\sigma)d(\sigma)\ \ge\ (1+\rho)\delta-|\rho-\sigma|. \tag{5}
$$

Equation (5) applies in particular to anomalies from an original fixed ray $\rho$. Let $\delta$ increase to $d(\rho)$ when this is positive. When it is zero the corresponding one-sided inequality is immediate. Exchanging $\rho,\sigma$ proves the Lipschitz estimate, including at both endpoints. Taking $\sigma=\rho$ in (5) for arbitrary original sequences proves that $\sup_\rho d(\rho)$ reaches $\Delta_+$ in the limit. Continuity gives the maximum on $[0,1]$ and the same supremum on the dense open-interval rational slopes.

On a fixed ray the depths are nondecreasing. For $t\ge n$ the dyadic factor in (4) is one. Moreover $\log_2 Q_{t,k_t}=(1+\rho)t/2+O(\log t)$. If $t\le cn$ with the stated $c$, (4) yields the claimed strict exponent margin throughout the block, apart from the two possible indices. Up to $\lfloor cn\rfloor$ this contributes a fraction at least $(c-1)/c-o(1)$. Taking $c$ up to its endpoint gives the upper-density bound. Removing at most two indices from each such block leaves a consecutive interval of length proportional to $n$.

### The two endpoint slopes

The envelope (1) of Theorem 5 gives $d(1)=0$. At any fixed positive depth $k$, the upper-deviation exponent is exactly

$$
 1-\frac{2}{\mu(G)} ,
$$

where $\mu$ is the ordinary real irrationality exponent and $2/\infty=0$. In particular this is $d(0)$. Indeed (2) of Theorem 5 gives $|q|\ll Q^{1-\delta}$ and $|qG-p|\ll_k Q^{-1-\delta}$ for $p=q-D$. Irrationality forces unbounded reduced denominators. These inequalities imply $\mu(G)\ge2/(1-\delta)$. Conversely take reduced $p/u$ with $e=|G-p/u|\le u^{-\mu'}$ for infinitely many $u$, where $2<\mu'<\mu(G)$. Select $I_n$ with $w_n\asymp e$ and $p/u>r_{n+1}$ by the choice in (3) of Theorem 5. Every rational in $I_n$ has denominator $\gg1/(ue)$ by ordinary separation from $p/u$. As $Q\asymp_k e^{-1/2}$ this gives an upper deviation of exponent at least $1-2/\mu'$ in the limit. The case $\mu=2$ follows from the forward inequality. This describes what a fixed-depth proof would have to establish about the ordinary irrationality exponent of $G$.

### Exact Catalan certificates

With $Q=\sqrt{2^k/w_n}$, these bounds use the original rational endpoints, every positive odd denominator, and exact depth $k$. The finite results cover the following indices.

| $n$ | $k$ | Certified comparison |
| --- | --- | --- |
| 224 | 193 | $34\le b/Q<35$ |
| 1442 | 14 | $445\le Q/b<446$ |
| 1443 | 14 | $802\le b/Q<803$ |
| 1432 through 1454, excluding 1442 | 14 | $b>10Q$ at all 22 indices |

The same integer $D$ gives the two consecutive extrema at 1442 and 1443. It minimizes $W$ among all $1\le D\le2^{1024}$. Its odd part, the exact minimizing denominators, the primitive linear forms and their signed rational enclosures are in the [frozen output](mixed-exponent-output.txt). The minimum lies strictly between $6.473796\times10^{-6}$ and $6.473797\times10^{-6}$. Exactly **403** integers in the entire range satisfy $W(D)<D^{-1/16}$. The largest is $3897\cdot2^{193}$ and gives the example at $n=224$. The exponent $1/16$ is a finite test choice. These examples leave the existence of a positive asymptotic exponent open.

**Completeness of the integer search.** ENC-0001 at 2160 terms encloses the irrational $\theta$ strictly between two consecutive multiples of $1/S$, with $S=2^{2128}$. In each layer $D=2^j a$, $a$ odd, the Euclidean algorithm on both interval endpoints certifies all continued-fraction denominators of $2^j\theta$ through $2^{1024-j}$. At a first discrepancy the algorithm can stop if the smaller possible next denominator already exceeds this limit. The nearest-integer norm is 1-Lipschitz, so evaluating $W(D)$ at the lower dyadic endpoint gives absolute error at most $aD/S\le2^{-80}$.

An attained global minimum below $1/2$ has a primitive nearest pair $(q,a)$, since a common odd divisor $g>1$ would reduce $W$ by $g^2$. Legendre's criterion in Theorem 5 makes $a$ one of the certified denominators. The 205,371 distinct candidates give disjoint error bounds for the lowest two candidate scores at each reported height cap. This proves uniqueness of the true minimum at each cap. Direct enumeration through $2^{16}$ checks three of those minima.

For the fixed-power count the global lower bound $W>2^{-18}$ excludes all $D\ge2^{288}$ in the certified range. Integers up to $2^{16}$ are tested directly. Above that point a success, or equality at the threshold, would have $W<1/2$. If $D=gD_0$ arises by reducing the nearest pair by its odd gcd $g$, then

$$
 D W(D)^{16}=g^{33}D_0 W(D_0)^{16}.
$$

Enumerate the primitive convergent directions up to $2^{288}$ and the odd multipliers up to the first certified failure of this increasing right-hand side. When a proposed $gD_0>2^{16}$ passes, the implied nearest-integer error is below $1/2$ and the scaled primitive numerator is indeed nearest. The code checks all comparisons strictly by outward rational bounds and checks the resulting set separately by direct enumeration on $(2^{16},2^{18}]$. [Exact replay](mixed_exponent_replay.py) · [ENC-0001](../../../enclosures/README.md)

**Completeness of the interval search.** For a direction $(D,q)$ with $D=Ka$, $a$ odd and $\gcd(a,q)=1$, put $z=1-D/q$. If $z$ lies outside $I_n$, every admissible denominator $q'$ has $q'|qs-(q-D)|=K|a q'-q a'|$. The absolute determinant on the right, after removing $K$, is at least $m=2$ for odd $q$ and $m=1$ for even $q$. Its next possible magnitude is $m+2$. The sign of $s-z$ fixes the sign of the determinant. For signed magnitude $h=\pm m$, the odd numerator condition gives $q'\equiv a^{-1}(h+q)\pmod{2q}$. Taking the first such denominator compatible with the far endpoint gives a candidate. The code checks the near endpoint and the lower bound for magnitude $m+2$. It then counts admissible pairs up to $q'-1$ and $q'$ by exact Euclidean floor sums at both endpoints. Counts at both heights also certify the small denominator at $n=1442$. For the 22-index bound it suffices to use the nonzero determinant and the far endpoint. [Floor sums and endpoint conventions](prescribed.md)

Run the following from the repository root.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261125-zero-ratio/mixed_exponent_replay.py --check
~~~
