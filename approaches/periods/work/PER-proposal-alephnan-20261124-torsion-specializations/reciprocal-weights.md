# Reciprocal real specializations at all even weights

Fix a positive algebraic $x\ne1$, put $t=\log x$, $u=2x^2/(1+x^2)$, and let $u'=2-u$. At **all sufficiently large even weights** one can select one value from each pair $f_{2s}(u), f_{2s}(u')$ so that the entire selected sequence is linearly independent over $\overline{\mathbb Q}$. Among all weights $s\ge1$, there is at most one for which both values are algebraic. These are statements about a fixed pair of real arguments. One of the two fixed arguments supports a linearly independent subsequence at a set of weights of upper natural density at least $1/2$. The exceptional argument $x=1$ makes every reciprocal difference zero.

In the opposite direction, if the weight $2s$ is fixed and the rational arguments are allowed to vary, the values in every neighborhood of $1$ span an infinite-dimensional space over $\overline{\mathbb Q}$. The same holds modulo any specified finite-dimensional space, including the span of $1,G,\pi^2$. These conclusions use the real continuation described in the [weight-two calculation](real-neighborhood.md).

## Polynomial formula

Let $T_j(x)=\sum_{k\ge0}(-1)^k x^{2k+1}/(2k+1)^j$ for $0<x<1$. For all $x>0$ continue $T_1(x)=\arctan x$ and $T_{j+1}(x)=\int_0^x T_j(a)\,da/a$. Then $T_{2s}(x)=x f_{2s}(u)$ and $T_j(1)=\beta(j)$. For $J_s(t)=T_{2s}(e^t)-T_{2s}(e^{-t})$ the weight-two identity gives $J_1(t)=\pi t/2$. For $s\ge2$, $J_s''=J_{s-1}$, $J_s(0)=0$, $J_s'(0)=2\beta(2s-1)$. Integration gives
$$
 J_s(t)=2\sum_{j=0}^{s-1}\beta(2s-2j-1)\frac{t^{2j+1}}{(2j+1)!}
       =\pi^{2s}P_s(t/\pi),\qquad
 P_s(Z)=[w^{2s-1}]\frac{\sinh(Zw)}{2\cos(w/2)}. \tag{1}
$$
Each $P_s$ is an odd rational polynomial of degree $2s-1$ with every odd coefficient strictly positive, including the linear coefficient. To check the generating formula, integrate $e^{zt}/(2\cosh t)$ on the real line for real $|z|<1$. Substitution $v=e^{2t}$ and Euler's beta integral give $\pi/(2\cos(\pi z/2))$. Expanding the geometric series on $t>0$ after pairing $t$ with $-t$ gives $2\sum_{m\ge0}\beta(2m+1)z^{2m}$. The finite geometric sums are dominated by a constant times $e^{-(1-|z|)t}$, and the positive Taylor degrees converge absolutely. Thus $\beta(2m+1)/\pi^{2m+1}$ is a nonzero positive rational. Multiplying the secant series by the hyperbolic sine gives (1). [Euler beta integral and reflection formula](https://dlmf.nist.gov/5.12)

## Two weights and rational dilations

The real number $R=t/\pi$ is transcendental by Gelʹfond–Schneider: if $R$ were nonzero algebraic, then $i/R$ would be algebraic and nonreal, but $x^{i/R}=-1$. For distinct positive integers $s,k$,
$$
 \frac{J_s(t)^k}{J_k(t)^s}=\frac{P_s(R)^k}{P_k(R)^s}
$$
is transcendental. The rational function on the right has order $k-s\ne0$ at zero because both polynomials have a simple zero there. A nonconstant rational function over $\overline{\mathbb Q}$ takes a transcendental value at $R$. The denominators are nonzero for real $R\ne0$. Thus at most one $J_s(t)$ is algebraic. If both reciprocal values were algebraic at a given weight, $J_s(t)$ would be algebraic by its definition.

For a fixed $s$, at $s$ distinct positive rational dilations $a$ the differences $J_s(at)$ are independent over $\overline{\mathbb Q}$. Indeed, after a common nonzero factor the coefficient matrix on $R,R^3,\ldots,R^{2s-1}$ is a Vandermonde matrix on the distinct $a^2$, multiplied by invertible diagonal matrices. These odd powers of the transcendental $R$ are independent. Inverting the system expresses $\pi^{2s-1}\log x$ as an algebraic linear combination of the $s$ differences. Taking $a=1,\ldots,s$ and $x=(\ell-b)/\ell$ over the independent rational numbers in the [real neighborhood theorem](real-neighborhood.md) preserves rationality of all the arguments and makes them tend to $1$. Baker's theorem then supplies infinitely many independent $\pi^{2s-1}\log x$. The same argument works with the centered congruence imposed there.

## Cofinal linear independence at fixed arguments

If $t$ and $\pi$ are algebraically independent, the $J_s(t)$ are independent over $\overline{\mathbb Q}$ by their nonzero homogeneous polynomials of distinct degrees in (1). Otherwise $K=\overline{\mathbb Q}(\pi,t)$ is a finite extension of $\overline{\mathbb Q}(\pi)$. Take a discrete valuation $v$ of $K$ above the pole of $\pi$. Such a valuation is obtained by taking a prime of the integral closure of the local ring at infinity. Its residue field is finite over the algebraically closed constant field, hence is $\overline{\mathbb Q}$; its restriction to nonzero constants is zero. Write $a=v(\pi)<0$, $b=v(t)$. If $b>a$, the term proportional to $\pi^{2s-1}t$ has uniquely least valuation $(2s-1)a+b$. If $b<a$, the term proportional to $\pi t^{2s-1}$ has uniquely least valuation $a+(2s-1)b$. In both cases the orders are distinct and negative for all sufficiently large $s$.

If $a=b$, let $r\ne0$ be the residue of $t/\pi$. The coefficient $P_s(r)$ is nonzero for all sufficiently large $s$. To see this, first suppose $r\notin i\mathbb Z$. The odd function $\sinh(rw)/(2\cos(w/2))$ has simple poles at $w=\pm\pi$, both of residue $-\sinh(\pi r)\ne0$. Subtract these two simple fractions. The remainder is holomorphic on $|w|<3\pi$, so its coefficient of $w^{2s-1}$ is $O_r((2\pi)^{-(2s-1)})$. The pole contribution is $2\sinh(\pi r)\pi^{-2s}$, and dominates. If $r=ih$ for an integer $h\ne0$, the quotient is a nonzero constant times
$$
 \sum_{j=1}^{|h|}(-1)^{|h|-j}\sin((j-1/2)w).
$$
This follows by the sine addition formula. In its odd Taylor coefficients the largest frequency dominates the smaller ones for all sufficiently large indices. This proves the assertion about $P_s(r)$. It follows that $v(J_s)=2s a$ throughout this tail.

In every case the cofinal sequence is independent. For the valuation argument, in a finite nontrivial algebraic linear combination of distinct pole orders the term of least order cannot cancel. Now take exterior products of the independent differences on each finite initial segment of that tail. Expansion by multilinearity gives a nonzero wedge of actual values choosing one from each reciprocal pair, since $x,x^{-1}$ are nonzero algebraic. Such choices form a finitely branching tree with nonempty levels of every finite depth. Choosing successively a branch with descendants of unbounded depth gives an infinite choice with all its finite prefixes independent. Of the two sides at least one occurs with upper asymptotic density at least one half. This proves the fixed-argument theorem.
