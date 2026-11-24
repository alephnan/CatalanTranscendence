# Six fine cells in the full determinant pencil

**Statement.** Let $N\ge79$ be an integer, $(n,b,q,g,h)=(58,9,3,5,3)N$, $L=70N$, $C=75N$, $H=78N$ and $d=53N$. Use Sean Litsey's unshifted determinant $\Delta_N(X)=\det(A_N^0+XL_N)$ for $G=\beta(2)=L(2,\chi_{-4})$ with the odd character of conductor four. Take **the particular** denominator $D_N$ constructed in Proposition 3.4 of [version 7](https://hexagonmath.org/pdf/2610.00187v7#page=14) and put $Q_N=d!D_N\Delta_N=\sum_j a_{N,j}X^j\in\mathbb Z[X]$. Write $v_\ell(\ell)=1$, $v_\ell(0)=+\infty$.

For each prime $N<\ell\le2N$ and each triple $(K,c,s)$ in the table below define
$$
\begin{aligned}
r&=3N-2\ell, &M&=\min(\lfloor(\ell-1)/2\rfloor,5N-3\ell,53N-1-(K-4)\ell),\\
l&=\max(0,70N-(s+K+1)\ell,75N-M-c\ell),&
u&=\min(\ell,9N-(s-1)\ell,75N-c\ell+r),\\
d_{K,c,s}(N,\ell)&=\max(0,u-l-|r|),&
D(N,\ell)&=\sum_{(K,c,s)}d_{K,c,s}(N,\ell).
\end{aligned}
$$
Then at **every** coefficient order $j\ge0$,
$$
 v_\ell(a_{N,j})\ \ge\ v_\ell(d!)+2j+D(N,\ell). \tag{1}
$$
Consequently $E_N=\prod_{N<\ell\le2N,\ \ell\ \mathrm{prime}}\ell^{D(N,\ell)}$ is a common divisor whose removal leaves the divisibility by $\ell^{2j}$ at **all** primes in that range. Its rate is
$$
\lim_{N\to\infty}\frac{\log E_N}{N^2}
=\gamma=\frac{293172431280257}{25025499251142390}=0.01171494835480\ldots . \tag{2}
$$
This is the rate of the specified divisor, not of the full coefficient gcd. It **includes**, rather than adds to, the $11/1911$ from [the one-cell predecessor, #25](../DET-proposal-alephnan-20261124-off-index-content/proof.md).

## 1. A row lemma valid for each table entry

All row identities here hold over $F=\mathbb F_\ell(Y)$ with $Y$ an indeterminate. It is the residue pencil $B(Y)=\ell^2A_N^0+YL_N$ that we use, not just its constant part. For row index $a$ put $m=a-g$ and
$$P_a=(1-x)^h x^{C-1}T_m(1/x),\qquad D_a=(1-x)^h x^{C-1}U_{m-1}(1/x),$$
with the usual signed negative indices for the first- and second-kind Chebyshev polynomials. Put $z=x^\ell$, $W=(1-x^2)^{(\ell-1)/2}$, $\varepsilon=(-1)^{(\ell-1)/2}$ and $a_i=[t^i]\,(1-t^2)^{-1/2}$ with $a_i=0$ for $i<0$. For any row combination, denoted by subscript $v$, the underlying raw column at $J\ell+i$, $0\le i<\ell$, is
$$
\sum_j \bigl(M(j-1,J)+4Y\varepsilon a_{j-J-1}\bigr)[x^{j\ell+i}]\,(xWP_v)
-\tfrac32\sum_j Z(j,J)[x^{j\ell+i}]D_v. \tag{3}
$$
Here $M,Z$ are Litsey's two rational moment arrays reduced in the prime field. The actual columns are the forward differences $(1-S)^q$ on the raw range $b\le J\ell+i<L$. Formula (3) is [#25, §1, (2)](https://github.com/alephnan/CatalanTranscendence/blob/d89f626f069a622891c4a55d9d7edffe873fa603/approaches/determinants/work/DET-proposal-alephnan-20261124-off-index-content/proof.md). For the constant term the source is [Litsey v7, Lemma 3.2](https://hexagonmath.org/pdf/2610.00187v7#page=11). For the slope, $A(t)=(1-t^2)^{-1/2}=W(t)A(t^\ell)$ by Frobenius and constant term, and $t^{\ell-1}W(t^{-1})=\varepsilon W(t)$. In (2.3) these identify the coefficient of the reflected fine digit, leaving precisely the extra term in (3). The largest possible coarse row index on the selected profiles below is 54, the largest coarse column used is 47, and the smallest coarse row index is at least 14. All these moments have unit denominators at $\ell$ since $\ell>N\ge79$ (see their rational recurrences); $H<\ell^2$ holds as well.

A positive $d_{K,c,s}$ forces $M>0$ since $u-l-|r|\le M+r-|r|$. For $-3\le k\le K-4$ and $1\le t\le M$ define $e_{k,t}=e_{g+k\ell+t}-e_{g+k\ell-t}$. The extreme row indices are in $[0,n)$ by the definition of $M$, and $2M<\ell$ makes all two-point supports disjoint. Set $B_t=2x^{C-1}U_{t-1}(1/x)$. Its first nonzero coefficient, $2^t$, is in degree $C-t$. Thus the $B_t$ are a basis for the polynomials supported on integer degrees in $[C-M,C)$. For $T=\sum\gamma_t B_t$ and profile $w=(w_k)$ form $v=\sum_{k,t} w_k\gamma_t e_{k,t}$. The identities [#25, §2, (3)](https://github.com/alephnan/CatalanTranscendence/blob/d89f626f069a622891c4a55d9d7edffe873fa603/approaches/determinants/work/DET-proposal-alephnan-20261124-off-index-content/proof.md) give
$$
xWP_v=(1-x)^h T\sum_k w_k(z^{-1}-z)U_{k-1}(z^{-1}),\quad
D_v=(1-x)^h T\sum_k w_kT_k(z^{-1}). \tag{4}
$$
Indeed the difference of $T_{a+t}$ and $T_{a-t}$ is $2(X^2-1)U_{a-1}U_{t-1}$, that of $U_{a+t-1}$ and $U_{a-t-1}$ is $2T_aU_{t-1}$, and at $a=k\ell$ the Frobenius identities give the displayed factors. The signed formulas hold also at $k=0$ and negative $k$.

In both cases below $(1-x)^hT=(1-z)^2z^c V(x)$, with $\mathrm{supp}\,V\subset[l,u)\subset[0,\ell)$:
* If $r\ge0$, take $T=x^{c\ell+l}F_0$, $\deg F_0<u-l-r$, so $V=x^l(1-x)^rF_0$.
* If $r<0$, put $a=-r$ and take $T=(1-x)^a x^{c\ell+l}F_0$, $\deg F_0<u-l$, so $V=x^lF_0$.

The endpoints $c\ell+l\ge C-M$ and $c\ell+u-r\le C$ enforce the required support of $T$, including when $r>0$. After substituting (4) in (3), every raw column is $V[i]$ times one linear functional of $w$, depending on $J,Y$ but not on $i$ or $F_0$. The Laurent polynomials whose coefficients define that functional are $z^c(1-z)^2(z^{-1}-z)U_{k-1}(z^{-1})$ and $z^c(1-z)^2T_k(z^{-1})$. Their coarse degrees lie in $[c-(K-4),c+3]$.

Apply $(1-S)^{2\ell}=(1-S^\ell)^2$ to the raw range. This takes a second difference in $J$, leaving $V[i]$ unchanged. The surviving raw inputs now start at $b$ and stop before $L-2\ell$. Since $(s-1)\ell+u\le b$ and $(s+K-1)\ell+l\ge L-2\ell$, only $J=s,\ldots,s+K-2$ can matter. There are at most $K-1$ equations over $F$ for $K$ weights. Choose one nonzero solution $w$, the same for all $F_0$. The original column range is now killed if $r\ge0$ by taking $r$ more differences. If $r=-a<0$, the original column sequence of length $n$ has zero $a$th differences. Its first $a$ entries vanish after at most $a$ homogeneous conditions on $F_0$; the recurrence with last coefficient $(-1)^a$ kills the rest. Here $0<a<n$. One nonzero $w_k$ and the disjoint row pairs make $T\mapsto v$ injective. In both cases we have constructed at least $d_{K,c,s}$ independent **left** kernel vectors over $F$.

## 2. Which constructions can be added?

The following exact vertices are listed as $(\ell/N,d/N)$ for the *limiting* piecewise-linear gains, with zero outside the displayed ranges. Integer gains are always taken from (1)'s min/max definition.

| $(K,c,s)$ | Ordered vertices | Area |
|---|---|---:|
| $(40,51,7)$ | $(16/11,0),(22/15,2/15),(69/47,6/47),(25/17,0)$ | $152/131835$ |
| $(40,50,6)$ | $(25/17,0),(78/53,1/53),(53/36,0)$ | $1/64872$ |
| $(39,50,7)$ | $(64/43,0),(70/47,2/47),(3/2,0)$ | $1/4042$ |
| $(39,49,6)$ | $(73/49,0),(3/2,1/2),(59/39,0)$ | $11/1911$ |
| $(38,48,6)$ | $(29/19,0),(23/15,4/15),(48/31,5/31),(59/38,0)$ | $53/11780$ |
| $(37,47,6)$ | $(58/37,0),(69/44,1/44),(11/7,0)$ | $1/22792$ |

Here is a short exact check of the table, not an inference from sampled primes. Set $t=\ell/N$. Take the minimum over the three lines $m\in\{t/2,5-3t,53-(K-4)t\}$ for the continuum row width. For $U\in\{t,9-(s-1)t,78-(c+2)t\}$, $B\in\{0,70-(s+K+1)t\}\cup\{75-ct-m\}$ (all three $m$), the limiting gain is the positive part of the minimum of $U-B\pm(3-2t)$ over all these choices. The minimum can switch only at a pairwise intersection, adding the zero line for the positive part. [geometry.py](geometry.py) intersects these rational lines on $[1,2]$, discards collinear vertices, and integrates their trapezoids exactly. The finite $M$ loses between zero and one compared with the scaled continuous minimum. The resulting integer gain is no larger than the limiting value times $N$ and falls short by at most one. For instance the second row has positive part of $\min(17\ell-25N,53N-36\ell)-1$ on its displayed window. It is a genuine sixth profile, not a second count at the same cell and ratio.

The only interior overlap is rows three and four. There $r>0$, both have $K=39$ and the same admissible $M$. At each center, the coefficient vector in the $B_t$ basis of a combination represents $w^{(3)}_kT_3+w^{(4)}_kT_4$. If all original row coefficients vanish then these polynomial sums vanish separately at each center. Multiplying by $(1-x)^h$ and cancelling $(1-z)^2$ leaves summands supported in the **disjoint** degree intervals $[49\ell,50\ell)$ and $[50\ell,51\ell)$. Each template vanishes since for each profile some $w_k$ is nonzero. There is no shared recurrence cost. Thus all six stated gains add, including at all finite boundaries.

## 3. Divisibility and asymptotics

On $\mathbb Q(Y)$ take the Gauss valuation at $\ell$ (minimum coefficient valuation on polynomials, extended to quotients). Its residue field is $F$. Eliminating unit pivots in its valuation ring, a square integral matrix with residue corank $t$ has a remaining $t$-row block divisible by $\ell$, so its determinant valuation is at least $t$. This is (1)'s crucial all-coefficients step; checking many elements of $\mathbb F_\ell$ instead would not suffice. Since
$$Q_N(X)=d!\,D_N\ell^{-2n}\det B(\ell^2X),$$
and $v_\ell(D_N)=2n$ for this interval in the source's construction (its distinct corank savings start at $16/7$), the coefficient inequality (1) follows. Weighted PNT [Litsey v7, (3.4)](https://hexagonmath.org/pdf/2610.00187v7#page=14) integrates the bounded continuous profiles in the table. Integer rounding loses at most $O(\sum_{N<\ell\le2N}\log\ell)=O(N)$ in $\log E_N$. Summing the six areas gives (2).

## 4. A consequence for the published determinant parameters

[Litsey v7, Proposition 2.2 and §8(a)–(d)](https://hexagonmath.org/pdf/2610.00187v7#page=9) give, at sufficiently large prime indices $p$, an integer witness of degree $\le53p$, nonzero at $a/b$ when $p^2\nmid b$, the $\ell^{2j}$ grading, and uniform smallness $|Q_p(x)|\le e^{-\eta_0p^2}$ for $|x-G|\le e^{-\rho p}$, where $\rho=278.376313578$ and $\eta_0=54.68745$. Dividing by $E_p$ preserves the first three hypotheses and supplies the fourth with **any** $\eta<\eta_0+\gamma$. Thus this fixed scheme gives
$$
  |G-a/b|> b^{-269.73}\qquad(a\in\mathbb Z,\ b\text{ sufficiently large}). \tag{5}
$$
For transparency, take $d_0=53$, $\eta=54.69916$, $\lambda=269.73/\rho$, $\omega=3/5$, $\delta=29/10^8$. They satisfy $\omega<\lambda$, $0<\delta<1/3$, $d_0<(\lambda-\omega)(\eta+2d_0(1-3\delta))$, $1<2(\omega-\delta(2\lambda-\omega))$, $0<\eta<2d_0$, $d_0+4d_0\delta\lambda<\eta\lambda$. In the last inequality the positive slack is $3274558/21089114665$. [Exact margins](measure.json) · [Scalar checker](measure.py).

For the irrationality exponent (an infimum), let $\eta$ approach $\eta_0+\gamma$ from below and $\delta$ approach zero from above. At $\lambda_0=d_0/(\eta_0+\gamma)$ all other nontrivial inequalities are strict, and the last becomes strict on first increasing $\lambda$ slightly; continuity then allows such $\eta,\delta$. Hence the bound is $\mu(G)\le d_0\rho/(\eta_0+\gamma)=269.72888221537\ldots$; no uniform strict approximation inequality **at the endpoint** is asserted. Using the very same conservative source inputs, the unrescaled infimum is about 269.786663 and the one-cell version about 269.758269. This comparison is with this construction only. Litsey v7 §1.2 itself cites a numerically stronger bound from another method; (5) is not an overall record. It bounds rational approximation, not a quadratic conjugate.
