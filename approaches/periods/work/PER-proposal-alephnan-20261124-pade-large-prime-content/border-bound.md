# A bound for the large-prime part of the primitive leading coefficient

Put $F(z)=\sum_{k\ge0} f_k z^k$, $f_k=(-1)^k/(2k+1)^2$, $s_k=[z^k]F^2$, and $G=F(1)$. Fix $n\ge1$. The rational type-I problem is to find three polynomials of degrees at most $n$ such that
$$ A+BF+CF^2=O(z^{3n+2}). $$
Use the **unscaled** rational bordered determinants $D_A,D_B,D_C$ at $z=1$ in [the predecessor's equation (2)](../PER-proposal-alephnan-20261122-beta-grh/prime-factors.md). We work at indices where $D_C\ne0$. This says the kernel is one-dimensional and its specialization has nonzero quadratic term; it is not assumed for every index. Let $P_n(X)=a_n+b_nX+c_nX^2$ be the integer specialization after clearing denominators and removing *all three coefficients' common content*, with $c_n>0$. Write
$$ R_n=\prod_{p>6n+3}p^{v_p(c_n)}. $$

**Theorem (proved here).** Set $m=2n+1$, $W=3n^2+n$, $K=20+80n^2$, $\lambda=\lceil\log_2(3n+1)\rceil$, and $E=\max(0,2W-(3n+1)\lambda-n)$. Let $d_t$ be the lcm of the positive odd integers at most $t$ and put
$$ V_n=\prod_{r=n+1}^{3n+1} d_{2r+1}^{\,2}\prod_{j=0}^{n-1}d_{3n+2-j}^{\,2}. $$
For every such index,
$$ R_n\ \le\ \frac{V_n(\sqrt m\,K)^m}{2^E4^W}. \tag{1} $$
In particular, with natural logs,
$$ \log R_n\le(21-12\log 2+o(1))\,n^2. \tag{2} $$
The constant is about $12.6822$. This is an upper bound, not a growth law, a full-height estimate, or an obstruction to all subsequences.

## 1. One square border and the correct normalization

Write $C(z)=c+(1-z)Q(z)$ uniquely with $\deg Q<n$. Here $c=C(1)$. After eliminating $A$ with the first $n+1$ Taylor equations, the remaining equations are $H y=-ch$, where $y=(B_0,\ldots,B_n,Q_0,\ldots,Q_{n-1})$ and, for $n+1\le r\le3n+1$,
$$
 H_{r,B_j}=f_{r-j},\qquad H_{r,Q_j}=s_{r-j}-s_{r-j-1},\qquad h_r=s_r. \tag{3}
$$
The coordinate change on $C$ is unimodular over $\mathbb Z$: its inverse uses evaluation at 1 and partial sums. Appending the row $C(1)$ and expanding gives $\det H=\pm D_C$. Thus (3) is the *original* border, not a neighboring approximant.

For $c=1$ write the two remaining evaluations as $(\alpha,\beta)=(A(1),B(1))$. The primitive leading coefficient is exactly
$$ c_n=\operatorname{lcm}(\operatorname{den}\alpha,\operatorname{den}\beta). \tag{4} $$
Indeed this is the least positive integer clearing both rational numbers, so the resulting triple has gcd one. At every $p>6n+3$ the Taylor entries and all three borders are $p$-integral; hence
$$ v_p(c_n)=v_p(D_C)-\min_{i=A,B,C}v_p(D_i)\le v_p(\det H), \tag{5} $$
where $v_p(0)=+\infty$. In particular $R_n$ divides the part of $|\operatorname{num}\det H|$ supported on these primes. This *divisibility*, not equality in general, is what the bound uses. See the [local cancellation test](local-test.md) for the distinction.

For any $s_k$ a denominator before summation is $(ab)^2$ where $a=2i+1,\ b=2(k-i)+1$. The larger of $a,b$ is at most $2k+1$, the smaller at most $k+1$. Multiply row $r$ of $H$ by $d_{2r+1}^2$ and each $Q_j$ column by $d_{3n+2-j}^2$. The $B$ entries are now integral. Both summands $s_{r-j},s_{r-j-1}$ in the $Q$ column are integral after these scalings, since $r-j+1\le3n+2-j$. Therefore $V_n\det H$ is an integer; $V_n$ is odd and every prime in it is at most $6n+3$.

## 2. The real size of the border: two compact-interval functionals

Set $u_k=(2k+1)^{-2}$ and $v_k=\sum_{i=0}^k u_i u_{k-i}$. Reverse the ordering within each of the two column blocks of (3) and absorb row and column signs. With $k=r-(n+1)=0,\ldots,2n$, the entries are
$$ u_{1+k+j}\ (0\le j\le n),\qquad
 v_{1+k+j}+v_{2+k+j}\ (0\le j<n). \tag{6} $$
There is a probability measure $\mu$ on $[0,1]$ with $u_i=\int x^i\,d\mu$: push the density $(-\log t)\,dt$ on $(0,1)$ through $x=t^2$. For independent $X,Y$ of law $\mu$ and uniform $\theta\in[0,1]$ independent of them, let $\nu$ be the law of $\theta X+(1-\theta)Y$. Direct integration of a power in $\theta$, also when $X=Y$, gives
$$ v_i=(i+1)\int x^i\,d\nu. $$
Thus $v_i=\Lambda(x^i)$ for the polynomial functional $\Lambda(g)=\int(g+xg')\,d\nu$. Treating $v_i$ as moments of $\nu$ without that derivative would not give (6).

Take the monic shifted Chebyshev polynomials $T_0^*=1$ and $T_j^*(x)=2^{1-2j}T_j(2x-1)$ for $j\ge1$. On $[0,1]$ they satisfy $\|T_j^*\|_\infty\le2\,4^{-j}$ and $\|(T_j^*)'\|_\infty\le4j^2\,4^{-j}$: use $T_j(\cos t)=\cos(jt)$ and $|\sin(jt)|\le j|\sin t|$, including endpoints by continuity. Change the row monomials and each column block separately to this monic basis. Each change has determinant one. The entries become
$$ \int x T_k^*T_j^*\,d\mu,\qquad \Lambda\big(x(1+x)T_k^*T_j^*\big). $$
The first has magnitude at most $4\,4^{-(k+j)}$. The second is at most $(20+16(k^2+j^2))4^{-(k+j)}$ by the product rule, $|x(1+x)|\le2$ and $|1+2x|\le3$. Since $k\le2n,j\le n$, both are bounded by $K4^{-(k+j)}$. Factor $4^{-k}$ from row $k$ and $4^{-j}$ from each respective column. Their exponent sum is
$$ \sum_{k=0}^{2n}k+\sum_{j=0}^{n}j+\sum_{j=0}^{n-1}j=W. $$
Hadamard's row-norm inequality now gives $|\det H|\le(\sqrt m K)^m4^{-W}$. This estimates an arithmetic border, **not** the real Padé remainder at $G$.

## 3. A removable power of two

Use $\Delta b_k=b_{k+1}-b_k$. For $g_i=\Delta^i u_0$,
$$ v_2(g_i)\ge i+v_2(i!). \tag{7} $$
Indeed $(1+2x)^{-2}\equiv\sum_{t=0}^{M-1}(-2)^t(t+1)x^t\pmod{2^M}$ for nonnegative integral $x$. The $i$th difference of $x^t$ at zero vanishes for $t<i$ and is divisible by $i!$ otherwise (it counts surjections onto $i$ labeled points). Taking $M$ arbitrarily large gives (7); $i=0$ is immediate. Newton's finite binomial expansion gives $u_k=\sum_i g_i\binom{k}{i}$. The same difference estimate holds for $\Delta^l u_k$ at every $k\ge0$: the remaining terms have $i\ge l$ and integer binomial coefficients.

For the convolution, summing the two Newton expansions and using Vandermonde gives
$$ v_k=\sum_{i,j\ge0}g_i g_j\binom{k+1}{i+j+1}. \tag{8} $$
In $\Delta^l v_k$ the bottom index becomes $i+j+1-l$; terms with negative bottom index vanish. All sums at each fixed $k,l$ are finite. For $t\ge0$ let
$$ w(t)=\min_{i+j=t}\{i+v_2(i!)+j+v_2(j!)\}. $$
Removing one positive summand index shows $w(t+1)\ge w(t)+1$. Consequently $v_2(\Delta^l v_k)\ge w(l-1)$ for $l\ge1$. Since $v_k+v_{k+1}=2v_k+\Delta v_k$, also
$$ v_2(\Delta^l(v_k+v_{k+1}))\ge1+w(l-1)\quad(l\ge1). \tag{9} $$

Take successive forward differences in the row index and *separately in each block's column index* of (6). These are unit triangular integer operations: the new $(k,j)$ entry is its sequence's $(k+j)$th forward difference at index one. If $l=k+j\le3n$, each binary digit sum appearing for an index $\le l$ is at most $\lambda$. The identity $v_2(t!)=t-s_2(t)$ follows by summing $\lfloor t/2^i\rfloor$. Therefore each first-block entry has valuation at least $2l-\lambda$, each second-block entry at least $2l-1-2\lambda$ by (9). For $l=0$ the latter weaker inequality holds by integrality. Every determinant product uses all rows, all $n+1$ first-block columns and all $n$ second-block columns. Its valuation is at least $2W-(3n+1)\lambda-n$. Since all denominators are odd, this proves $v_2(\det H)\ge E$. It does **not** assert $2^E\mid c_n$.

Putting the three parts together, $R_n$ and $2^E$ are coprime divisors of $|V_n\det H|$; the real bound proves (1). Finally $\log d_t=t+o(t)$ by the unconditional prime number theorem in Chebyshev's form: $\log d_t=\psi(t)-\lfloor\log_2 t\rfloor\log2$. See [NIST DLMF 25.16.1](https://dlmf.nist.gov/25.16.E1) and [25.16.3](https://dlmf.nist.gov/25.16.E3). The first product in $V_n$ has log $(16+o(1))n^2$ and the second $(5+o(1))n^2$, by summing their linear arguments. The determinant's factors contribute $-3\log4$ and $-6\log2$ on the $n^2$ scale; the polynomial row bound costs $O(n\log n)$. This proves (2), without GRH, any irrationality input or an all-index Padé normality hypothesis.

[Finite comparisons and unresolved real estimate](README.md)
