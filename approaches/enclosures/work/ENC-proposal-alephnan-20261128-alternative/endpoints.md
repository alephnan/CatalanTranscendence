# The two errors of a Wilf–Zeilberger approximant

Throughout, $n,k\ge0$ are integers and $G=\beta(2)=L(2,\chi_{-4})$ is real. For fixed $n$ put
$$
 U_n(x)=\frac{2^{4n}(n!)^2(2n)!}{\prod_{j=0}^{2n}(2x+2j+1)^2},\qquad
 F(n,k)=(-1)^{n+k}U_n(k),
$$
$$
 W(n,k)=F(n,k)\frac{40n^2+56n+19+24nk+16k+4k^2}{2(2k+4n+3)^2}.
$$
These are the pair in the proof of Hessami Pilehrood and Hessami Pilehrood, Theorem 3, at $a=0$, divided by four. In particular $F(0,k)=(-1)^k/(2k+1)^2$. Direct substitution gives
$$
 F(n+1,k)-F(n,k)=W(n,k+1)-W(n,k).                                      \tag{1}
$$
The source's axis gives Lupaş's formula and its path $k=n$ gives Corollary 2. The arithmetic below concerns every individual endpoint. [Hessami Pilehrood and Hessami Pilehrood (2010), pp. 232–233](https://dmtcs.episciences.org/504/pdf#page=10)

## 1. Rational endpoints and the real error

Define the rational number
$$
 R(n,k)=\sum_{i=0}^{n-1}W(i,0)+\sum_{j=0}^{k-1}F(n,j).                \tag{2}
$$
Equation (1) allows the same endpoint to be reached by taking the $k$ horizontal steps first and then the $n$ vertical steps, or by any monotone path. Telescoping (1) at fixed row and using $W(n,k)\to0$ over the reals as $k\to\infty$ yields
$$
 G-R(n,k)=(-1)^{n+k}\sum_{l\ge0}(-1)^l U_n(k+l).
$$
The positive factors $(2k+2j+1)^{-2}=\int_0^1 x^{2k+2j}(-\log x)\,dx$ express $U_n(k)$ as the $k$-th moment of a finite positive measure on $0<z<1$, with $z$ the product of the integration variables squared. Summing the geometric series inserts $1/(1+z)$ into that moment. Consequently
$$
 \tfrac12 U_n(k)<|G-R(n,k)|<U_n(k),                                    \tag{3}
$$
and the absolute error decreases strictly with $k$ at each $n$. This proves nonvanishing and the alternating sign without any arithmetic hypothesis on $G$.

Write $\log$ for the natural logarithm, $0\log0=0$, and
$$
 A(t)=2\{(t+2)\log(t+2)-t\log t-\log2\},\qquad t\ge0.
$$
For each fixed $T$, uniformly for $0\le k\le Tn$ and $n\ge1$,
$$
 -\log|G-R(n,k)|=n A(k/n)+O_T(\log(n+2)).                              \tag{4}
$$
Indeed the denominator product of $U_n(k)$ before squaring is
$2^{2n+1}\Gamma(k+2n+3/2)/\Gamma(k+1/2)$. In the log-gamma Stirling estimate replacing $k+c$ by $k$ in its leading $k\log k-k$ costs $O_c(\log(k+2))$, including $k=0$ by taking that value separately. Applying it to the two numerator factorials and the gamma ratio gives (4) via (3). At $k/n\to t<\infty$ the ratio $|G-R(n,k)|/U_n(k)$ even tends to $1/(1+(t/(t+2))^2)$. For each fixed $j$, the $j$-th normalized summand tends to $(t/(t+2))^{2j}$ by the exact adjacent ratio. The error of a finite alternating sum is bounded by its next summand. Let its length tend to infinity after taking the index limit.

If $k\to\infty$ and $n=o(k)$, then $-\log|G-R(n,k)|=o(k)$. One may bound the product in $U_n(k)$ by $(2k+4n+1)^{2n+1}$ before squaring and use $\log(n!)\ge n\log n-n$. The resulting upper bound on $-\log U_n(k)$ is $O((n+1)\log(2+k/(n+1))+n+\log(k+2))=o(k)$. For the opposite bound, the error at $k$ is at most $U_n(0)$, bounded uniformly in $n$ by the estimate at $t=0$. [NIST DLMF, (5.11.1)](https://dlmf.nist.gov/5.11)

## 2. The exact dyadic error at every column

Let $\eta\in\mathbb Q_2$ denote Calegari's 2013 recurrence limit in the sign convention of PR #41. The work on the Euler transform in PRs #46 and #62 identifies this value as
$$
 \eta=(Jf)(0),\qquad f(x)=(2x+1)^{-2},\qquad
 (Jg)(x)=\sum_{h\ge0}\frac{(-1)^h}{2^{h+1}}\Delta^h g(x),
 \quad \Delta g(x)=g(x+1)-g(x).                                        \tag{5}
$$
We use that identification alone. The endpoint valuations follow directly. [PR #62, dyadic functional and normalization](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/dyadic.md) · [PR #41, original recurrence](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

Every product $g(x)=\prod_j(2x+2j+1)^{-2}$, including any integer shift, has an expansion $\sum_{\ell\ge0}a_\ell(2x)^\ell$ with $a_\ell\in\mathbb Z_2$. The finite differences of $x^\ell$ at zero are $h!$ times integral Stirling numbers, hence $v_2(\Delta^h g(0))\ge h+v_2(h!)$. This gives convergence of $Jg$. The same proof applies to products with a polynomial in $2x$, and after multiplication by any rational scalar. The identity $Jg(x)+Jg(x+1)=g(x)$ follows first for polynomials by telescoping and then by the same coefficient bounds. Equivalently, summing the series of differences up to $h=H$ leaves an error of valuation tending to infinity. Moreover $g(k)$ is an odd unit and $g(k+1)-g(k)\equiv0\bmod8$, since the square of every odd dyadic unit is $1\bmod8$. In $2(Jg)(k)$ only the $h=0$ term is odd, since $v_2(h!)\ge1$ for $h\ge2$.

To apply (1) in this completion, write $U_n(x)$ for the unsigned horizontal rational function and $V_n(x)$ for $U_n(x)$ times the rational multiplier defining $W$. The signed identity (1) says $U_{n+1}+U_n=V_n(x)+V_n(x+1)$. Applying $J$ gives $JU_{n+1}+JU_n=V_n$. Together with the horizontal identity for $J$, this yields the exact endpoint identity
$$
 \eta-R(n,k)=(-1)^{n+k}(JU_n)(k),\qquad
 \boxed{\quad v_2(\eta-R(n,k))=8n-3s_2(n)-1.\quad}                    \tag{6}
$$
Here $s_2(n)$ is the binary digit sum and Legendre's formula gives $v_2(2^{4n}(n!)^2(2n)!)=8n-3s_2(n)$. The $n=0$ case is included. Since $v_2(\eta)=-1$, every $R(n,k)$ with $n\ge1$ has reduced denominator with 2-part exactly 2. Two rows have different errors in (6), since $s_2(n+1)-s_2(n)\le1$. Within a row (3) gives distinct absolute real errors. All individual rational endpoints indexed by distinct nonnegative pairs are therefore distinct.

If $R=a/q$ is reduced with $q>0$, its height is $H=\max(|a|,q)$. On $n\to\infty$, the uniform bound (3) at $k=0$ shows $R\to G\in(0,1)$, so eventually $H=q$. The real product for Roth's test is $q^2|G-R|$. For the two-place forms $X-GY,Y$ at infinity and $X-\eta Y,Y$ at 2, the product on the primitive pair is exactly
$$
  q^2 |q|_2^2\,|G-R|\,|\eta-R|_2.
$$
A fixed power saving in the first product implies transcendence of $G$ by Roth. A saving in the second implies transcendence of at least one of $G,\eta$ by the $p$-adic Subspace Theorem, since distinct reduced pairs escape every finite union of rational lines. The identification in (5) does not impose a shared minimal polynomial. [Roth (1955), theorem on pp. 1–2](https://www.cambridge.org/core/journals/mathematika/article/rational-approximations-to-algebraic-numbers/EFB89E2873019B246F004FAA06E05A7F) · [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
