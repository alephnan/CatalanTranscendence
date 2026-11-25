# A global height bound for the actual polynomial

Take Litsey v7's design $(n,b,q,g,h)=(58,9,3,5,3)p$, $d=n-g=53p$, and $H=78p$. Use the rational pencil $\Delta_p(X)=\det(A^0+XL)$, the positive clearing integer $L_p=d!D_p$ in (3.5), the published polynomial $Q_p=L_p\Delta_p$, its positive content $C_p$, and the positive-leading primitive representative $P_p=\pm Q_p/C_p$. Throughout, $\|\cdot\|_1$ means the sum of absolute monomial coefficients. All logarithms are natural. The subscript distinguishes the clearing integer $L_p$ from the slope matrix $L$.

**Proposition.** At every positive index (also writing $p$ for a general index in this paragraph),

$$
 \log\|\Delta_p\|_1\le c p^2+O(p\log(2p)),\qquad c=1765\log 2<1223.405 .                                      \tag{1}
$$

The inequality is automatic for a zero polynomial. At each sufficiently large prime index the degree is exactly $53p$. In particular the *same* primitive polynomial satisfies

$$
 \|P_p\|_1\le (L_p/C_p)e^{cp^2+O(p\log p)},\qquad
 \max_{|x-G|\le e^{-\rho p},\ x\in\mathbb R}|P_p(x)|\le C_p^{-1}e^{-\eta p^2},
 \quad \rho=278.376313578,\quad\eta=54.68745 .                      \tag{2}
$$

The second inequality is the actual real interval from Litsey §8(d). We make no claim about the size of the content. Keeping the factors $C_p^{-1}$ can improve all the subsequent necessary conditions. [Litsey v7, (2.1)–(2.4), (3.5), §8(d)](https://hexagonmath.org/pdf/2610.00187v7) · [Degree, #17](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md)

## Simultaneous monomial row changes

The underlying upper row with index $r=g+s$, $0\le s<d$, has first-kind Chebyshev polynomial $T_s$ and companion $U_{s-1}$, with $U_{-1}=0$. For $1\le s\le g$ replace each other original row $g-s$ by its difference with row $g+s$. This leaves $g$ pure companion rows with the common multiplier $3$, up to signs. Keep the full upper rows, including their companions. The rational and slope moments are linear in these polynomial inputs. The first and companion polynomials have the same prefactor $(1-t)^h t^{C-1}$ and are evaluated at $1/t$, with $C=75p$. The slope uses the first polynomial alone. These facts follow directly from the mixed-moment formulas in the cited source and the signed-index convention $U_{-s-1}=-U_{s-1}$. [Pinned mixed-moment row definitions, §2](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) · [Original rational row reconstruction](../DET-proposal-alephnan-20261122-prime-factors/base_matrices.py)

Let $d\mu(t)=dt/(\pi\sqrt{1-t^2})$ on $(-1,1)$ and $\mu_k=\int t^k\,d\mu(t)$. The map

$$
 \mathcal H f(x)=\int\frac{f(x)-f(t)}{x-t}\,d\mu(t)
$$

satisfies $\mathcal H T_s=U_{s-1}$ for $s\ge0$. Indeed the two initial values are $0,1$ and the Chebyshev recurrence gives $\mathcal H T_{s+1}=2x\mathcal H T_s-\mathcal H T_{s-1}+2\int T_s\,d\mu$. The last integral is zero for $s\ge1$ by $t=\cos\theta$. In particular the upper triangular change from $T_s$ to $x^j$ produces pairs

$$
 (x^j,\mathcal H x^j),\qquad \mathcal H x^j=\sum_{k=0}^{j-1}\mu_k x^{j-1-k},\qquad \|\mathcal H x^j\|_1\le j .                    \tag{3}
$$

Use a second triangular change from $U_0,\ldots,U_{g-1}$ to monomials in the pure companion rows. Restoring the original determinant now costs only $3^g2^{\binom{d-1}2+\binom g2}$ in absolute value. This follows from the leading coefficients $1,1,2,4,\ldots$ for $T_j$ and $1,2,4,\ldots$ for $U_j$. The estimate uses no matrix inverse and applies even at singular specializations.

## Bounding the transformed entries

In Litsey (2.4), $|Z(i,j)|\le2$ up to $H$. The first rational moment array $M(i,j)$ is $O(1+\log H)$ uniformly. In the pinned defining recurrences the ordinary moments have $|m_i|\le2$. The minus boundary grows by at most $4/i$ per step of length two, and the plus boundary by at most $2/(i-1)^2$ at steps $i\ge2$. Advancing along a diagonal changes the sum by at most $2\sum_{v=1}^H1/v$. The initial values in that recurrence are bounded. These estimates can also be checked from the rational boundary sums. The slope moments $4 c_{(i-j)/2}$ in (2.3) have absolute value at most four.

Multiplication by $(1-t)^h$ costs at most $2^h$ in length and the column difference of order $q$ costs at most $2^q$. Equation (3) makes every transformed entry have polynomial length $O(n(1+\log H))2^{h+q}$, including the fixed companion coefficients. Bounding the determinant by $n!$ products of these lengths and restoring the triangular multiplier gives (1), since

$$
 \binom{d-1}2+\binom g2=1417p^2+O(p),\qquad n(h+q)=348p^2.
$$

For the *particular* $D_p$ defined in the proof of Litsey Proposition 3.4 we also use

$$
 \lambda_-:=29061/7\le\liminf_p p^{-2}\log L_p\le\limsup_p p^{-2}\log L_p<6393.       \tag{4}
$$

The lower bound is the odd-prime minorant in §4, (10) of the signed-conjugate package, before counting the positive dyadic contribution. It uses a conservative bound on the existing corank subtraction. The upper bound is Litsey Proposition 3.4 and $\log(d!)=o(p^2)$. These statements are specific to the published clearing, not to the smallest possible denominator. [Pinned lower-bound proof](https://github.com/alephnan/CatalanTranscendence/blob/8cc0c9f2d2b947b2f32ebc8a65ab0d7ed2729b31/approaches/determinants/work/DET-proposal-signed-conjugate-followup/proof.md) · [Litsey v7, Proposition 3.4](https://hexagonmath.org/pdf/2610.00187v7#page=14)
