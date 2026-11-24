# The diagonal kernel and an everywhere nonzero shifted remainder

Let $F(z)=\sum_{k\ge0}(-1)^k u_k z^k$, with $F(1)=G= L(2,\chi_{-4})$, and use the two weights $w,hw$ and exterior measure $\sigma$ from [the sign lemma](weights.md). All three coefficient polynomials $A,B,C$ below have degrees at most $n\ge1$ over $\mathbb Q$. Put $R(z)=A(z)+B(z)F(z)+C(z)F(z)^2$ and
$$
p(x)=x^nB(-1/x),\qquad q(x)=x^nC(-1/x),\qquad g=p+qh.
$$
The equations through order $n$ determine $A$ uniquely from $B,C$. For $r=n+1+k$, $k\ge0$,
$$
[z^r]R=(-1)^r\int_0^1 x^k g(x)\,xw(x)\,dx. \tag{1}
$$
All function identities at $z>0$ below use analytic continuation of the Stieltjes integrals from $0<z<1$.

## 1. Exact rank and exterior orthogonality for the original diagonal

Consider the [diagonal problem](../PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md) $R(z)=O(z^{3n+2})$. Its coefficient matrix after elimination of $A$ has $2n+1$ rows. In (1) use all columns for $p$ and the columns of $q$ of degrees $0,\ldots,n-1$. This square minor is $D(x)\ne0$ in [the sign lemma](weights.md), with $m=n+1$, $l=n$ and $a(x)=x$. Reversal and coefficient signs are invertible rational changes. Thus there is a unique triple up to scale, and $q$ has degree exactly $n$. In particular one can normalize by $C(0)=1$ at **every** index. The three coefficient polynomials have no common root: the origin is excluded by $C(0)\ne0$; dividing a common nonzero factor $z-\alpha$ out over $\mathbb C$ produces a degree-at-most-$(n-1)$ solution of the same order. That triple and $z$ times it would be independent in the original kernel. Consequently the specialization at $z=1$ is a nonzero polynomial in $X$.

**Root theorem.** The reversed $q(x)=x^nC(-1/x)$ has $n$ distinct real roots and at most one root in $[0,1]$.

Indeed $g$ is real analytic on $(0,1)$ and is orthogonal to $1,\ldots,x^{2n}$ for the positive measure $xw(x)\,dx$. It is not identically zero: otherwise $h=-p/q$ is rational, whereas $h(x)\sim 4M\sqrt{x}$ at zero. There are at least $2n+1$ interior sign changes. Otherwise multiplying by the polynomial of degree at most $2n$ formed from the sign-changing zeros would give a nonzero integral of fixed sign, contrary to (1). Choose $2n+1$ distinct sign-changing zeros and let $W$ be their monic product. On $E$,
$$
d\tau(t)=\frac{t}{W(t)}\,d\sigma(t)>0.
$$
For complex $z$ off the exterior cuts and the zeros of $W$, interpolation at the nodes of $W$ gives
$$
\frac{p(z)+q(z)h(z)}{W(z)}
  =\int_E \frac{q(t)}{z-t}\,d\tau(t). \tag{2}
$$
For detail, the degree-$2n$ interpolant of $p+qh$ on these nodes is zero. In $z^{\vphantom1}q(z)/(z-t)$ the polynomial part has degree $n$ and so cancels on subtracting its interpolant. The interpolation remainder of $1/(z-t)$ is $W(z)/[(z-t)W(t)]$. Apply this under (1) of the sign lemma by first truncating $\sigma$ and passing to the limit. Each original evaluation of $h$ converges absolutely and the final integrand at infinity has order $O(|t|^{-n-3/2}(1+\log |t|))$ against Lebesgue measure.

For $z=iY$, $Y\to+\infty$, (1) of the sign lemma yields $h(iY)=O(\sqrt{Y}(1+\log Y))$: bound the density separately on $|t|\le Y$ and $|t|>Y$, using $|iY-t|\ge\max(Y,|t|)$. The left of (2) is $o(Y^{-n})$. The moments of $q\,d\tau$ through $n-1$ are absolutely integrable, since even $|t|^{2n-1}d\tau$ has integrable tails. Expanding its Cauchy transform at $iY$ through $Y^{-n}$ therefore gives
$$
\int_E t^j q(t)\,d\tau(t)=0,\qquad j=0,\ldots,n-1. \tag{3}
$$
The little-oh remainder at the last order follows by dominated convergence using $|iY/(iY-t)|\le1$.
If $q$ had fewer than $n$ distinct real roots of odd multiplicity, their monic product would have degree below $n$ and its product with $q$ would have fixed sign on the support, contradicting (3). Thus all $n$ roots are real and simple. If two belonged to $[0,1]$, taking $q$ divided by the two corresponding linear factors as test polynomial would again give a strictly positive integral. This proves the claim.

For the [border of PR #29](../PER-proposal-alephnan-20261124-pade-large-prime-content/border-bound.md), the quadratic coefficient vanishes precisely when $q(-1)=0$. The point $-1$ is on the left exterior support, so real-rootedness alone does not resolve that border. The [principal-branch zero theorem](zeros.md) bounds the excess Taylor order and all possible exceptional zeros together. The exact order and nonzero **value** at $G$ remain open in general.

## 2. A shifted family with quantitative nonvanishing at every positive argument

Impose $C(0)=0$ and $R(z)=O(z^{3n+1})$. This is a different family, with one fewer vanishing equation. Its columns in (1) are exactly $1,\ldots,x^n,h,\ldots,x^{n-1}h$. Write $N=2n+1$. The first $N-1$ rows of the nonsingular matrix $D(x)$ have rank $N-1$. Thus the kernel is one-dimensional and its next coefficient $T=[z^{3n+1}]R$ is nonzero. We claim that
$$
(1+z)^{-N}<\frac{R(z)}{T z^{3n+1}}<1\qquad(z>0). \tag{4}
$$
In fact the exact ratio is $D(x/(1+zx))/D(x)$, where each argument denotes the function of $x$ used for $a$ in the sign lemma.

To see this, put $d\alpha=xw(x)\,dx$. The coefficient identity (1) gives
$$
R(z)=(-1)^{n+1}z^{n+1}\int_0^1\frac{g(x)}{1+zx}\,d\alpha(x).
$$
The row of moments against $g$ vanishes in orders $0,\ldots,N-2$. Therefore the ratio of the integral in this formula to $\int x^{N-1}g\,d\alpha$ equals the ratio of two determinants with these same first $N-1$ rows. Their last row tests are $1/(1+zx)$ and $x^{N-1}$, respectively. The cofactor vector is proportional to the unique nonzero coefficient vector of $g$. In the multiple integral for the numerator determinant multiply each node row of the test-function alternant by $1+zx_i$. Its columns become $(1+zx_i)x_i^k$ for $0\le k<N-1$, followed by 1. The new alternant is $(-z)^{N-1}\Delta(x)$ by column operations. The integrand for the denominator has test-function alternant $\Delta(x)$. The Taylor sign of $T$ is $(-1)^{n+N}$. The powers and signs cancel, giving the claimed ratio. By (3) of the sign lemma it is the expectation of $\prod_{i=1}^N(1+zx_i)^{-1}$ for a positive measure supported on distinct nodes in $(0,1)^N$. Both inequalities in (4) are strict.

At $z=1$ the specialized polynomial $P(X)=A(1)+B(1)X+C(1)X^2$ thus satisfies $P(G)\ne0$. Its degree is at most two. Scaling the entire rational triple so that this specialization is a primitive integer polynomial with positive highest nonzero coefficient gives the same scaling to $T$. With $H=\|P\|_1$, the arithmetic quantity $H|T|$ controls the exact [DET-0001 score](../../../determinants/README.md):
$$
2^{-(2n+1)} H|T| < H |P(G)| < H|T|. \tag{5}
$$
In particular $n^{-2}\log(H|P(G)|)$ and $n^{-2}\log(H|T|)$ have the same liminf and limsup, also in the extended reals. Both normalization and real nonvanishing in (5) are unconditional. A subsequence with $H|T|\to0$ would exclude exact degree two. Conversely $\liminf n^{-1}\log(H|T|)>2\log 2$ would obstruct the shifted family. Neither arithmetic estimate follows from uniqueness.

## 3. What remains after integral normalization

First clear denominators and content in the *full* triple, so its polynomial coefficients are jointly primitive integers. Let $d$ be the positive gcd of its three evaluations at 1, let $H_0$ be their $\ell^1$ norm, and use $T_0$ for its first nonzero Taylor coefficient. Write $L_s$ for the lcm of the odd positive integers at most $s$. Then
$$
D=L_{6n+3}^2 L_{3n+1}^2,\qquad DT_0\in\mathbb Z\setminus\{0\},\qquad
H|P(G)|>\frac{H_0}{2^{2n+1} D d^2}. \tag{6}
$$
Indeed $r=3n+1$. Each $F$ coefficient through order $r$ is cleared by $L_{2r+1}^2$. Every $F^2$ term in $T_0$ has index $k\le r-1$ because $C(0)=0$. Its odd denominators before squaring have sum $2k+2$, hence the smaller is at most $k+1\le r$, the larger at most $2r+1$. This proves integrality. Now $H=H_0/d$ and $|T|=|T_0|/d$, giving (6). A large coefficient in an unnormalized cofactor vector cannot substitute for a bound on $H_0/d^2$. Formula (6) gives a falsifiable sufficient obstruction using exclusively integer matrix data.
