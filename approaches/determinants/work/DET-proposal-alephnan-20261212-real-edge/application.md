# A conditional simultaneous approximation bound

Put
$$
 \eta=\frac12\sum_{\ell\ge0}\frac{1}{(2\ell+1)^2 c_\ell}
           \ \in\mathbb Q_2,\qquad
 \nu_2(2)=1,\qquad |x|_2=2^{-\nu_2(x)}.
$$
Use [the signed pencil](proof.md) at every $n=4a$. Write
$P_n=f_n\Delta_n$ with primitive integer coefficients and
positive leading coefficient. Use $\|\cdot\|_1$ for coefficient
length and $H$ for maximum absolute coefficient.

**Input.** The first line below follows from
[Theorem 2](proof.md). Assume the second line as $n\to\infty$,
$$
 \begin{aligned}
 \log\|\Delta_n\|_1 &\le (U_0+o(1))n^2,
       & U_0&=-\tfrac14\log2,\\
 \sum_{p>2}\nu_p(f_n)\log p &\le(\Lambda+o(1))n^2,
       &\Lambda&=197/96+\tfrac58\log2 .
 \end{aligned}                                                       \tag{22}
$$
The second line is the only hypothesis from `DET-20261212.shared-quadratic`,
[#163](https://github.com/alephnan/CatalanTranscendence/pull/163)
at `367daea6635e5a5f8a515489177fc821bbc53aeb`,
[odd-prime estimate (8)–(14)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/odd.md).
That proposal awaits independent review. Here the real input is
[Theorem 1](proof.md). The dyadic calculation below starts from
the Cauchy formula, following the idea in
[#163, (6)–(7)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/dyadic.md).
The improvement uses real nonvanishing and a valuation bound
at both dyadic roots together, even when the nearer root is
outside the disk of constant determinant valuation.

**Corollary 3 (conditional on the odd-prime estimate in (22)).** For every nonzero
$F\in\mathbb Z[X]$ of degree at most two and all sufficiently
large heights $H$, at least one of the following holds,
$$
              |F(G)|>H^{-107},\qquad |F(\eta)|_2>H^{-188.2}.         \tag{23}
$$
In particular the equal exponent $188.2$ is also available in
this simultaneous test. The conclusion imposes no lower bound
on either value alone.

## 1. Taylor valuation at two

The $2$-adic valuation of $1/c_\ell$ is
$2\ell-s_2(\ell)$, with $s_2$ the number of ones in binary,
by factorial valuations. This increases strictly, so the
series converges with $\nu_2(\eta)=-1$. At $X=\eta$
formula (8) holds over $\mathbb Q_2$ with $G$ replaced by
$\eta$. Indeed the series for $T(z)$ in §3 of the main note
and its derivative converge on $|z|_2\le1$, by the geometric
expansion of each denominator with odd constant term and
$2z$ variable part. The telescoping proof gives (2) there,
$T'(0)=4\eta$, and $T(-1)=1-2\eta$ as before.

For any increasing integer list $E$ write $V_0(E)$ for
its ordinary Vandermonde product and put
$V_m=V_0(\{0,\ldots,m-1\})$. Any order-$m$ minor with
row and column sets $I',J'$ at $\eta$ has valuation
$$
 m+\sum_{j<m}(2j-s_2(j))+2m(m-1)
        +\nu_2 V_0(I')+\nu_2 V_0(J')+2\nu_2 V_m .                   \tag{24}
$$
Indeed in the Cauchy–Binet expansion the particle set $E$
of size $m$ contributes $2^m\prod_{\ell\in E}c_\ell^{-1}$
times the two Cauchy determinants with denominators
$2i+2\ell+1$ and $2j+2\ell+1$. These denominators are
odd. Differences in the two Vandermonde lists in each
determinant have an extra factor of two. The particle
Vandermonde $V_0(E)$ is divisible by $V_m$, by evaluating
the integer-valued binomial polynomials of degrees below
$m$ at the labels and comparing leading terms. This applies
also to negative labels. The initial particle segment alone
has least valuation by strict increase of $2j-s_2(j)$.
This proves (24) by first truncating and then passing to
the limit, including the empty determinant.

Since $\nu_2 V_m=\binom m2-O(m\log(m+2))$, (24) is at
least $5m^2-O(n\log(n+2))$. For the full determinant it
is $5n^2+O(n\log(n+2))$. Indeed for each of $I,J$ the
number of labels in any residue class modulo $2^\ell$ is
$n/2^\ell+O(1)$. Counting pairs within classes for
$1\le\ell\le \log_2(2n)$ gives $n^2/2+O(n\log(n+2))$
for the valuation of each node Vandermonde.
Removing $k$ rows and $k$ columns reduces (24) by at
most $10kn+O(k\log(n+2))$. The first three terms cost
at most $k,2nk,4nk$ respectively. The node Vandermondes
cost at most $n+O(\log(n+2))$ per deletion by the same
residue counts for one fixed label. The last term costs
at most $2nk$.

Put $a_k=[h^k]\Delta_n(\eta+h)$. We claim
$$
 \begin{aligned}
 \nu_2(a_k)&\ge5n^2-11nk+6k^2-O(n\log(n+2)),\\
 \nu_2(a_k)&\ge\nu_2(a_0)-11nk-O(k\log(n+2)).
 \end{aligned}                                                       \tag{25}
$$
To see the quadratic term, expand in products of complementary
minors of $H(\eta)$ and $L=[X]H$. In a permutation term of
a $k$-minor of $L$, a nonzero off-diagonal entry uses at
least one negative label. By (9) its valuation is at least
$-2j-O(\log(n+2))$ for the largest magnitude $j$ of the
negative labels in that entry. These selected labels are
distinct across entries, since the two negative sets are
disjoint. For $h$ off-diagonal entries the total cost is
at worst $-nh+h^2-O(k\log(n+2))$, summing the largest $h$
magnitudes in $\{1,\ldots,n/2\}$. The other $k-h$ entries
are distinct common diagonals, each with valuation
$2i-O(\log(n+2))$, totaling at least
$(k-h)^2-O(k\log(n+2))$. As
$$
       -nh+h^2+(k-h)^2-(-nk+k^2)=(k-h)(n-2h)\ge0 ,
$$
the first line follows from the $(n-k)$-minor lower bound.
The second follows from the deletion estimate.

## 2. The two dyadic roots

Let $F$ be irreducible over $\mathbb Q$ of degree two
with leading coefficient $A$ and dyadic roots $\beta_1,\beta_2$
in the algebraic closure. Put $m=\deg\Delta_n$. We use
$\nu_2(0)=+\infty$. There exist $a'_1,a'_2\ge0$ of sum
$\nu_2(A)$ with $a'_j\ge\max(0,-\nu_2(\beta_j))$. In fact
the minimum coefficient valuation is additive under products,
by scaling the factors to have minimum zero and reducing over
the residue field. Apply this to the two linear factors and
$A$, using integrality of $F$.

Define
$$
 s_j=\frac{\nu_2(\eta-\beta_j)+a'_j+1}{n}\ge0,\qquad
 \phi(s)=5-\frac{(11-s)_+^2}{24}.
$$
Then $\sum s_j=(\nu_2(F(\eta))+2)/n$. By (25),
$$
 m a'_j+\nu_2(\Delta_n(\beta_j))
       \ge \phi(s_j)n^2-O(n\log(n+2)).                             \tag{26}
$$
Indeed for the term of order $k\le m$ use
$m a'_j\ge k a'_j$. Apart from the linear error, the
resulting bound divided by $n^2$ is
$5+(s_j-11)k/n+6(k/n)^2$, whose minimum over $k/n\ge0$
is $\phi(s_j)$. If $s_j$ is infinite, use just the constant
term and $\phi(\infty)=5$.
Since $\phi$ is concave and nondecreasing, for $s_1+s_2\ge t$
the sum $\phi(s_1)+\phi(s_2)$ is at least
$\phi(t)+\phi(0)$, with $\phi(0)=-1/24$. Thus both roots
are charged even when the dyadic discriminant is very small.

## 3. Real roots and the resultant

Set $q=24.76$, $t=10.965$, and
$n=4\lceil q\log H/4\rceil$. The following strict inequalities
are [checked with rational intervals](constants.py),
$$
 \begin{aligned}
    q\gamma&<107,\qquad q t\log2<188.2,\\
 D-U_0+(\phi(t)+\phi(0))\log2-2\Lambda-1/q
     &>0.00000315 .                                                  \tag{27}
 \end{aligned}
$$
Suppose both inequalities (23) fail. Then $s_1+s_2\ge t$
for all large $H$. At the real place, in the complex
factorization $F=A(X-\alpha)(X-\alpha^*)$, at least one
root distance from $G$ is at least $1/(2|A|)$ by the
nonzero integer discriminant. Thus we can choose the nearer
root $\alpha$ with
$$
                  |G-\alpha|\le2H^{-107}.
$$
By (27) this is within the disk (7) for some fixed
$\epsilon>0$ at all large $H$. Hence
$\Delta_n(\alpha)\ne0$ and
$\log|\Delta_n(\alpha)|=(-D+o(1))n^2$.
Irreducibility gives a nonzero integer
$Z=\operatorname{Res}(F,P_n)$. Since
$|A|\max(1,|\alpha^*|)\le 2H$ by the elementary root bound,
the two product formulas for the resultant give
$$
 \begin{aligned}
  \log|Z|&\le m\log(2H)+2\log|f_n|+(-D+U_0+o(1))n^2,\\
  \nu_2(Z)&\ge 2\nu_2(f_n)+(\phi(t)+\phi(0)+o(1))n^2 .
 \end{aligned}
$$
Here the second line uses (26), including $A^m$.
In $\log(|Z||Z|_2)$ the powers of two in the multiplier
cancel exactly. The remaining multiplier costs at most
$(2\Lambda+o(1))n^2$ by (22). Since $m\le n$,
(27) makes the resulting upper bound negative for large
$H$, contradicting $|Z||Z|_2\ge1$.

## 4. Smaller or reducible degrees

For a linear or split quadratic $F$, the failure of the
dyadic inequality in (23) gives a rational root $b/c$ of
reduced height at most $H$ with $|\eta-b/c|_2\le H^{-93}$.
Indeed the leading coefficient has dyadic norm at least
$1/H$ and the product has at most two distance factors.
The height assertion follows from the rational root test,
first removing any powers of $X$.

Take $n=4\lceil\log H/4\rceil$. By the second line of (25)
all terms of positive order at $b/c$ have strictly higher
valuation than the constant term, so
$\nu_2(\Delta_n(b/c))=\nu_2(a_0)=5n^2+o(n^2)$ is finite.
The nonzero integer $Z=c^{\deg P_n}P_n(b/c)$ would give
$$
 0\le\log(|Z||Z|_2)
     \le (1+U_0+\Lambda-5\log2+o(1))n^2 <0 .
$$
The last inequality follows from
$(37/8)\log2-197/96>1$. A nonzero constant cannot have
small real absolute value. This proves (23).
