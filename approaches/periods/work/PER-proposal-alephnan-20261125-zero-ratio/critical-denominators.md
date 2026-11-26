# The optimal denominator on both sides of the critical exponent

Consider the full rational interpolation, for **every** sufficiently large positive integer $n$. Write $w_n=r_{n+1}-r_n>0$, $m_n=(r_n+r_{n+1})/2$, $K=2^k$, $Q=\sqrt{K/w_n}$ and $B=\max(K,Q)$. The signed real asymptotic in [Proposition 1](real.md) gives $G-m_n\asymp w_n\asymp 2^{-n}n^{-3/2}$. Let $b_{n,k}$ be the least positive denominator of a reduced rational $s\in[r_n,r_{n+1}]$ with $v_2(s-1)=k$, as in [the exact minimization](prescribed.md). The exact valuation makes the reduced numerator and denominator odd for $k\ge1$.

**Theorem 4.** If real $G$ is algebraic, then uniformly over all integers $k\ge1$,
\[
              \frac{\log b_{n,k}}{\log B}\longrightarrow1 .
\]
Consequently a fixed-power deviation in **either** direction on an unbounded sequence proves transcendence of the real $G$. In particular an unusually **large** least denominator gives a sufficient test. The data defining the interval and its least denominator are rational.

**Unconditionally**, for a fixed nondecreasing schedule $k=k_n\ge1$ with bounded successive increments and $2^{k_n}w_n=O(1)$:

1. There are infinitely many indices with $b_{n,k_n}\asymp Q$. At these indices the optimal rational yields a two-place product bounded both above and away from zero. This includes $k_n=\max(1,\lfloor\theta n\rfloor)$ for every $0\le\theta\le1$.
2. For each fixed $\epsilon>0$, the indices with $Q^{1-\epsilon}\le b_{n,k_n}\le Q^{1+\epsilon}$ have positive lower natural and logarithmic density. On each of the preceding linear schedules, every sufficiently large $[n,Kn]$ with fixed $K>270$ contains one of the indices in part 1 (here $K$ denotes the interval ratio only).
3. For all $n,k$ one has $b_{n,k}\ll 2^k w_n^{-1+1/270}$. The exponent uses the published real bound of Litsey v7, Theorem 1.1. [Primary source](https://hexagonmath.org/pdf/2610.00187v7)

## Odd cosets and an effective finite implication

Use the determinant-one planar lattice consisting of
\[
 (U,V)=\left(\frac qQ,\ Q\left(a-\frac{(1-m_n)q}{K}\right)\right),
       \qquad (q,a)\in\mathbb Z^2 .
\]
The sup-norm successive minima $\lambda_1,\lambda_2$ obey $\lambda_1\lambda_2\le1$ by Minkowski's second theorem for the square. The coset $q,a$ odd has covering radius at most $2\lambda_2$: choose a point in the coset and round along twice each of two independent lattice vectors of norm at most $\lambda_2$. They span the real plane even if their integral span has finite index.

For $q>0$, $s=1-Ka/q$ lies in the required interval exactly when $|V|\le U/2$. Round around $(8\lambda_2,0)$ in the odd coset. The resulting point is in this cone and has $q\le10 Q\lambda_2$. Since $a,q$ are odd, dividing their common factor leaves the exact same dyadic precision $k$. Thus
\[
 b_{n,k}\le10Q\lambda_2\le 10Q/\lambda_1.                         \tag{1}
\]
Conversely the optimal odd primitive pair in the interval is a lattice vector of norm exactly $b_{n,k}/Q$, so $b_{n,k}\ge Q\lambda_1$. All the covolumes, cone tests and squared scale factors in this construction are given by rational data.

For a shortest vector put $p=q-Ka$, $\lambda=\lambda_1$. Then
\[
 |q|\le Q\lambda,\quad |qG-p|\le C K\lambda/Q,\quad
 \big|q(qG-p)\big|_\infty\,\big|q(q-p)\big|_2\le C\lambda^2.       \tag{2}
\]
Here the signed real error $|G-m_n|\ll w_n=K/Q^2$ accounts for the absolute constant $C$. Formula (1) is a finite converse: if the optimum is much larger than $Q$, a nonzero homogeneous vector has product at most $100C (Q/b_{n,k})^2$. The argument also controls when that vector can lie on a fixed rational line.

## Conditional sharpness at every index and precision

First take $K w_n\le C_0$ for any fixed $C_0$. If along some sequence $\lambda\le Q^{-\epsilon}$ then the ordinary height of $(p,q)$ is $O(Q)$ by (2). Apply the two-place subspace theorem under algebraicity of $G$ to the real independent forms $qG-p,q$ and the dyadic independent forms $q-p,q$. By (2) the resulting vectors are in finitely many rational lines, after permitting a smaller fixed exponent and discarding finitely many. Dividing nonprimitive vectors by their common divisor decreases the product by the square of its odd part; bounded primitive heights already give finitely many lines. [Subspace theorem with several valuations, Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

The line $q=0$ has norm at least $Q$. The line $p=q$ has norm at least $(1-m_n)/\sqrt{K w_n}\gg_{C_0}1$. On any other fixed line $p/q=x\in\mathbb Q$ one has $|q|\ge K/|1-x|$ since $a\ne0$ is integral. For large $n$ one has $|m_n-x|\gg_x1$ by irrationality of $G$. Hence $|V|=Q\,|q|\,|m_n-x|/K\gg_x Q$. These contradictions show $\lambda_1\ge Q^{-o(1)}$ uniformly in this range. The two bounds surrounding (1) give $b_{n,k}=Q^{1+o(1)}$, where $B\asymp_{C_0}Q$.

For $K w_n$ above a sufficiently large fixed constant, the interval $[K/(1-r_n),K/(1-r_{n+1})]$ has length $K w_n/((1-r_n)(1-r_{n+1}))>2$. Take an odd $q$ in it and $a=1$. The necessary bound $q\gg K$ for any admissible pair follows from $K\mid p-q\ne0$. Thus $b_{n,k}\asymp K=B$ in this range. Together these estimates prove Theorem 4 for arbitrary $k$.

For the unconditional upper bound in part 3, use $|qG-p|\gg |q|^{-269}$ for $q\ne0$ in (2). This follows from Litsey's strict bound, extending its constant over the finitely many small positive denominators by irrationality. It gives $\lambda_1^{270}\gg Q^{-268}/K$. The $q=0$ line has $\lambda\ge Q$ and obeys the same lower bound. Equation (1) now gives $b_{n,k}\ll Q^{2-2/270}K^{1/270}=K w_n^{-1+1/270}$ for all $n,k$.

## Unconditional sharp subsequences

For the recurrence of good indices use the same lattices with the fixed real center $G$ in place of $m_n$. The change is a shear $(U,V)\mapsto (U,V+d_nU)$ where $d_n=(G-m_n)/w_n$ is bounded uniformly. Hence their first minima differ by at most a fixed multiplicative factor, and (1) and its reverse remain valid with uniform constants. Write $\nu_n$ for the new first minimum, $K_n=2^{k_n}$ and $Q_n=\sqrt{K_n/w_n}$.

Choose a fixed small $c>0$. If $\nu_n,\nu_{n+1}<c$, two shortest vectors in the physical integer coordinates $(q,p)$ have determinant divisible by $K_n$ because $K_n\mid K_{n+1}$ and $p\equiv q\bmod K_n$. The determinant has absolute value at most
\[
 c^2 \left(Q_n K_{n+1}/Q_{n+1}+Q_{n+1}K_n/Q_n\right)\ll c^2 K_n.
\]
Here the consecutive $K$ and $w$ ratios have fixed upper and lower bounds. Taking $c$ sufficiently small forces the vectors to be collinear. Multiple shortest vectors at the same small index also lie on one line by the same calculation. An infinite run with $\nu_n<c$ would consequently stay on one rational line. The three line exclusions above apply to the fixed-center lattice unconditionally and rule this out, giving infinitely many indices with $c\le\nu_n\ll1$. At each such index the optimum has size comparable to $Q_n$. The two-place product for its primitive fraction equals $b_{n,k}^2 |s-G|/K$, which is then bounded above and below by positive constants.

Here is a bound on runs between these indices. If the same line persists on a block from $n$ to $t$, take its primitive integral direction $(u,v)$ at $n$. Its height $H=\max(|u|,|v|)$ is $O(Q_n)$, by the bound on a shortest physical vector and $K_n w_n=O(1)$. The lines $u=0$ and $u=v$ were excluded by the choice of $c$. Any nonzero multiple $d(u,v)$ at $t$ has $|d|\ge K_t/|v-u|$ because $K_t\mid d(v-u)$. Therefore at $t$ its scaled real error is at least
\[
 Q_t |Gu-v|/|v-u|\gg Q_t H^{-270}.
\]
This proves $Q_t\ll Q_n^{270}$ on each such run. For a linear schedule $\log Q_n=((1+\theta)n/2+O(\log n))\log2$, giving the ratio bound in part 2. For every schedule in the theorem, $2^{n/2}\ll Q_n\ll 2^{n+O(\log n)}$ by the bound on $K_n w_n$. Any fixed interval ratio greater than 540 therefore suffices.

Finally, for $t\ge n$ a physical vector available at $t$ is also available at $n$. Its $n$-norm is at most its $t$-norm times $\max(Q_t/Q_n,(K_t/K_n)(Q_n/Q_t))$. Bounded consecutive ratios place this factor below $C_1^{t-n}$ for a fixed $C_1>1$. Each index with $\nu_n\ge c$ therefore yields a whole forward interval $[n,(1+\delta)n]$ on which $\nu_t\ge Q_t^{-\epsilon/2}$ for all large $n$ if $\delta>0$ is chosen sufficiently small. Using (1) and its reverse, and absorbing fixed factors in the exponent, gives the requested two-sided estimate throughout each interval. The bounded multiplicative gaps between starting indices now give positive lower natural density: for every large $X$, an available start between $X/(K'(1+\delta))$ and $X/(1+\delta)$ contributes a positive fixed fraction of $X$ positions up to $X$, with any valid fixed gap ratio $K'$. Positive lower logarithmic density follows from partial summation. This proves all unconditional assertions.

## Signed depths and the size of an exceptional real approximation

The conditional statement also has a signed-depth version. At depth $k=0$, use the same proof with $K=1$, $q,a$ odd and $p=q-a$ even. If $k=-h<0$, a reduced candidate has $q=2^h b$ with $b,p$ odd. Put $K=2^h$, $Q=\sqrt{K/w_n}$ and use the lattice $(q/Q,(p-m_n q)Q/K)$ on $q\in K\mathbb Z$, $p\in\mathbb Z$. The admissible coset has $q/K,p$ odd. It has the same covering and cone inequalities. Use the independent dyadic forms $p,q$. On a nonvertical fixed line $|q|\ge K$, hence the second coordinate grows as $Q$; on the vertical line the first nonzero error costs $Q/K$, bounded below when $Kw_n=O(1)$. For $K w_n$ large take $q=K$ and an odd $p$ in the interval $K[r_n,r_{n+1}]$. This proves the same conditional uniform formula with $2^{|k|}$ for every signed integer $k$. The unconditional recurrence above was asserted for nondecreasing nonnegative depths.

For the nonnegative construction an anomaly can sometimes give information about ordinary real rational approximations as well. Suppose, for some $0<\delta<1$, that $b_{n,k}$ is below $Q^{1-\delta}$ or above $Q^{1+\delta}$ for unbounded $n$ in the bounded $K w_n$ regime. Write $\rho=\limsup\log K/\log Q$ on this sequence. In either case (1) and the optimum's own lattice vector produce an integral vector of normalized size $O(Q^{-\delta})$. By (2) its $|q|$ is $O(Q^{1-\delta})$ and $|qG-p|\le Q^{\rho-1-\delta+o(1)}$. If $\rho<2\delta$, the errors force unbounded reduced denominators (a bounded primitive slope would violate the line exclusions); $q=0$ is impossible. Thus the ordinary irrationality exponent satisfies
\[
 \mu(G)\ge\frac{2-\rho}{1-\delta}>2 .
\]
In particular at $k=o(n)$ this would give $\mu(G)\ge2/(1-\delta)$. There is no assertion of such fixed-power anomalies for the actual constant. The geometry in Theorem 4 applies more generally to shrinking rational intervals at distance comparable to their width from an irrational target. Here the construction supplies the intervals from the ordinary Catalan cutoffs and Litsey's estimate supplies the unconditional recurrence bound.
