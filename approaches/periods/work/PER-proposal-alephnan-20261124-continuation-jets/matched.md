# Direct Taylor matching of endpoint derivatives

Write $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$, $f(u)=F(u/(2-u))$, and $y=u-1$. Thus $f(1)=G$. For $P\in\mathbb Z[y,X]$ write $P^{[a]}=\partial_X^a P/a!$ and $W=P(0,X)$. Every derivative here is divided only by a fixed factorial. All coefficient heights below are maximum absolute coefficient in the indicated monomial basis.

**Theorem.** Fix $s\ge k+1$, $\lambda>0$ and $b=k+1$ with $b\lambda<s+1$. Put $H_j=\sum_{i=1}^j1/i$ and
$$
 c=\frac{2\lambda^2\sum_{a=0}^k H_{s-a}+b\lambda\log2}{s+1-b\lambda},
 \qquad L=\lambda\log(3+\sqrt8)-\log4 .
$$
For each $h>c$ and all sufficiently large $n$ there are integer forms $P$ of bidegree at most $(n,s)$, height at most $e^{hn}$, and $W\ne0$, satisfying
$$
 P^{[a]}(u-1,f(u))=O(u^{\lfloor\lambda n\rfloor}) \qquad(0\le a\le k).
$$
Every form satisfying these conditions, with or without nonzero endpoint, obeys
$$
 |W^{[a]}(G)|\le \exp((h-L)n+o(n))\qquad(0\le a\le k).
$$
The bounds are uniform over the forms for fixed parameters. If $G$ is algebraic of degree $d$ with primitive minimal polynomial $A$ and $L>dh$, then $A^{k+1}\mid W$ in $\mathbb Z[X]$ for every such form at every sufficiently large index. The threshold may depend on the hypothetical $G$ and $d$.

## Counting simultaneous Taylor equations

The integer matrix has $bM$ rows for $M=\lfloor\lambda n\rfloor$ and $(n+1)(s+1)$ columns. Divided differentiation adds only integral factors bounded by $2^s$. Row $r$ for the $a$th derivative uses powers of $f$ up to $s-a$. A common odd denominator for this row is
$$
 D_j(r)=\prod_{v=1}^j\operatorname{lcm}_{\rm odd}\{m\le (2r+j)/v\}^{2},\quad j=s-a .
$$
In a product of $j'$ coefficients of $F$ with total index at most $r$, the odd denominator bases sum to at most $2r+j$; their $v$th largest divides the corresponding lcm. Substitution $z=u/(2-u)$ is integral at odd primes. The prime number theorem gives $\log D_j(r)=4H_jr+o(r)$ for fixed $j$. The two-adic denominators of $[u^r]f(u)^j$ are bounded by a constant independent of $r$, by the dyadic coefficient estimate in the [high-power construction](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/dyadic.md). Integer translation to $(u-1)^i$ preserves this clearing. Archimedean row entries are bounded by $C_s 2^n$ because $[u^r]f(u)^j$ are bounded: $f$ is analytic on $|u|<2$, including the closed unit disk.

For fixed $c<h_0<h$, feed integer coordinate vectors in $[0,\lfloor e^{h_0 n}\rfloor]$ to the cleared rows. The logarithm of the largest fiber is at least
$$
 \big[(s+1-b\lambda)h_0-2\lambda^2\sum_{a=0}^kH_{s-a}-b\lambda\log2+o(1)\big]n^2 .
$$
Indeed each row output ranges through at most $1+O_s(n e^{h_0n}2^nD_j(r))$ integers. Subtract two inputs in the same fiber, then divide the difference by the largest common power of $y$ of its coefficient polynomials in $X$. This preserves every Taylor condition since $u-1$ is a unit at $u=0$. It only shifts rows of the integer coefficient array and makes the endpoint nonzero.

## A conformal estimate for the actual endpoint

The positive moment integral for $F$ continues $f$ to $\mathbb C\setminus[2,\infty)$. Let $x=3-\sqrt8$, let $v$ vary in the unit disk, and set
$$
 u(v)=\frac{8v}{(1+v)^2},\qquad a(v)=\frac{x(1+v)^2}{(1-xv)^2}.
$$
This map into the slit plane has $u(0)=0$, $u(x)=1$; for example $1-u(v)/2=((1-v)/(1+v))^2$. Direct algebra gives
$$
 (u(v)-1)a(v)=\frac{v-x}{1-xv},\quad |a(v)|\le1,\quad a(x)=1/4 .
$$
For the middle inequality, on the unit circle $x|1+v|^2\le |1-xv|^2$ follows from $(1-x)^2=4x$; apply the maximum principle. The first function displayed on the right is a disk automorphism. Consequently $a(v)^n(u(v)-1)^i$ has modulus at most one for $0\le i\le n$.

Fix $x<\rho<1$. On $|v|\le\rho$ the function $f(u(v))$ is bounded independently of $n$. Thus $a(v)^n P^{[a]}(u(v)-1,f(u(v)))$ is bounded by $O_{\rho,s}(n e^{hn})$ there and has a zero of order at least $M$ at zero. Dividing by $v^M$ and using the maximum principle bounds its value at $v=x$ by $O_{\rho,s}(n e^{hn})(x/\rho)^M$. Divide by $a(x)^n$ and then let $\rho\uparrow1$ after the upper limit in $n$. This proves the advertised exponent. The same exponent holds for each fixed derivative in $u$: apply Cauchy's formula on $|v-x|=1/n$, where the factors $a(v)^{-n}$ and $v^M$ differ in modulus from their values at $x$ by bounded factors. The local inverse has nonzero derivative.

At a hypothetical algebraic $G$, $W^{[a]}(G)$ has one fixed algebraic denominator, since the degree is bounded by $s$. Its other $d-1$ conjugates have size at most $\exp(hn+o(n))$. A nonzero algebraic norm would have absolute value bounded below by a fixed positive constant, whereas the product upper bound is $\exp((dh-L)n+o(n))$. This proves simultaneous vanishing. Separability and Gauss's lemma give the divisibility assertion, including after primitive normalization.

## An explicit quadratic test with degree at most 76

Take $d=2$, $s=76$, $k=1$, $\lambda=3/2$ and $h=627/1000$. The strict inequalities follow from $c<0.625013<0.627$ and $L/2>0.628913-0.000001>0.627$. The [rational replay](matched_check.py) verifies the stronger strict numerical bounds it reports without floating-point comparisons. The existence statement covers both matched derivatives and nonzero $W$. A squarefree nonconstant $W$ at arbitrarily large indices excludes a quadratic $G$. So does an infinite subsequence in which $W$ has no squared irreducible quadratic factor. No such subsequence is established by the counting or analytic estimates.

The additional Taylor equations are part of this degree-76 test. They give structured integer matrices against which to test squarefreeness. Without a Taylor requirement, a direct box argument in the coefficients of any quartic gives nonzero $W$ with $\max(|W(G)|,|W'(G)|)\ll H^{-3/2}$ and height at most a parameter $H$: partition the two bounded ranges of size $O(H)$ into squares of side $C H^{-3/2}$, and compare with $(H+1)^5$ inputs. That argument also leaves squarefreeness open. It does not supply the Taylor conditions above.

The displayed counting bounds by themselves cannot exclude degree $d\ge2$ by demanding $k=\lfloor s/d\rfloor$ and forcing a positive-degree divisor of degree $d(k+1)>s$. Indeed $db\ge s+1$ and every $H_{s-a}\ge1$, so $d c>2\lambda^2$. Also $L<2\lambda^2$ for every positive $\lambda$: completing the square bounds $L/\lambda^2$ by $\log^2(3+\sqrt8)/(4\log4)<1$. Thus $L>dh$ cannot hold at terminal multiplicity with these estimates. This calculation locates the limitation of the estimates; it does not bound the best attainable individual forms.
