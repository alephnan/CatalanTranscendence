# Which rank or multiplicity estimate could finish the argument?

Fix $d,k$ and parameters verifying (3) of [Theorem 2](multiplicity.md) and $h>c$. At each index let $V_n$ be the rational linear span of $P(0,X)$ from **all** forms with the specified bidegree, height and Taylor order. The short forms form a finite set; the span is taken after specialization. Theorem 1 shows $V_n\ne0$ eventually. If $G$ had degree $d$, Theorem 2 would give, for all sufficiently large $n$,
$$
 V_n\subseteq A(X)^{k+1}\mathbb Q[X]_{\le s-d(k+1)}.
$$
A negative degree bound here denotes the zero space. Thus an infinite sequence of indices with $\dim V_n>\max(0,s+1-d(k+1))$ would exclude degree $d$. A weaker, factor-sensitive test suffices: at infinitely many indices exhibit short endpoint polynomials whose gcd has no $(k+1)$st power of any irreducible degree-$d$ factor. For $k=1$ a single nonzero squarefree endpoint at each such index suffices. No all-index rank or squarefreeness theorem for these short vectors is asserted.

### An unconditional short endpoint rank estimate

With $D=2H_s\lambda^2+\lambda\log2$ as in Theorem 1, the counting argument gives
$$
 \liminf_{n\to\infty}\dim V_n\ge s+1-\lambda-D/h .
$$
Indeed choose $c<h_0<h$. By (3) of [the construction](forms.md) the number of kernel vectors of height $B=\lfloor e^{h_0n}\rfloor$ is at least $\exp(((s+1-\lambda)h_0-D+o(1))n^2)$. Group them by their first $i$ coefficient rows in $y$. Differences of any two forms in a group are divisible by $y^i$. After division the difference remains an allowed Taylor kernel vector since $y=-1$ at the Taylor origin, and it has height at most $2B\le e^{hn}$. Its endpoint is the difference of the two next rows. Hence all possible next rows of the group lie in a translate of $V_n$. Projection to $r=\dim V_n$ independent coordinate positions is injective on this translate, giving at most $(2B+1)^r$ possible next rows. Starting from the empty prefix this bounds the total by $(2B+1)^{r(n+1)}$. Compare logarithms and take $h_0\uparrow h$. In particular the guaranteed codimension is $O_{\lambda,h}(\log s)$ for fixed $h,\lambda$ and large $s$. It is a bound for the short space itself. The unrestricted full-rank tests below are a different assertion.

### Good reduction and the cost of a congruence lift

If a short form has $P(0,X)$ congruent to a nonzero constant modulo an odd prime $p$ not dividing the leading coefficient of $A$, then $A$ does not divide that endpoint over $\mathbb Q$. This is Gauss's lemma for primitive $A$ followed by reduction modulo $p$. Taking $p\to\infty$ avoids needing the unknown leading coefficient. To quantify one sufficient lifting condition, suppose $s+1$ short forms at an index have independent endpoint coefficient rows over $\mathbb Q$, all at rate $h_0<h$. Their determinant $\Delta\ne0$ has $\log |\Delta|\le ((s+1)h_0+o(1))n$ by (1). At least one prime $n<p<C n$ misses $\Delta$ when $C>1+(s+1)h_0$ is fixed and $n$ is sufficiently large, by the prime number theorem. Solve a system over $\mathbb F_p$ for the constant endpoint row and lift its multipliers to integers between 0 and $p-1$. Their linear combination still has height at most $e^{hn}$ and the required Taylor order. Thus the actual additional cost is a factor at most $(s+1)Cn$ **when independent short outputs are given**. Rank of the unrestricted Taylor kernel over $\mathbb F_p$ alone bounds neither the size of its lifts nor the short output rank.

If the integral endpoint polynomial is *exactly* a nonzero constant, $|R(1)|\ge1$. The finite tail bound in Theorem 1 gives $1\le 2(s+1)(n+1)2^s B 3^n 2^{-M}$. An exact rational right inverse with integral coefficients and constant endpoint can therefore require exponentially greater height than a modular solution. The replay checks finite full ranks without treating them as estimates for short lifts.

### Why differentiating through the degree does not close the proof

Suppose all mixed partials of total order less than $j$ vanish, expand $P(y,X)=\sum_r y^r P_r(X)$. Fix $j\le\lfloor s/d\rfloor$ and $n\ge j$. For each $0\le a\le j$, $P_{j-a}$ is divisible by $A^a$. Its contribution at order $y^j$ after evaluation on the analytic branch is
$$
 (A'(\alpha)f'(1))^a B_a(\alpha),\qquad
 \deg B_a\le s-da .
$$
These coordinates are independently available in the unrestricted space of rational bidegree polynomials with the lower jets zero: take $P=\sum_{a=0}^j y^{j-a} A(X)^a B_a(X)$. The $\mathbb Q$-dimension of all resulting order-$j$ coefficients is
$$
 D_j=\sum_{a=0}^j\min(d,s-da+1).
$$
Indeed evaluation of such $B_a$ has dimension $\min(d,s-da+1)$ in $K$; $A'(\alpha)f'(1)$ is transcendental over $K$. At $j=\lfloor s/d\rfloor$ this simplifies to **$D_j=s+1$**, also for $d=2$ and either parity of $s$.

Take a rational basis of these real directions. Among integer coefficient vectors of height $H$ in a box there are $(H+1)^{D_j}$ distinct sums in an interval of length $O(H)$. Subtract adjacent sums to obtain nonzero values $O(H^{-(D_j-1)})$ at arbitrarily large heights for $D_j\ge2$. Consequently a lower estimate valid for *all* forms in this space cannot have a height exponent smaller than $D_j-1$. In the centered basis the real jet bound has exponent $h-L$ and the coefficient height exponent is $h$. An unrestricted lower bound as strong as the Dirichlet threshold would still require $L>D_j h$ for this comparison to force a zero with a strict exponential margin. At the terminal order $D_j=s+1$ and $h>D/(s+1-\lambda)$ imply $D_j h>D>L$, so the guaranteed inputs fail that test, even for $d=2$. This obstruction invokes the supplied height bound, not a universal impossibility for specially chosen shorter forms. Similarly, the proved short-rank bound alone cannot meet the sufficient algebraic exclusion threshold at (3): that would need $\lambda+D/h<d(k+1)$, whereas $D>L$, (3) and $C_{dk}\ge k$ imply the opposite. The [covolume theorem](covolume.md) establishes that the leading logarithmic loss is real in the saturated lattice for every fixed $\lambda>1$. It does not determine the projections of its short directions.

The real reciprocal argument $z\mapsto1/z$ sends $t$ to $1-t$ and fixes $t=1/2$. It gives no second endpoint here. Pulling the one equation back by $t=v^r$ gives $r$ preimages but also decomposes $P(v,X)=\sum_{i=0}^{r-1}v^i P_i(v^r,X)$. The Taylor equations separate by the exponent modulo $r$ and evaluations at those preimages are the finite Fourier transforms of the same original endpoint vectors (up to nonzero fixed powers of a chosen root). Counting these as $r$ additional independent conditions on one original polynomial would overstate the information available. Other substitutions or inequivalent values remain open.
