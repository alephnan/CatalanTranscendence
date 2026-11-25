# Conditional mixed multiplicities from the tangent at the Catalan endpoint

Assume temporarily that $G=L(2,\chi_{-4})=\alpha$ is algebraic of exact degree $d$, with primitive minimal polynomial $A\in\mathbb Z[X]$. A single Taylor condition forces total multiplicity $\gg_d s/(\log s)^2$ at $(0,\alpha)$ at every sufficiently large index, and $\gg_d s/\log s$ on a common unbounded sequence of indices. Both assertions concern a family whose log-height rate tends to zero with $s$. The [unconditional mixed-partial estimate](multiplicity.md) concerns a different height regime and requires no hypothesis on $G$.

## Two criteria

Fix $s\ge1$, $1<\lambda<s+1$ and $h>0$. Write
$$
 H_s=\sum_{i=1}^s1/i,\quad
 C_s(\lambda)=2H_s\lambda^2+\lambda\log2,\quad
 \gamma=\log(3+\sqrt8),\quad L=\lambda\gamma-\log4.
$$
Let $\mathcal P_n$ contain all $P\in\mathbb Z[y,X]$ of bidegree at most $(n,s)$, maximum absolute coefficient $\le e^{hn}$, and
$$
 R(u)=P(u-1,f(u))=O(u^{\lfloor\lambda n\rfloor}),\qquad
 f(u)=\sum_{i\ge0}\frac{(-u/(2-u))^i}{(2i+1)^2}
$$
as a germ at zero. If $h>C_s(\lambda)/(s+1-\lambda)$, then for every sufficiently large $n$ this family contains a form with $W(X)=P(0,X)\ne0$. This is the single-condition existence theorem of [PR #46, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md).

**Conditional theorem.** Fix an integer $m\ge1$ with $D=dm\ge2$. Under the algebraic hypothesis, each row in the table forces
$$
 P\in (y,A(X))^{m+1}\subseteq\mathbb Q[y,X],\qquad A^{m+1}\mid W.
 \tag{T1}
$$

| Sufficient strict inequality | Forms and indices covered |
| --- | --- |
| $L>dh[1+2^{40}D(1+\log D)]$ | Every $P\in\mathcal P_n$ at every sufficiently large $n$ |
| $L>2dhD$ | Every $P\in\mathcal P_n$ at each index of one unbounded sequence |

The sequence in the second row can depend on the fixed parameters and $\alpha$. It is common to the entire family and all derivative orders through $m$ at each selected index. An arbitrary unbounded sequence of candidate endpoints need not meet these indices. A bound on its successive index ratios gives the refinement below. The conclusions include primitive normalization of a nonzero $W$.

### The polynomial of the first surviving total order

The conformal estimate in [PR #50, direct matching proof](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md) with just its zeroth Taylor condition gives, for each fixed $0\le j\le m$,
$$
 |[y^j]P(y,f(1+y))|\le\exp((h-L)n+o(n)).
 \tag{T2}
$$
It applies to fixed derivatives by Cauchy's formula on a circle of radius $1/n$ around the disk point above $u=1$. All errors are uniform over $\mathcal P_n$ at fixed $s,m,\lambda,h$. For real $t>0$ one has $f(u)=t^{-1}\int_0^t(\arctan x)/x\,dx$ with $t=\sqrt{u/(2-u)}$. This follows by expanding near zero and continuing along the positive interval up to $u=1$. There $t=t'=1$, so $f(1)=\alpha$ and $f'(1)=\pi/4-\alpha$.

Set $K=\mathbb Q(\alpha)$ and $c_{r,a}=[y^r Z^a]P(y,\alpha+Z)$. Suppose the coefficients of total order below $j$ vanish. The coefficient in (T2) is then $B_j(\pi)$ with
$$
 B_j(T)=\sum_{a=0}^j c_{j-a,a}(T/4-\alpha)^a\in K[T].
$$
At $j=0$ the same identity starts the induction. Only the first $j+1$ coefficient rows of $P$ enter. Each $c_{r,a}$ is an integer linear combination of boundedly many powers of $\alpha$ with coefficients $O_s(e^{hn})$. It follows that one positive integer $q$ depending only on $\alpha,s,m$ makes all $qB_j$ integral over $\mathbb Z$ coefficientwise. At every embedding the coefficients of each $qB_j$ have size $O_{\alpha,s,m}(e^{hn})$.

If $B_j\ne0$, form $N_j(T)=\prod_{\sigma:K\hookrightarrow\mathbb C}\sigma(qB_j)(T)$. This nonzero polynomial has rational algebraic-integer coefficients and degree at most $dj\le D$. There is a common $C\ge1$, independent of $n,P,j$, such that
$$
 H(N_j)\le C e^{dhn},\qquad |N_j(\pi)|\le\exp((dh-L)n+o(n)).
 \tag{T3}
$$
The second bound uses (T2) at the distinguished embedding and coefficient bounds at the other $d-1$ embeddings. We give two incompatible lower bounds for a nonzero $N_j$, with the index quantifiers of the table.

1. Waldschmidt's transcendence measure gives $\log |N(\pi)|>-2^{40}D(\log H+D\log D)(1+\log D)$ for every nonzero integral polynomial of degree at most $D$ and maximum coefficient at most $H\ge16$. Apply this with $H=\max(16,Ce^{dhn})$. After division by $n$, the term $D\log D/n$ tends to zero because $s,d,m$ stay fixed. The first strict inequality contradicts (T3) for all sufficiently large $n$. [M. Waldschmidt, *Transcendence measures for exponentials and logarithms*, J. Austral. Math. Soc. Ser. A 25 (1978), pp. 445 and 452, Corollary 3.2](https://doi.org/10.1017/S1446788700021431)
2. Given $\eta>0$, the Davenport–Schmidt bound $\widehat\omega_D(\pi)\le 2D-1$ supplies arbitrarily large $H$ at which *every* nonzero integral polynomial of degree at most $D$ and height at most $H$ satisfies $|N(\pi)|>H^{-(2D-1+\eta)}$. Here $\pi$ is a transcendental real number and $D\ge2$. Select $\eta$ so $L>dh(2D+\eta)$. At those scales put $n=\lfloor\log(H/C)/(dh)\rfloor$, passing to strictly increasing indices. Then $Ce^{dhn}\le H$ and $\log H=dhn+O(1)$. This contradicts (T3) at all sufficiently large selected indices. All height constants and scales were chosen before picking $P$ or starting the induction on $j$. [H. Davenport and W. M. Schmidt, *Approximation to real numbers by algebraic integers*, Acta Arith. 15 (1969), Theorem 2b](https://doi.org/10.4064/aa-15-4-393-416) · [A. Poëls, *On uniform polynomial approximation*, J. Éc. polytech. Math. 11 (2024), p. 770, definition and equation (1.2)](https://doi.org/10.5802/jep.265)

**Synchronization with a prescribed sequence.** Let $n_k$ be any strictly increasing sequence of positive integers with $\limsup n_{k+1}/n_k\le b<\infty$. If $L>dh[1+b(2D-1)]$, (T1) holds for every form at each index of an unbounded subsequence of *these* $n_k$. At each favorable height $H$ in step 2 choose the largest $k$ with $Ce^{dh n_k}\le H$. Then $k\to\infty$ and $\log H<\log C+dh n_{k+1}\le(b+o(1))dh n_k$. Take $\eta>0$ within the strict margin to contradict (T3) on this subsequence. In the explicit choice below, replacing $m_{\rm seq}$ by $\lfloor(s-1)/(9b d^2H_s)\rfloor$ still gives order $\gg_{d,b}s/\log s$, since $b\ge1$. In particular $b=5$ covers the indices $5^k-1$ and $(5^k-1)/2$ separately. To test an endpoint factor on this information alone, the bounded-ratio sequence must itself consist of the candidate indices.

Thus $B_j=0$. Independence of the polynomial basis $(T/4-\alpha)^a$ over $K$ gives $c_{j-a,a}=0$ for every $a$. Induction through $j=m$ kills all mixed Taylor coefficients of total order at most $m$. Writing $P=\sum_r y^r P_r(X)$, this means $A^{m+1-r}\mid P_r$ for $0\le r\le m$ by separability and minimality of $A$. These row divisibilities give (T1). Gauss's lemma applies to the primitive integer polynomial $A$. The tangent reduction and ideal argument originate in [PR #46, Theorem 2](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/multiplicity.md), which used Mahler's degree-dependent bound.

## Explicit parameters and their limits

Take $\lambda=2$, $s\ge2$ and $h=9H_s/(s-1)$. Then $8H_s+2\log2<9H_s$, and $L=2\gamma-\log4>2$. For each fixed $d$ and sufficiently large fixed $s$, both criteria have nonzero endpoints in their respective index ranges, with
$$
 m_{\rm all}=\left\lfloor\frac{s-1}{18\cdot2^{40}d^2H_s(1+\log s)}\right\rfloor,
 \qquad
 m_{\rm seq}=\left\lfloor\frac{s-1}{9d^2 H_s}\right\rfloor .
$$
Indeed $dm_{\rm all}\le s$, so the term $dh\,2^{40}dm_{\rm all}(1+\log(dm_{\rm all}))\le1/2$ while $dh\to0$. The second inequality follows from $2d^2h m_{\rm seq}\le2$. Since $H_s\sim\log s$, these explicit integers have the two orders stated above. The limit is first $n\to\infty$ at fixed $s$, then $s\to\infty$.

Here are finite choices with $d=2$. Their inequalities are checked by the [rational replay](tangent_check.py), with [recorded output](tangent-output.txt). The rows certify hypotheses for asymptotic conclusions. They do not give specific endpoint polynomials or effective indices.

| $s$ | $\lambda$ | $h$ | Index range | Forced divisor of every endpoint under the hypothesis |
| ---: | ---: | ---: | --- | --- |
| $171$ | $8/5$ | $1787/10000$ | Common unbounded sequence | $A^2$ |
| $387$ | $8/5$ | $179/2000$ | Common unbounded sequence | $A^3$ |
| $2^{64}$ | $2$ | $9(1+64\cdot7/10)/(2^{64}-1)$ | Every sufficiently large index | $A^{1025}$ |

Finally, these criteria and the available short-form count alone do not reach terminal order. For $m\ge1$ each criterion implies $2d^2hm<L$. The existence bound at $\lambda>1$ gives $h>2H_s\lambda^2/s$. Completing the square in $1/\lambda$ gives
$$
 dm<\frac{s}{4dH_s}\frac{L}{\lambda^2}
 \le \frac{s}{4dH_s}\frac{\gamma^2}{4\log4}<\frac{s}{4dH_s}.
$$
For fixed $d$ and large $s$, this falls below the terminal $m=\lfloor s/d\rfloor$ after dividing by $d$. Even the [PR #46 prefix-rank bound](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/obstruction.md) $\liminf\dim V_n\ge s+1-\lambda-C_s(\lambda)/h$ for the span of short endpoints cannot conflict with the forced codimension $d(m+1)$ using these inequalities: $d(m+1)h\le2dmh<L/d<C_s(\lambda)$. Actual global division by $A(X)$, when available, preserves origin contact because $f(0)=1$ and $A(1)\ne0$ (the alternating series gives $0<G<1$). At fixed $s,A$ it costs at most a fixed multiplicative height factor, by division in $X$ separately in each coefficient row. If $n\le m$, the row divisibilities in (T1) would provide a global factor $A^{m+1-n}$. Both results here take $n\to\infty$ with the parameters fixed, so eventually $n>m$. In this range $A(X)^{m+1}+y^{m+1}$ illustrates why (T1) alone gives no global division, even though its endpoint has the required power. A squarefree endpoint on the relevant indices, suitable gcd control there, or a new height or rank estimate is still needed.
