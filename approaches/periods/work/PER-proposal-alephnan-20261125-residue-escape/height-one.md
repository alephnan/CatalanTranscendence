# Integral height-one lifts with a nonzero value at the real center

Retain the true $f$, $G$, centered height, Taylor contact and endpoint $W=P(0,X)$ of the [transfer theorem](mixed-transfer.md). Put $R=M^2/n$. We assume $n\to\infty$, $R\to\infty$ and $R\log(2n)=o(n)$. In particular $M/n\to0$. Allow $R$ to grow arbitrarily slowly.

**Theorem.** There is an absolute constant $C$ such that at every sufficiently large index there exists $P\in\mathbb Z[y,X]$ of bidegree at most $(n,C R\log(2n))$, height one and contact at least $M$ satisfying
$$
 0<|W(G)|\le\exp[-(1/2-o(1))R].                                             \tag{1}
$$
Every exponent of $X$ is divisible by 12. The form can have no common $y$ or $X$ factor. In particular its endpoint avoids every nonzero polynomial factor having $G$ as a root, including any hypothetical minimal polynomial. The construction proves existence with the actual rational equations and the raw coefficient height.

Write $v=\operatorname{ord}_{X=0}W$ after such bivariate normalization. For every nonzero endpoint with these coefficient and spacing conditions,
$$
 \frac{1-2G^{12}}{1-G^{12}}\le |G^{-v}W(G)|\le \frac1{1-G^{12}}.              \tag{2}
$$
Thus every stated lift has $v\ge (1/2-o(1))R/\log(1/G)$. Its endpoint degree is necessarily at least that large. Removing the monomial from the univariate endpoint removes the small value. This family cannot reach the $o(R)$ degree in [PR 59's sparse norm criterion](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/sparse-lifts.md).

## An exact collision in the mixed Taylor equations

Choose $J=\lceil K R\log_2(2n)\rceil$, for a sufficiently large absolute $K$, and $m=12J$. Choose coefficients in $\{0,1\}$ on the monomials $y^iX^{12j}$ for $0\le i\le n$, $0\le j\le J$. Write $N=(n+1)(J+1)$. Consider their first $M$ rational Taylor coefficients after $(y,X)=(u-1,f(u))$.

For $1\le t<M$ a common denominator of row $t$ is
$$
 D_t=2^t\prod_{h=1}^{\min(m,t)}L(2\lfloor t/h\rfloor+1)^2,
 \qquad L(v)=\mathrm{lcm}(1,\ldots,v).
$$
In an expansion of $F(z)^a$ the $h$th largest positive summation index is at most $\lfloor t/h\rfloor$ through order $t$. Substitution of $z=u/(2-u)$ and multiplication by $(u-1)^i$ account for $2^t$ and no additional denominator. This is the row clearing in PR 59, with even factors retained harmlessly. For an elementary bound, $L(2h)/L(h)$ divides $\binom{2h}{h}$ since each gained prime power in $(h,2h]$ contributes a factor of its prime to the binomial coefficient. Iterating at powers of two gives $\log_2 L(v)\le4v$. Consequently $\log_2 D_t\le (25+16\log_2 m)t$ using $\sum_{h\le m}1/h\le1+\log_2 m$.

Eventually $m\le n$ and $M\le n/2$. On $|u|=r=t/n$ one has $|u-1|^i\le e^t$, $|u/(2-u)|\le r/(2-r)$, and from the geometric series $|f(u)|\le (2-r)/(2-2r)\le1+r\le e^r$. Cauchy's formula bounds each row entry before clearing by $e^{2t}(n/t)^t$. The zero row entries are $\pm1$. Each cleared output coordinate lies in an integer interval, so the logarithm to base two of the total number of joint outputs is at most
$$
 M\log_2(4N)+\sum_{t=1}^{M-1}t\,[28+16\log_2 m+\log_2(n/t)].                 \tag{3}
$$
For example, $K=64$ suffices at all sufficiently large indices: $N\ge64 M^2\log_2(2n)$, $m\le n$, and $\log_2(4N)=O(\log n)$, so (3) is strictly smaller than $N$. Two of the $2^N$ inputs have identical outputs. Their nonzero difference is a true integral height-one form with the required contact. Divide by the largest common powers of $y$ and $X$ in the bivariate support. These operations preserve contact because the substituted series have values $-1$ and $1$ at zero. They preserve height and the spacing by 12. The resulting endpoint is nonzero because some monomial has $y$-degree zero. At least one monomial anywhere in the form now has $X$-degree zero.

The alternating series gives $8/9<G<1-1/9+1/25<15/16$ and $2(15/16)^{12}<1$. After the least $X$-power of the endpoint, the leading coefficient in ascending order has absolute value one. All other terms have absolute sum at most $G^{12}/(1-G^{12})$, proving (2). Apply the [uniform mixed transfer](mixed-transfer.md) with $m=o(n)$, $R_*=(1+o(1))R$ and $H=1$ to obtain the upper side in (1). This derives both sides for the same form. It also proves the claimed lower bound on $v$.

The same construction without the spacing by 12 still avoids every nonunit algebraic candidate different from zero: its stripped endpoint has both leading and constant coefficient $\pm1$, so every root is an algebraic unit. The spacing in the theorem further excludes an exact zero at the actual $G$ by an archimedean argument, regardless of its algebraic type.

More generally the degree obstruction remains if the permitted heights grow. Suppose $m=o(n)$, $M=o(n)$, $R\to\infty$, $\log H=o(R)$, and the occupied powers in a nonzero raw endpoint have successive gaps at least $s\ge1$, possibly varying with the index. If $H G^s/(1-G^s)\le 1/2$, the initial nonzero integer coefficient after stripping $X^v$ dominates all others, so $|W(G)|\ge G^v/2$. Applying (2) of the transfer theorem forces the same $v\ge(1/2-o(1))R/\log(1/G)$. In particular the small-degree condition fails throughout this wider class of dominant-coefficient constructions, including those using other residue restrictions. This argument only assumes a height bound on the full form and the spacing at its endpoint.

## Finite checks

For $n=2^{60}$, $M=2^{36}$, $J=2^{23}$, $m=12J$, all parameters need not be chosen by the asymptotic rule. Bound $\log_2(4N)$, $\log_2m$, $\log_2(n/t)$ above by integer bit lengths in (3). Direct integer comparison makes (3) strictly smaller than $N$. Thus a normalized form exists at that finite tuple. Formula (1) of the transfer theorem gives $0<|W(G)|<e^{-1900}$, since $M^2/(2(n+2m))>1990$ and $\log((n+1)(m+1))<90$. Equation (2) gives $G^{-v}|W(G)|>1/16$, because $2(15/16)^{11}<1$. As $G>8/9$ and $\log(9/8)<1/8$, this forces $v>15168$. These are all-form estimates for the stated coefficient and spacing constraints. The binary counting certificate proves that there is a form in that box; it does not provide its enormous coefficient array.

A small explicit check is
$$
 (X^{36}-y^2)(1-X^{12}+X^{24}).
$$
Its exact $u$-order is two since $f'(0)=-1/18$ and the second-order coefficient of $f^{36}-(u-1)^2$ is nonzero. Its primitive, leading-positive endpoint has coefficients $+1,-1,+1$ in ascending powers $36,48,60$ and zeros elsewhere, degree 60, height one, length three, and $3/100<W(G)<1/25$. Both bivariate coordinate factors are absent. The [replay](replay.py) computes its exact Taylor coefficient and certifies the endpoint interval using alternating rational partial sums. This one witness tests the mechanism at finite size, independently of the asymptotic counting argument.
