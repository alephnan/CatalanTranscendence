# Mixed multiplicity and a second real branch at sparse contact

Let $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$, $f(u)=F(u/(2-u))$, $y=u-1$ and $G=f(1)=L(2,\chi_{-4})$. Let $P\in\mathbb Z[y,X]$ have bidegree at most $(n,m)$, maximum coefficient $H\ge1$ in these variables, and endpoint $W(X)=P(0,X)$. Assume along an arbitrary sequence that
$$
 \operatorname{ord}_{u=0}P(u-1,f(u))\ge M,\qquad
 M=o(n),\qquad R=M^2/n\longrightarrow\infty,\qquad m+\log H=o(R).       \tag{1}
$$
Here and below an endpoint used as a witness must be a nonzero polynomial. The index need not be a prime power, and $R/\log n$ need not be bounded below.

**Conditional on algebraicity.** If $G=\alpha$ is algebraic with primitive minimal polynomial $A$ of degree $d$, then for every fixed $k\ge0$ all sufficiently late forms in (1) satisfy $P\in(y,A)^{k+1}$ in $\mathbb Q[y,X]$ and $A^{k+1}\mid W$ in $\mathbb Z[X]$. More quantitatively put $S=1+m+\log H$. The same conclusions hold with $k=k_n\le m$ varying whenever
$$
 (k+1)(1+\log(k+2))\{S+(k+1)\log(k+2)\}=o(R).                      \tag{2}
$$
The small-order and height assumptions are uniform height and degree caps if several forms are considered at an index. The threshold can depend on $A$ and these caps. Removing the content of $W$ preserves divisibility by $A^{k+1}$.

**Sufficient for transcendence.** It suffices in (1) to have squarefree endpoints at unbounded indices. More generally it suffices that for every fixed primitive irreducible polynomial $A$ there is an unbounded subsequence of the endpoints on which its multiplicity is bounded. The subsequence and bound may depend on $A$. A third sufficient condition is a uniform bound on the maximum coefficient of the primitive part of $W$, irrespective of its degree and square factors. These conditions allow unrestricted residues. Existence with any of the added endpoint requirements remains open.

## Uniform complex neighborhood and polynomial in the tangent

Write $E(y)=P(y,f(1+y))$. We need the scalar transfer at all points of a small complex disk. In the notation of [PR #59, estimates (3)–(4)](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/transfer.md), take $\rho=M/n$, $c=1/[8(1+R)]$, $w=(y+c)/(1-c)$, $T=(1+w)/(1-w)$. For $|y|\le c/2$ one has $T=1+O(c)$ uniformly. The explicit square roots there are analytic near $|T-1|\le1/3$ for all sufficiently small $\rho$. The uniform expansions at the end of that proof also hold there, using the holomorphic difference quotient at $T=1$. For the boundary multiplier $h=\zeta/w$ and positive $b(0)$ they give
$$
 \log|h^{-1}|=\tfrac12\rho^2\Re(1/T)+O(\rho^4),\qquad
 \log\left|\frac{b(T)+b(0)}{b(T)-b(0)}\right|=\rho\Re(1/T)+O(\rho^3).
$$
The bounded function in (3) of that proof divided by its Blaschke factor to power $M$ is bounded on the entire disk. Evaluating it at these complex arguments gives, with absolute constants and $C=4/3$,
$$
 \sup_{|y|\le c/2}|E(y)|
 \ \ll\ (1+R)(m+1)HC^m\exp[-R/2+O(1+R\rho^2)].                      \tag{3}
$$
Indeed $\Re(1/T)=1+O(c)$ and $cR<1/8$. Cauchy's inequality bounds the $j$th Taylor coefficient by $(2/c)^j$ times (3). The logarithmic cost $O(j\log(2+R))$ is $o(R)$ for fixed $j$ or uniformly for $0\le j\le k$ in (2), which implies $k=O(\sqrt R)$. In particular no $\log n$ loss arises when $R$ grows slowly.

For positive $t=\sqrt{(1+y)/(1-y)}$, let $\mathrm{Ti}_2(t)=\int_0^t\arctan(x)\,dx/x$. Its power series gives $f(1+y)=\mathrm{Ti}_2(t)/t$. At $y=0$, $t=t'=1$, so $f'(1)=\pi/4-G$. Under the algebraic hypothesis put $c_{r,a}=[y^r Z^a]P(y,\alpha+Z)$. If all terms of total degree below $j$ in this expansion vanish, then
$$
 [y^j]E(y)=B_j(\pi),\qquad B_j(T)=\sum_{a=0}^j c_{j-a,a}(T/4-\alpha)^a.
$$
This induction starts without a hypothesis at $j=0$. The tangent argument for fixed bidegree and fixed target derivative is due to [PR #46, Theorem 2](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/multiplicity.md) and [PR #53, (T1)–(T3)](https://github.com/alephnan/CatalanTranscendence/blob/5b2d875d6c4d06e2c50cdc79e85bfe39ca6da502/approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/tangent.md). We give the dependence on $m,j$ needed here.

Write $q=|\operatorname{lc}(A)|$, so $q\alpha$ is an algebraic integer. In the coefficient of $T^v$ in $B_j$, a contribution from $p_{j-a,l}$ is
$$
 4^{-v}(-1)^{a-v}\binom la\binom av p_{j-a,l}\alpha^{l-v},\qquad v\le a\le\min(l,j),\quad l\le m.
$$
Thus $D_j=4^j q^m$ clears all algebraic denominators. At every embedding of $\mathbb Q(\alpha)$ the coefficient length of $D_j B_j$ is $\le\exp(C_A(S+j))$ for a constant depending only on $A$. This follows by summing the binomial formula and bounding the powers of conjugates by $\max(1,\max_\sigma|\sigma\alpha|)^m$; polynomial factors in $j,m$ fit in the displayed bound. If $B_j\ne0$, the product of its cleared conjugates $N_j(T)$ is a nonzero integer polynomial of degree at most $dj$, with $\log\max(16,H(N_j))=O_A(S+j)$. By (3) at the distinguished embedding and by coefficient length at the others,
$$
 \log|N_j(\pi)|\le -R/2+O_A(S+j\log(2+R)+R\rho^2+\log(2+R)).
$$
For a nonzero integral polynomial of degree at most $D=\max(2,dj)$ and coefficient height at most $H_*\ge16$, Waldschmidt's Corollary 3.2 gives $\log|N_j(\pi)|>-2^{40}D(\log H_*+D\log D)(1+\log D)$. Its right side is $-o(R)$ uniformly under (2), or for each fixed $j$ under (1). This contradicts the upper bound. [Waldschmidt, *Transcendence measures for exponentials and logarithms*, 1978, pp. 445 and 452](https://doi.org/10.1017/S1446788700021431)

Therefore $B_j=0$. The coefficients in the linearly independent powers $(T/4-\alpha)^a$ vanish, so all terms of total order $j$ vanish. Induction proves the mixed statement over $\mathbb Q(\alpha)$. Over $\mathbb Q$, the coefficient of $y^r$ is divisible by $A^{k+1-r}$ for $0\le r\le k$, by separability and minimality. These give the claimed ideal membership and endpoint divisibility, using Gauss's lemma for the integral assertion. If $m$ is bounded the fixed-$k$ proof still works for $j>m$ by omitting the empty terms $a>m$.

For the bounded-height criterion, strip the exact $X$ power and the content from $W$ to obtain $V$ with nonzero integer constant. Fix any $G<r<1$ and let $e=\operatorname{ord}_G V$. The disk Blaschke factor for a zero at $G$ has modulus one on $|X|=r$ and value of modulus $G/r$ at zero. Division by its $e$th power gives
$$
 1\le |V(0)|\le (G/r)^e\frac{H(V)}{1-r}.
$$
Hence $e\le\log(H(V)/(1-r))/\log(r/G)$ regardless of the degree or the removed power of $X$. An algebraic $G$ with bounded $H(V)$ contradicts the fixed-$k$ theorem. More quantitatively, with $J=1+\log H(V)$ it suffices for transcendence that $J(1+\log(J+1))\{S+J\log(J+1)\}=o(R)$. Take $k$ to be the smaller of $m$ and the ceiling of the last multiplicity upper bound. Condition (2) then holds and $k+1$ exceeds the allowed multiplicity (bounded also by $m$).

## An invariant integer family giving both real contacts

Fix an even integer $b\ge2$, or vary it subject to the bounds below. Put
$$
 P(y,X)=Q\big(y^b,(1+y)X\big),\qquad
 \deg_Y Q\le l=\lfloor(n-m)/b\rfloor,\qquad \deg_Z Q\le m .            \tag{4}
$$
This injective family of integer coefficient arrays has $N=(l+1)(m+1)$ free coordinates and $H(P)\le2^m H(Q)$ by the coefficient length of $(1+y)^a$ for each fixed $Z^a$. It is invariant under $(y,X)\mapsto(-y,(1+y)X/(1-y))$. The rational Taylor germ $g(v)=v f(v)/(2-v)$ satisfies
$$
 P(1-v,g(v))=P(v-1,f(v)).
$$
Thus the original contact gives exactly the same reflected contact at the second real center with no second system of linear equations. This is the reflected germ of [PR #55, opposite endpoint](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/reflected-contact.md).

Set $U(y)=(1+y)f(1+y)=\sqrt{1-y^2}\,\mathrm{Ti}_2(t)$. Since $t'/t=(1-y^2)^{-1}$, differentiation gives $U(0)=G$ and $U'(0)=\pi/4$. At $b=2$ the derivative of $E(y)=Q(y^2,U(y))$ is consequently $(\pi/4)W'(G)$ at zero. The reflected real branch gives the opposite slope. In general let $y=\psi(v)$ be the local analytic inverse of $v=U(y)-G$. On $|v|\le c/C_0$ it takes values in $|y|\le c/2$ for some absolute $C_0$ and all sufficiently large indices. The first $b$ Taylor coefficients of $E(\psi(v))$ equal those of $W(G+v)$ because $Q(y^b,U(y))-W(U(y))$ is divisible by $y^b$. From (3), for (1) and $b\log(2+R)=o(R)$,
$$
 \max_{0\le j<b}|W^{[j]}(G)|\le\exp[-(1/2-o(1))R].                   \tag{5}
$$
Here $W^{[j]}=W^{(j)}/j!$. An assumed minimal polynomial $A$ must divide each such nonzero $W^{[j]}$ for sufficiently late indices. Indeed a nonzero integral resultant would have log absolute value $\le -R/2+o(R)+O_A(m+\log H)$: the finite conjugate evaluations use coefficient length $\le(m+1)2^m H$ and the power of the leading coefficient is at most $m$. Thus $A^b\mid W$. For $b=2$, squarefree nonzero endpoints at unbounded indices suffice for transcendence by this algebraic norm proof alone. Equation (5) is unconditional for every form in the family satisfying (1).

For the unprescribed part assume $R/\log n\to\infty$, $\log n=o(m)$ and $m=o(R)$. At every sufficiently large $n$, (4) contains a form satisfying (1) with nonzero endpoint. This holds for each fixed even $b$ and even for growing even $b$ with $b[1+\log(n/M)+\log(m+1)]=o(m)$. For the proof use the integer box for the $N$ coefficients of $Q$. Its Taylor columns are $(u-1)^{bi}(u f(u))^a$. The row-$t$ integer clearing in [PR #59, sparse counting proof](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/sparse-lifts.md) is valid here as the extra factor $u^a$ merely lowers the series index. Its log is $O(t(1+\log(m+1)))$. On $|u|=t/n$ the source powers $|uf(u)|^a$ are at most one for all large $n$, and $|u-1|^{bi}\le e^t$. The same box comparison gives a nonzero form with
$$
 \log H(Q)=O\left(1+\frac{M\log(2N)+M^2[1+\log(n/M)+\log(m+1)]}{N-M}\right)=o(R).
$$
Indeed $N\asymp nm/b$ and $M=o(N)$. Divide out the maximal common power of $Y$ in $Q$; in $P$ this removes a power of $y^b$, a unit at both matching centers. The endpoint becomes nonzero, while the height cap $\log H(P)\le\log H(Q)+m\log2=o(R)$ survives. These unrestricted endpoints may all have repeated factors. Separately, $Q=(1-Y)^M S(Z)$ gives any desired integral endpoint $S$ of degree at most $m$ at unrestricted height as soon as $bM+m\le n$, in particular eventually for fixed $b$. This last example has the required order because $1-(-1+u)^b$ has a simple zero at $u=0$.

## Automatically recovered reflection for an unrestricted form

There is also a weaker elementary test on the full family without imposing (4). Put $L=1+\log(n/M)+\log(m+1)$. Under (1) there is an absolute $c_1>0$ such that the Taylor order $K$ of $P(1-v,g(v))$ at $v=0$ is at least $c_1 M/L$ for all sufficiently late indices. If in addition
$$
 1+m+\log H=o(R/L^2),                                                   \tag{6}
$$
then an algebraic $G$ forces $A^2\mid W$ at all sufficiently late indices by a direct norm argument using both real branches. Here the resulting reflected transfer has scale $\gg R/L^2$; (4) retains the full scale $R$.

For the order bound use the original dyadic translation and the first nonzero reflected coefficient $C_K$ in [PR #55, equations (2)–(5)](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/reflected-contact.md). If $K\le T\le n/2$, that proof yields
$$
 (M-m)\log2\le\log H+\log((n+1)(m+1))+T\log(\mathrm en/T)+C_2T(1+\log(m+1))
$$
with an absolute $C_2$. Indeed each ordered odd lcm in the cited denominator (3) costs $O(T/j)$ at index $j$, by Chebyshev's bound. Now $M\gg\sqrt n$, $S=o(M)$ and $L\to\infty$. For $T=\lfloor c_2 M/L\rfloor$, the term $T\log(\mathrm en/T)$ is at most $(1+o(1))c_2M$ for each fixed $0<c_2<1$, since $\log(n/M)+\log L+O_{c_2}(1)\le(1+o(1))L$. Taking $c_2$ sufficiently small contradicts the displayed inequality. Infinite order also satisfies the conclusion.

Let $P^\vee(y,X)=(1-y)^mP(-y,(1+y)X/(1-y))$. This has centered height at most $2^mH$: for each fixed $X^a$ the scalar factor $(1-y)^{m-a}(1+y)^a$ has coefficient length at most $2^m$. Its $y$-degree is at most $n+m$ and it realizes the reflected order at the original source. Under (6), apply (3) to $P^\vee$ with order $\lfloor c_1 M/L\rfloor$. Its contact scale is $\asymp R/L^2$ and its logarithmic height and degree $m$ are both little-$o$ of that scale. Write $E^\vee(y)=P^\vee(y,f(1+y))$. The ordinary first derivatives satisfy
$$
 E'(0)+(E^\vee)'(0)+mW(G)=(\pi/2)W'(G).
$$
The $P_y$ terms cancel, and the two $X$-slopes sum to $2f'(1)+2G=\pi/2$. Cauchy's inequality following (3) now gives $|W(G)|+|W'(G)|\le\exp[-c_3R/L^2]$ for some absolute $c_3>0$ eventually. The other conjugates and the leading coefficient in the resultant cost $O_A(m+\log H)=o(R/L^2)$ as in (5). This proves the claimed squared factor.

The uniform tangent calculation and the invariant construction were developed in this coordinated assignment by an OpenAI Codex contributor. The sparse boundary estimate, the fixed-parameter tangent theorem, the dyadic reflected germ, and Waldschmidt's published measure are dependencies at the linked revisions. The arithmetic and analytic rank checks in [the dedicated replay](multiplicity_check.py) are finite author checks. The unresolved requirement is one sequence of sufficiently short forms whose primitive endpoints meet one of the stated multiplicity or height conditions.
