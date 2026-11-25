# Sharp distances to complex roots of short integer polynomials

## The nearest roots

For each length bound $L$ below, let $\delta_L$ be the minimum of $|G-\alpha|$ over every complex root $\alpha$ of a nonzero integer polynomial of coefficient length at most $L$. There is no degree bound in this definition. Each listed minimum is attained by a unique real algebraic unit. The evaluation rank is the position of its normalized polynomial in the certificate ordered by $|P(G)|$.

| Length bound | Degree of nearest root | Side of $G$ | Certified distance $\delta_L$ | Evaluation rank |
|---:|---:|---|---|---:|
| 10 | 423 | Below | $2^{-73}<\delta_{10}<2^{-72}$ | 1 |
| 11 | 545 | Above | $2^{-79}<\delta_{11}<2^{-78}$ | 2 |
| 12 | 563 | Below | $2^{-86}<\delta_{12}<2^{-85}$ | 1 |
| 13 | 417 | Below | $2^{-95}<\delta_{13}<2^{-94}$ | 3 |

At length 11 the second-smallest evaluation gives the closest root. Its irreducible factor degrees modulo $2$ are $(17,262,266)$ and modulo $7$ are $(1,31,69,444)$. At lengths 10–12 these same roots are also closest among algebraic numbers whose primitive minimal polynomial has length at most $L$. At length 13 the two restrictions give different nearest roots. If the primitive minimal polynomial itself must have length at most 13, the unique closest root has degree 649 and lies above $G$ at distance between $2^{-94}$ and $2^{-93}$.

The nearest root under the defining-length bound is a zero of
$$
P=X^{419}+X^{355}-X^{350}-X^{306}-X^{256}-X^{243}-X^{178}
  +X^{174}+X^{80}+X^{28}+X^{22}+X^3-1.
$$
Exact division gives $P=(X^2-X+1)Q$. The irreducible monic $Q$ has degree 417, coefficient length 669, height 4 and squared coefficient norm 1,679. The length 13 of $P$ is the minimum over every nonzero integer multiple of $Q$, by the preceding-length comparison proved below.

To exclude every other root, remove any initial power of $X$ and choose the overall sign so the constant coefficient is positive. The extra root at $0$ is outside the isolation neighborhood. On $|z|\le 11/12$, each monomial derivative has absolute value at most $j(11/12)^{j-1}$. Consecutive terms have ratio $(11/12)(j+1)/j$, so the maximum occurs at $j=11,12$ and equals $12(11/12)^{11}<14/3$. For length at most $L$ at least one coefficient unit is constant, whence $|P'(z)|<(14/3)(L-1)$ when $L\ge2$.

Set $u=2^{-160}\lfloor 2^{160}G\rfloor$. The driver finds a real root in $D=\{z:|z-u|\le2^{-50}\}$ for every in-band candidate. This is also its only complex root in $D$. In fact the derivative check below and integration of $P''$ along a segment from $u$ give
$$
\left|\frac{P'(z)}{P'(u)}-1\right|<1 \qquad (z\in D).
$$
The real part of $P'(z)/P'(u)$ is positive throughout the disk. For distinct $z,w\in D$, the ratio $(P(z)-P(w))/((z-w)P'(u))$ is the average of this function on the line segment between them, so it also has positive real part. Thus $P$ is injective on $D$. Let $d$ be the upper bound for the nearest such root's distance. The closed complex disk of radius $d$ centered at $G$ lies inside $D$. The exact checks give $(14/3)(L-1)d$ below both the enumeration threshold and the normalized minimum for length at most $L-1$. By integrating the polynomial derivative on the line segment from $G$ to a root, any closer root would have a defining polynomial whose value at $G$ is within that band. A shorter defining polynomial is excluded by the preceding minimum. A defining polynomial of length $L$ occurs in the completed enumeration. Comparing the real isolating intervals of these unique complex roots excludes ties and proves the claimed minimum over arbitrary degrees. For the additional restriction on the length of the primitive minimal polynomial, the driver examines the same list in increasing root-distance order. It certifies the irreducible factor at each closer root, and checks the two global inequalities again at the distance of the first qualifying root.

## Accumulation at arbitrary coefficient length

In the open set $U=\{z:0<|z|<1\}$, let $Z_L$ be the roots of all nonzero integer polynomials of coefficient length at most $L$. Write $A'$ for the set of accumulation points of $A$ relative to $U$. For every integer $L\ge1$,
$$
(Z_{L+1})'=Z_L.
$$
To prove the inclusion in $Z_L$, take distinct roots tending to $z\in U$. Normalize their polynomials to have positive constant after removing any power of $X$. Bounded degrees would give only finitely many polynomials and roots, so pass to a subsequence of unbounded degrees tending to infinity. Write each polynomial as a sum of signed coefficient units ordered by exponent. After further subsequences the length and signs are fixed, and each exponent is constant or tends to infinity. At least one exponent diverges. Those terms tend to zero uniformly on a closed disk about $z$ contained in $U$. The fixed terms form a polynomial of length at most $L$ whose constant is positive. Taking the limit gives a zero at $z$.

Conversely, choose a polynomial $P$ of length at most $L$ and a root $\alpha\in U$. For $n>\deg P$, the polynomial $P+X^n$ has length at most $L+1$. On any sufficiently small circle around $\alpha$ with $P$ nonzero on its boundary, the monomial tends uniformly to zero. Rouché's theorem guarantees a zero of $P+X^n$ inside for all large $n$. Distinct exponents cannot give a shared zero $z\in U$, as that would require $z^n=z^m$ with $0<|z|<1$ and $n\ne m$. This yields distinct roots tending to $\alpha$.

It follows that $Z_L$ is relatively closed. A point of $U$ outside $Z_L$ has positive distance from $Z_L$, and each point of $Z_{L+1}\setminus Z_L$ is isolated at length $L+1$. Repeatedly taking accumulation points gives the empty set after exactly $L-2$ steps for $L\ge3$. Indeed $Z_2$ is empty, while $1-X-X^2$ has a root in $Z_3$. This is the Cantor–Bendixson rank inside the punctured open unit disk. For $L\ge k$, a root of minimum defining length $k$ lies in $Z_L^{(L-k)}\setminus Z_L^{(L-k+1)}$, with $Z_L^{(0)}=Z_L$. The [local covering theorem](local-geometry.md) identifies the same exponent $L-k$ in the number of small disks needed to cover nearby roots. The numerical certificates above identify the closest root to the particular point $G$ for the stated lengths.

## Roots of the minimum evaluations

Each sparse polynomial in the following table is irreducible over the rationals. It has a real algebraic unit $\alpha$ in a specified dyadic interval of width $2^{-160}$.

| Coefficient length | Exact degree of $\alpha$ | Position | Certified distance |
|---:|---:|---|---|
| 10 | 423 | Below $G$ | $2^{-73}<G-\alpha<2^{-72}$ |
| 11 | 386 | Below $G$ | $2^{-78}<G-\alpha<2^{-77}$ |
| 12 | 563 | Below $G$ | $2^{-86}<G-\alpha<2^{-85}$ |
| 13 | 649 | Above $G$ | $2^{-94}<\alpha-G<2^{-93}$ |

The coefficient list for each polynomial comes from the minimum certificate. The [root records](phase_roots.json) contain both rational endpoints as integer numerators over the common denominator $2^{160}$, together with the modular factor degrees used for that row.

**Irreducibility.** When $\Phi_6(X)=X^2-X+1$ divides a candidate, the driver removes this cofactor by exact monic division. Its zeros lie on the unit circle. The quotient is therefore the factor containing the isolated root, whose endpoint signs are checked again. The modular argument below certifies the remaining polynomial as the minimal polynomial. Its leading coefficient is $1$ and its constant is $\pm1$. A factorization over $\mathbb Q$ would be a factorization into monic integer polynomials by Gauss's lemma, so every factor degree would survive reduction at every prime. For each squarefree reduction, form all subset sums of its irreducible factor degrees, with multiplicities. The intersection over the recorded primes is exactly $\{0,d\}$ in each row. For example the length-12 degree multisets are $(1,31,65,466)$ in characteristic two and $(23,48,148,162,182)$ in characteristic three. This proves rational irreducibility and also shows the resulting algebraic integers are units.

To obtain the multisets, first check coprimality with the formal derivative. Iterating the $p$th power map modulo the remaining monic polynomial computes $X^{p^k}$. The polynomial $X^{p^k}-X$ has as roots exactly the elements of $\mathbb F_{p^k}$, all simple. Its greatest common divisor with the remaining factor therefore extracts the product of the factors of degree exactly $k$ after smaller degrees have been removed. The last remaining polynomial is irreducible once its degree is less than twice the next possible factor degree. The [finite-field replay](phase_factors.cpp) checks every exact division and that the degrees sum to the input degree.

**Isolation.** Let $u=2^{-160}\lfloor 2^{160}G\rfloor$, certified from the independent rational enclosure. The starting interval has endpoints $u\pm2^{-50}$ inside $(0,1)$. If $P(X)=\sum a_jX^j$, then $|P''(z)|\le\sum j(j-1)|a_j|$ throughout $D$, since $|z|<1$. Exact evaluation verifies $|P'(u)|>2^{-50}\sum j(j-1)|a_j|$, so the derivative keeps one strict sign. Opposite endpoint signs give a unique root. Dyadic bisection with integer Horner arithmetic gives the recorded interval. Comparing its endpoints with the enclosure for $G$ gives the distance and side in the table. The [driver](phase_roots.py) also checks a reducible squarefree polynomial with known factors and a repeated-factor control. Run it from this directory with standard-library Python and a C++20 compiler.

~~~sh
python -B phase_roots.py
~~~

For each reported unit the driver also verifies $(14/3)(L-2)|G-\alpha|<m_{L-1}$ using the certified upper distance and the preceding normalized minimum. A polynomial of length at most $L-1$ vanishing at $\alpha$ would, after normalization, contradict this minimum by integration from $\alpha$ to $G$. The unit therefore has minimum defining length exactly $L$. Equivalently, no nonzero integer multiple of its monic minimal polynomial has coefficient length less than $L$.

If $P(X)=\sum_j a_jX^j$ is a displayed monic defining polynomial and $Q$ is the certified minimal polynomial of degree $d$, its root has absolute logarithmic Weil height $h(\alpha)=\log M(Q)/d$. The removed cyclotomic cofactors have Mahler measure one, so $M(P)=M(Q)$. Jensen's formula, concavity of the logarithm and Parseval's identity give $M(P)^2\le\int_0^1|P(e^{2\pi it})|^2dt=\sum_j a_j^2$. Thus $h(\alpha)\le\log(\sum_j a_j^2)/(2d)$. The square norm of the short defining polynomial equals its coefficient length in each listed row.
