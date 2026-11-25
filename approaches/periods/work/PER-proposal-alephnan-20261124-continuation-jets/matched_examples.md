# Finite squarefree endpoints and a coefficient-rank obstruction

Use $y=u-1$, $f(u)=F(u/(2-u))$ and $W(X)=P(0,X)$ as in the [direct matching theorem](matched.md). Write $H(P)$ for the maximum absolute coefficient in the monomial basis $y^i X^j$. The following finite certificates meet the exact degree, height and Taylor conditions at their own indices.

| Degree cap $s$ | Taylor order $M$ on both $P$ and $P_X$ | Height bound | Certified indices | Largest-index $H(P)$ | Its endpoint degree |
| --- | --- | --- | --- | ---: | ---: |
| 65 | $\lfloor19n/12\rfloor$ | $e^{7n/10}$ | every $4\le n\le15$ | 31,127 | 65 |
| 76 | $\lfloor3n/2\rfloor$ | $e^{627n/1000}$ | every $4\le n\le19$ | 146,783 | 76 |

At $4\le n\le10$ the same form meets both parameter triples. The certificate gives two forms per index at $11\le n\le15$. At $s=76$ the $n=19$ form is $(1+y)$ times the $n=18$ form, so they have the same endpoint. The earlier [degree-65 certificate](confluent.md) covers $n=3$. Neither finite sequence settles the quadratic test, which requires suitable endpoints at unbounded indices.

## Construction and exact verification

The [data file](matched_examples.json) encodes integer forms
$$
 u^a(X-1)^e\prod_{j\in I}\big(A_j(X)+yB_j(X)\big)
 + t\,u^b(1-y)^w\prod_{v=0}^4(1-X^{2^v})^{c_v},
 \qquad u=1+y.
$$
Each record gives $[a,e,I,b,w,(c_v),t]$. Indices in $I$ start at zero and may repeat. The factor table stores $A_j,B_j$ in ascending powers of $X$. The tangent factors satisfy $A_j(1)=B_j(1)=1$ and $A_j'(1)-B_j'(1)=18$. Since $f(u)=1-u/18-4u^2/225+O(u^3)$, each has a zero of order at least two on the parametrized curve. Differentiating a product in $X$ costs at most two of these guaranteed orders. The second summand supplies a different endpoint while retaining the prescribed Taylor zeros. The search tried products of sparse tangent factors, varied the factors to reduce coefficient height, and tested both signs of the second summand.

The [standard-library replay](matched_examples.py) independently expands each displayed polynomial in the required centered basis. For $j\ge1$ it obtains
$$
 [u^j]f(u)=2^{-j}\sum_{i=1}^j {j-1\choose i-1}{(-1)^i\over(2i+1)^2}
$$
from $F(z)=\sum_{i\ge0}(-z)^i/(2i+1)^2$. It multiplies the truncated series with integer coefficients after clearing a common denominator, substitutes in the expanded $P$ and $P_X$, and finds their first nonzero coefficients. It compares $H(P)$ with the exact floor of the appropriate exponential using rational Taylor bounds. For each positive-leading primitive endpoint it records the full coefficient list, height, coefficient length $\sum_i|W_i|$, and the content and sign of the original endpoint.

At the specified prime the leading coefficient is a unit and the primitive endpoint and its derivative are coprime modulo that prime. If there were a repeated factor over $\mathbb Q$, a primitive integer factor of positive degree would remain nonconstant after reduction and would divide both reductions. This certifies squarefreeness. The last two data intervals enclose the primitive endpoint and its derivative at $G$ with denominator $10^{30}$. They use the exact [ENC-0001 enclosure](../../../enclosures/README.md), first rounded outward onto a $2^{-256}$ grid. At $n=15$ in the degree-65 family the two Taylor orders are $24,23$, and the squarefree prime is 2. At $n=19$ in the degree-76 family the orders are $29,28$, and the squarefree prime is 7.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched_examples.py
~~~

## A necessary rank for a squarefree endpoint

**Proposition 1.** Let $P\ne0$ have bidegree at most $(n,s)$ over $\mathbb Q$. Suppose its first $k+1$ ordinary $X$-derivatives, counting $P$ as derivative zero, all vanish to order at least $M$ after $y=u-1$, $X=f(u)$. If the coefficient matrix $([y^iX^j]P)_{i,j}$ has rank $r\le k+1$, then
$$
 (X-1)^{\max(0,M-n)}\ \mid\ P(y,X).
$$
In particular, once $M\ge n+2$, a nonzero squarefree endpoint requires coefficient rank at least $k+2$. For the two parameter triples above with $k=1$, this already holds at every $n\ge4$.

**Proof.** By changing a rational basis for the row space of the coefficient matrix, write
$$
 P=\sum_{j=1}^r p_j(y)Q_j(X),\qquad
 v_1<\cdots<v_r,\qquad v_j=\operatorname{ord}_{X=1} Q_j,
$$
where $p_j\ne0$ and $\deg p_j\le n$. Row reduction in increasing powers of $X-1$ gives these distinct orders. Form the $r$ by $r$ matrix with entries $Q_j^{(a)}(X)$ for $0\le a<r$. Its Wronskian determinant has order
$$
 d=\sum_{j=1}^r v_j - r(r-1)/2
$$
at 1. After removing the lowest powers of $X-1$, the leading determinant is a product of the leading coefficients and the Vandermonde in $v_1,\ldots,v_r$. This follows because the falling factorial polynomials of degrees $0,\ldots,r-1$ are monic. The cofactor for row $a$, column 1 has order at least $d-v_1+a$, by taking the sum of the valuation lower bounds in each determinant product. A negative lower bound is harmless.

Evaluating at $X=f(u)$ preserves all finite orders at 1 because $f(u)-1$ has a simple zero. Cramer's rule for $p_1(y)$ now gives
$$
 \operatorname{ord}_{u=0}p_1(u-1)+d\ \ge\ M+d-v_1.
$$
The leftmost order is at most $n$, so $v_1\ge M-n$. Every $Q_j$ is divisible by $(X-1)^{v_1}$. This proves the assertion for the whole bivariate polynomial. In particular, any length-$k+1$ decomposition into pure $X$ profiles with polynomial coefficients in $y$ encounters this obstruction.

## Two profiles with bounded degree in the first variable

**Proposition 2.** Fix $s,D$. Suppose
$$
 0\ne P(y,X)=p(y)U(y,X)+q(y)V(y,X),\qquad \deg p,\deg q\le n,
$$
where $U,V$ have bidegrees at most $(D,s)$. There exists a constant $K(D,s)$ such that the lesser of the two matched orders of $P,P_X$ is at most $n+K(D,s)$, uniformly over the coefficients. This includes the two-summand construction above with each summand subject to the stated degree cap in $X$, as in the certificates. All tangent factors and scalar polynomials may vary with $n$ within the displayed bounds. Each tangent factor has positive $X$ degree, so the cap on the first summand bounds their number.

**Proof.** For fixed bidegree, the orders at zero of nonzero polynomials evaluated at $(u-1,f(u))$ have a finite maximum $J(D,s)$. The map on the finite-dimensional polynomial space is injective by functional transcendence of $f$. The nested kernels obtained by imposing successive Taylor coefficients must eventually have dimension zero, since their intersection is zero. Functional transcendence here concerns a germ: with $v>0$, $vF(v^2)=\int_0^v (\arctan x)/x\,dx=(\pi/2)\log v+O(1)$ at infinity. In a polynomial identity the term with largest power of $v$, then largest logarithmic power, cannot cancel. The rational change of variable between $u$ and $z$ is invertible.

If $p$ and $T=VU_X-V_XU$ are nonzero, eliminate $q$ using
$$
 VP_X-V_XP=pT.
$$
The left side has order at least the lesser matched order. The right side has order at most $n+J(2D,2s)$, giving the claim. A single nonzero profile has matched order at most $n+J(D,s)$ already by evaluating $P$. In the remaining case $T=0$ with $U,V\ne0$, their ratio is in $\mathbb Q(y)$ because its $X$ derivative is zero in characteristic zero. Remove the contents in $\mathbb Q[y]$ of the $X$-polynomial coefficients. The resulting primitive profiles are associates over $\mathbb Q[y]$ by Gauss's lemma, so $P=g(y)H(y,X)$ with $\deg g\le n+D$ and $H$ of bidegree at most $(D,s)$. This gives the uniform bound $n+D+J(D,s)$. These bounds show that the witnessed construction cannot persist to unbounded indices at any fixed $M/n>1$ bounded away from 1.

## A smaller explicit cutoff for binomial products

Suppose now that $P$ is a product of monomial binomials with a pure $y$ polynomial, $\deg_y P\le n$, $\deg_X P\le76$, and $W\ne0$ is squarefree. Then $\operatorname{ord}_{u=0}P(u-1,f(u))\le n+5$. Thus even the zeroth Taylor condition excludes this product class in the degree-76 test at every $n\ge12$.

For a binomial vanishing at $(y,X)=(-1,1)$, its analytic germ there, after removing a unit, has the form $(1-u)^p f(u)^q-1$ for integer exponent differences $p,q$. Order at least two forces $q=-18p$, where $p\ne0$. The quadratic coefficient in $p\log(1-u)+q\log f(u)$ is $-137p/900\ne0$. Its order is exactly two. Such a mixed binomial costs at least 18 in $X$ degree and at least one in $y$ degree. At most four of them can each add one to the total Taylor order in excess of the $y$ degree. A pure $X$ binomial vanishing at $X=1$ adds one more, and two of these would give a repeated endpoint root at 1. All other factors contribute at most their $y$ degree. This cutoff and Propositions 1–2 impose no height assumption.
