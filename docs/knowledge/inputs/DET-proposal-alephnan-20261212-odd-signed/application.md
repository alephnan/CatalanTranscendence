# A simultaneous quadratic estimate

Use the [pencil and odd-prime theorem](proof.md) and the
[dyadic sum and estimates](dyadic.md). All heights here
are maximum absolute coefficients.

**Corollary 2 (conditional, rung none).** Assume the following
two real estimates through the positive multiples of four,
$$
 \begin{aligned}
 \log\|\Delta_n\|_1&\le (U+o(1))n^2,\qquad U=-\tfrac14\log2,\\
 \log|\Delta_n(G+h)|&=(-D+o(1))n^2
                  \qquad (h\in\mathbb C,\ |h|\le e^{-4.321n}),\\
 D&=\frac{\log2}{16}+\frac{27}{32}\log\frac92
       +\frac{25}{32}\log\frac65-\frac3{16}\log\frac43 .
 \end{aligned}                                                       \tag{20}
$$
Here $\|\cdot\|_1$ is coefficient length. The second estimate
is uniform and includes nonvanishing. Then for all nonzero
$F\in\mathbb Z[X]$ of degree at most two and sufficiently
large height $H$ at least one strict inequality holds,
$$
                 |F(G)|>H^{-71},\qquad |F(\eta)|_2>H^{-125}.         \tag{21}
$$

These real hypotheses are consequences of
`DET-20261212.real-edge` and `DET-20261212.real-edge-length`,
[#165, Theorems 1 and 2, (4), (7)](https://github.com/alephnan/CatalanTranscendence/blob/d0dd6f497d508739e12088699e8448bc1471e63d/approaches/determinants/work/DET-proposal-alephnan-20261212-real-edge/proof.md),
at `d0dd6f497d508739e12088699e8448bc1471e63d`, pending
independent review. The stability exponent there is
$\gamma=4.32060142\ldots<4.321$. No conditional result
from that proposal is assumed. The change from
[its test at $(107,188.2)$](https://github.com/alephnan/CatalanTranscendence/blob/d0dd6f497d508739e12088699e8448bc1471e63d/approaches/determinants/work/DET-proposal-alephnan-20261212-real-edge/application.md)
comes from replacing the odd-prime input by Theorem 1.

## 1. The tradeoff

Put $m=\deg\Delta_n\le n$ and
$$
 \phi(s)=5-(11-s)_+^2/24,\qquad
 q=16.43,\qquad t=10.97 .
$$
The [rational comparisons](replay.py) give
$$
 \begin{aligned}
  q\cdot4.321&<71,\qquad q t\log2<125,\\
 D-U+(\phi(t)+\phi(0))\log2-2\Lambda-1/q&>0.000055.                \tag{22}
 \end{aligned}
$$
Without the $1/q$ term, at $t=11$ the left side of the
last line is $0.060946005\ldots$.

Suppose (21) fails, first for a quadratic irreducible over
$\mathbb Q$. Write $A$ for the leading coefficient and
$n=4\lceil q\log H/4\rceil$. The two complex roots are at
least $1/|A|$ apart by the nonzero integer discriminant.
Thus the nearer root $\alpha$ satisfies
$|G-\alpha|\le2|F(G)|\le 2H^{-71}$. By (22) it is in
the disk in (20) for all large $H$. This gives
$\Delta_n(\alpha)\ne0$, hence
$Z=\operatorname{Res}(F,P_n)\in\mathbb Z\setminus\{0\}$.
The other root $\alpha^*$ satisfies
$|A|\max(1,|\alpha^*|)\le2H$ by the elementary root bound.
Therefore
$$
  \log|Z|\le m\log(2H)+2\log|f_n|+(-D+U+o(1))n^2 .                  \tag{23}
$$

## 2. The dyadic pair

Let $\beta_j$ be the two roots over $\overline{\mathbb Q}_2$.
Choose $a'_j\ge\max(0,-\nu(\beta_j))$ with
$\sum a'_j=\nu(A)$. This is possible because the minimum
coefficient valuation of $F$ is nonnegative and the
minimum valuation is additive on products by reduction.
Define $s_j=(\nu(\eta-\beta_j)+a'_j+1)/n$, allowing infinity.
Since $\nu(\eta)=-1$, $s_j\ge0$. Failure of (21) gives
$$
       \sum s_j=\frac{\nu(F(\eta))+2}n\ge t
$$
for large $H$ by (22). For each $k\le m$ the corresponding
term of the Taylor expansion at $\eta$ has valuation, after
adding $m a'_j$, at least
$$
       5n^2+(s_j-11)nk+6k^2-O(n\log(n+2))
$$
by (19) and $m a'_j\ge k a'_j$. The minimum over
$k\ge0$ gives the bound $\phi(s_j)n^2-O(n\log(n+2))$,
also at infinity by using the constant coefficient alone.
Concavity and monotonicity give
$\phi(s_1)+\phi(s_2)\ge\phi(t)+\phi(0)$. Consequently
$$
     \nu(Z)\ge 2\nu(f_n)+(\phi(t)+\phi(0)+o(1))n^2 .
$$
In $\log(|Z||Z|_2)$ the dyadic scale of $f_n$ cancels.
Equations (1), (22) and (23) contradict $|Z||Z|_2\ge1$.

## 3. Remaining degrees

A constant cannot violate (21). For a linear or split
quadratic $F$ violating it, the dyadic norm of the leading
coefficient is at least $1/H$. Some rational root $b/c$ in
lowest terms therefore has $|\eta-b/c|_2\le H^{-62}$ and
$\max(|b|,|c|)\le H$ by the rational root test, treating
zero separately. Now take $n=4\lceil\log H/4\rceil$.
The last bound of (19) shows that every positive-order
Taylor term at $b/c$ has strictly higher valuation than
the constant term. Thus $\nu(\Delta_n(b/c))=5n^2+o(n^2)$
is finite. The nonzero integer $Z=c^m P_n(b/c)$ satisfies
$$
 0\le\log(|Z||Z|_2)\le
          (1+U+\Lambda-5\log2+o(1))n^2 ,
$$
whose leading rate is negative. This proves (21).
The argument gives no degree exclusion for $G$ by itself.
