# A rational pencil with the prescribed terminal points $X^2=2$

The following small example illustrates both geometric irreducibility and the residual repeated factor. Let $A(u)$ be the Taylor polynomial of $f(u)$ through degree four. Let $C(y,X,Z)=a(y)X+b(y)Z+c(y)$ be the degree-six Taylor truncation in $y$ of the horizontal initial coordinate, with $a(0)=1$ and $b(0)=c(0)=0$. Its exact coefficient recurrences follow from
$$
 (1-y^2)a'=a,\qquad (1-y^2)b'=b-a,\qquad 2(1+y)c'=-b .
$$
Consequently along the horizontal solution of any initial values $(x,z,0)$ one has $C=x+O(y^7)$. Use the rational polynomial
$$
 P=(X-A(u))^2(C^2-2)^2,\qquad Q=D^2P,\qquad E=P+KQ,
$$
with $D$ from [the pencil construction](pencil.md). A common rational scalar clears coefficients, without changing divisors over the indicated fields or Taylor orders. Neither $P$ nor $Q$ uses $K$.

On the actual Taylor branch at $u=0$, the order of $E$ is exactly 10. At $u=1$ along the full formal family $X^2=2$, $Z=Y$, $K=0$, its order is exactly 13 as an identity in $\mathbb Q(\sqrt2)[Y][[y]]$. For the latter assertion the input product has order at least 14. Differentiating twice loses at most two and $K$ vanishes to first order. The replay also checks the entire first 13 rows by interpolation on $7\times7$ rational initial pairs. Each row has degree at most six in the initial $X,Z$ (the third initial coordinate is fixed at zero). Reduction by $X^2-2$ at $Y=0$ gives a nonzero coefficient at row 13. At $u=0$ the replay uses the original odd-denominator series and the chain rule, independent of the endpoint recurrence.

At $y=1/2,Z=0$, $P$ keeps its full $X$-degree six and its gcd with $Q$ is one. Thus the generic $X$-resultant is nonzero. Also its leading $X$-coefficient is a nonzero polynomial in $y$ alone, so it has no positive-degree divisor solely in $Z$ over $\overline{\mathbb Q(y)}$. Hence $(P,Q)$ is a coprime pair there and $E=P+KQ$ is geometrically irreducible by Gauss's lemma applied to a primitive linear polynomial in $K$.

At $y=0$, for every $i\le6$, $(D^iP)(0)$ is divisible by $(X^2-2)^2$ because the displayed initial-coordinate approximation is constant through order six. At $Z=0$ the gcd of $P(0)$ and $(D^2P)(0)$ is exactly $(X^2-2)^2$. Here $P(0)=(X-A(1))^2(X^2-2)^2$ is independent of $Z$ and has full $X$-degree. Thus $J(P)=(X^2-2)^2$ over $\mathbb Q[X,Z,K]$. The residual linear polynomial in $K$ is geometrically irreducible. Its constant coefficient is $(X-A(1))^2$, coprime to $X^2-2$ because $A(1)=182123/198450$.

On the actual central branch $K=0$, the primitive positive-leading polynomial is $(198450X-182123)^2(X^2-2)^2$. Its ascending coefficients, height, $\ell^1$ norm and rational interval at $G$ are recorded in [the exact output](output.txt). Only this final interval specializes the constructed rational polynomial at the real Catalan constant.
