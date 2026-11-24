# Two proposed transfers of the finite seeds

The [degree-31 and degree-65 targets](trace.md) prescribe nonconstant polynomials $S(X)$ modulo 5 with $S(0)\ne0$. The target index is $n'=5n+2$ and the order is $M'=\lfloor19n'/12\rfloor$. Neither of the two operations below propagates the published seeds at that order.

**An affine substitution from the digit section.** With $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$ there is an exact identity
$$
 F(z)=H(z)+\frac{z^2}{25} F(z^5),\qquad
 H(z)=\sum_{j\not\equiv 2\ (5)}\frac{(-z)^j}{(2j+1)^2}\in\mathbb Z_{(5)}[[z]].
$$
Pulling back an old seed at $z^5$ using a polynomial approximation $h$ to $H$ substitutes $25z^{-2}(X-h(z))$ for its old $X$. At the endpoint $z=1$ this substitution is identically zero modulo 5 whenever $h$ is regular there with $5$-integral value. Clearing $z$ powers and endpoint-unit denominators gives a nonzero constant multiple of $S(0)$ in the reduction. The resulting polynomial has a unit coefficient, so division by a common power of 5 cannot restore the prescribed positive degree. The same calculation covers the local normalization $g_k=25^kF$ after substituting back to the original $X$. This is an obstruction in the raw endpoint lattice.

There is also an arithmetic cost to matching the mask over $\mathbb Q$. If $U(y)/V(y)$ with integral $U,V$ and $V(-1)\ne0$ agrees with $H(u/(2-u))$ through degree $T-1$, every odd prime $q\ne5$ up to $2T-1$ has $q^2\mid V(-1)$. At $r=(q-1)/2$ the retained coefficient of $H$ has valuation $-2$, every lower coefficient is $q$-integral, and the change $z=u/(2-u)$ has $q$-unit linear coefficient. The $u^r$ coefficient of $VH$ must be integral. The prime number theorem and $|V(-1)|\le(\deg V+1)H(V)$ give $H(V)\ge\exp((4+o(1))T)/(\deg V+1)$. This bounds the mask denominator; common factors may cancel in a resulting form. [Prime number theorem](https://dlmf.nist.gov/27.2)

**Taking a fifth power and selecting every fifth $X$ coefficient.** Define $\mathcal C(\sum b_a(y)X^a)=\sum b_{5a}(y)X^a$. Then $\mathcal C(P^5)(0,X)\equiv S(X)\pmod 5$. Its bidegree is exactly $(5\deg_y P,\deg_X P)$, since the leading coefficient in either variable survives taking a fifth power and selecting the terms of $X$-degree divisible by 5. In characteristic zero the selected value is the coefficient of $X^0$ in $P(u-1,X)^5$ modulo $X^5-f(u)$, where $f(u)=F(u/(2-u))$. This coefficient can have much smaller order than $P(u-1,f(u))^5$.

| Seed index $n$ and target | Contact after selection | Maximum contact after multiplying by an in-box factor | Required $M'$ |
|---|---:|---:|---:|
| 2, degree 31, height 2 | 0 | 2 | 19 |
| 2, degree 65, height 4 | 0 | 5 | 19 |
| 12, degree 31 or 65 | 0 | 5 | 98 |
| 62, degree 65 | 40 | 42 | 494 |

At $u=0$ one reduces $P(-1,X)^5$ modulo $X^5-1$. For the [two first-index seeds](finite.md) the constant coefficients are $28750$ and $-250$. In the first case $P(-1,X)$ reduces to $6-4X-X^2-X^4$. In the second it equals $X(X^{18}-1)^2$, giving $2-\binom{10}{5}$. The [second-index certificates](witnesses-12.json) give $61295346679687500$ and $-310178574243164062500$. For the [third-index certificate](binomial-62.md), write $P(u-1,X)=\sum_{i=0}^4 X^iJ_i(u)$ modulo $X^5-f(u)$. The five $J_i$ vanish through degree 7. Their degree-8 coefficients modulo 101 are $(67,65,90,17,64)$. The constant coefficient of their cyclic fifth power at $X^5=1$ is 90 modulo 101, proving exact order 40.

In each case the allowed extra $y$ degree is at most two. The two degree-31 and degree-65 seeds at $n=12$ have actual $X$ degrees 30 and 64. At $n=2$ the actual degrees are 31 and 64, and at $n=62$ the actual degree is 65. Thus an admissible nonzero multiplicative correction is independent of $X$ or has $X$ degree at most one, as appropriate. In the latter case the [positive moment bound](linear-height.md) limits its contact to $2\cdot2+1=5$. These orders concern rational matching, including when the displayed coefficients vanish modulo 5.

**Every later index from the height-4 seed.** Let $P$ be the degree-64 form at $n=2$, $m=5^j$ for $j\ge1$, and $n_j=(5m-1)/2$. Set $G_b(X)=X(1-bX^{18}+X^{36})$, so $P(-1,X)=G_2(X)$. Selecting every $m$th coefficient of $P^m$ gives $G_{\binom{2m}{m}}$ at $y=-1$, as $\gcd(18,m)=1$ and only the terms indexed $0,m,2m$ survive. Its value at $X=f(0)=1$ has exact 5-adic valuation three. For $m=5$ it is $-250$. For $m\ge25$, after cancelling multiples of 5, the ratio of the central binomial coefficients at $m$ and $m/5$ is $\prod_{1\le i\le m,\ 5\nmid i}(1+m/i)\equiv1\pmod{625}$. The quadratic and higher products vanish modulo $m^2$, and pairing $i,m-i$ makes the sum of the reciprocals zero modulo $m$.

Successive applications of $T(P)=\mathcal C(P^5)$ also have zero contact. Here $T(G_b)=G_{B(b)}$ with $B(b)=b^5+20b^3+30b$, by extracting the middle coefficient of $(1-bt+t^2)^5$. Starting at $b=2$, the first iterate is 252. Every later iterate is congruent to 252 modulo 625 because $252\equiv2\pmod{125}$ and $5\mid B'(b)$. Thus every iterated value $2-b$ again has valuation three. Both constructions have exact bidegree $(2m,64)$ and retain the original endpoint modulo 5. A final multiplicative correction in the degree-65 box has $y$ degree at most $(m-1)/2$ and $X$ degree at most one. The positive moment bound limits its contact to $m<\lfloor19n_j/12\rfloor$. The same conclusion allows intermediate factors depending only on $y$, since $T(V(y)P)=V(y)^5T(P)$ and their accumulated degrees count toward the final allowance. Intermediate updates depending on $X$ can change the specialization recurrence.

**Corrections preserving the fiber at $y=-1$ modulo 5.** Every integral form $W$ of contact $M$ satisfies $(X-1)^{\lceil M/2\rceil}\mid W(-1,X)$ in $\mathbb F_5[X]$. Indeed $f(5t)\equiv1+t^2/4\pmod5$. In the term indexed $r>0$ of $F(5t/(2-5t))$, the scalar valuation is $r-2v_5(2r+1)\ge0$, with equality only at $r=2$. This follows from $r\ge(5^a-1)/2$ for $a=v_5(2r+1)$. Reducing $W(5t-1,f(5t))=O(t^M)$ proves the divisibility. In particular $M>2\deg_X W$ requires the entire fiber $W(-1,X)$ to vanish modulo 5. The prescribed endpoint $W(0,X)$ lies on a different fiber.

The two $n=2$ fibers have multiplicity exactly 2 at $X=1$ modulo 5. At $n=12$ the multiplicities are 10 and 12 for the degree-31 and degree-65 targets. These are below the respective next requirements 10 and 49. Since $T(P)\equiv P(y^5,X)\pmod5$ preserves the fiber at $y=-1$, arbitrary corrections divisible coefficientwise by 5 still cannot propagate these four seeds. The same conclusion holds for every update preserving this one fiber modulo 5. The $n=62$ fiber vanishes identically modulo 5, so this condition alone leaves that case open.

**Recombining all five sections.** Write $P(y,X)^5=\sum_{r=0}^4 X^r C_r(y,X^5)$. For both second-index seeds and the third-index seed, consider every sum $\sum_{r=0}^4 H_r(y,X)C_r(y,X)$ with rational polynomial multipliers such that each summand fits the next bidegree box. All five sections have $y$-degree $5n$; their $X$ degrees are $(d,d-1,d-1,d-1,d-1)$, with $d$ the actual $X$ degree of the seed. The replay certifies the first statement from the fifth power of the top $y$ row and the second by specializing $y=37$ modulo 1009, reaching all five a priori degree bounds. It tests the resulting multiplier basis $u^bX^a$ for $0\le b\le2$, $0\le a\le s-\deg_X C_r$.

| Seed | Number of multiplier columns | Taylor rows yielding a square minor | Determinant modulo 1009 |
|---|---:|---:|---:|
| $n=12$, degree 31 | 42 | 0 through 41 | 710 |
| $n=12$, degree 65 | 42 | 0 through 41 | 862 |
| $n=62$, degree 65 | 27 | 40 through 66 | 214 |

The entries are coefficients of $u^b f(u)^a C_r(u-1,f(u))$. Their denominators are units at 1009 through the rows tested. The nonzero minors rule out rational matching through these rows for every nonzero multiplier array, without a height restriction. This includes additive use of the four discarded sections of the same seed. A combination with individually overdegree summands and cancellation, or the introduction of forms from another family, is outside these rank tests. Run the [exact check](seed_transfer_check.py) with `python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/seed_transfer_check.py` from the repository root.
