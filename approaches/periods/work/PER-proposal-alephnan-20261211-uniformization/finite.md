# Finite places and reduced denominators

Use [the theorem's notation](proof.md#rate-check-and-theorem) and [differential recovery (9)](rigidity.md#differential-recovery). We prove the stronger integrality $Z\in x\mathbb Z[[x]]$ before taking the growing-prime limits. This step is essential even for a linear rescaling.

## A local obstruction to enlarging the parameter

For a prime $p$ use $\mathbb C_p$ and $|p|_p=p^{-1}$. Let $\mathcal M_R$ be the fraction field of the series converging on the closed disk of radius $R$ in the variable indicated, for $R$ in the value group. We call a germ overconvergent here if it lies in $\mathcal M_R$ for some $R>1$. In fact
$$
     f(z)\text{ is transcendental over }\mathcal M_R(z)
       \quad\text{for every }p\text{ and }R>1.                         \tag{10}
$$

**Odd primes.** At $j=(p^k-1)/2$ the finite identity
$$
 \sqrt{e_j}=\sum_{i=0}^j(-1)^i\binom ji/(2i+1)
$$
has just one term with denominator divisible by $p^k$, and that term has valuation $-k$. Hence the odd coefficients of $f$ in $w$ have unbounded $p$-adic size since $a\ne0$. The change $w=4z/(1+4z^2)$ and its inverse at zero have $p$-integral coefficients for odd $p$, so the same holds in $z$. The series converges on the open unit disk. Indeed the displayed identity gives at most polynomial growth for the odd coefficients. For the even ones use
$$
 \left(t(1-t)E^2(V/E)'\right)'=-E/(16\sqrt{1-t}),                     \tag{11}
$$
with derivatives in $t$, from (3). Both integrations cost at most one lcm through index $n$ in a prefix of degree $n$. All other factors and required unit inverses are $p$-integral.

A polynomial equation over $\mathcal M_R$ would, after clearing denominators, have analytic coefficients of bounded Gauss norm as the radius increases to 1 from below, and a leading coefficient of norm bounded away from zero. Multiplicativity of the Gauss norm would keep the norm of $f$ bounded there by comparing the highest power with the others. This contradicts unbounded coefficients. The Gauss norm here is $\max_n |c_n|_p r^n$ at radius $r$, multiplicative by scaling to radius one and reducing unit-norm series to nonzero polynomials over the residue field.

### The dyadic constant

Write $\rho=-\tfrac14\sum_{j\ge0}e_j\in\mathbb Q_2$. The binary digit sum $s_2(j)$ gives $v_2(e_j)=4j-2s_2(j)$ by Legendre's factorial formula. The rational differential equation and initial value give
$$
 \sqrt{1-t}\,(V(t)+\rho E)=-\frac{1-t}4\sum_{j\ge0}e_j(1-t)^j          \tag{12}
$$
as a dyadic germ at $t=0$. In detail the right side divided by the square root solves (3) with constant $\rho$, by the same recurrence as $h(v)$ and convergence around $1-t=1$. The analytic solution with fixed constant is unique.

We give the irrationality step so no conjecture about comparing real and dyadic values enters. Put $t=-16X$ in (12). If $\rho$ were rational, a fixed integer times $\operatorname{lcm}(1,\ldots,n)^2$ would clear the coefficient of $X^n$ on the left. This follows by (11) in $X$, whose right side becomes $E/\sqrt{1+16X}$, and the integral expansions of $E=\sum\binom{2n}n^2(-X)^n$, $\sqrt{1+16X}$, and their inverses. The real coefficient magnitudes are at most $16^{n}e^{o(n)}$ in the upper-exponent sense. Indeed the defining linear equation has no further singularities for $|X|<1/16$ and the chosen solution is regular at zero. By the prime number theorem the cleared integers have log size at most $(4\log2+2+o(1))n$ when nonzero. The right side has coefficient valuation at least $8n-O(\log n)$ since only $j\ge n-1$ enter and each term gains $4n$ from $16^n$. As $8\log2>4\log2+2$, these integers vanish eventually. This is impossible for the function $D$ on the left, which by substitution satisfies
$$
 X(1+16X)^2 D''+(1+16X)^2D'-4D=1+16X .
$$
A polynomial of positive degree $m$ would contribute a nonzero term of degree $m+1$ with multiplier $256m^2$, and a constant fails as well. Thus $\rho\notin\mathbb Q$.

### The dyadic homogeneous solution

In $z$, (12) gives
$$
 f(z)=(q-b\rho)E(z)-\tfrac14\left(a w\sum_j e_j w^{2j}
                                          +b v\sum_j e_j v^{2j}\right).
$$
Both sums with their prefactors are analytic throughout $|z|_2<2$ by the valuation formula, $|w|_2<1$, $|v|_2=1$. The coefficient $q-b\rho$ is nonzero. Thus failure of (10) would imply $E(z)$ algebraic over some $\mathcal M_R$ with $1<R<2$ after shrinking.

All conjugates over this field solve the same homogeneous equation by unique extension of the derivation. Their formal Puiseux expansions at zero are constant multiples of $E$. Indeed the repeated local exponent is zero and only one independent solution can be Puiseux, by subtracting the constant multiple and taking the lowest exponent. Here and below we use [Newton–Puiseux in characteristic zero](https://arxiv.org/pdf/math/9810142v3#page=1) for Laurent series over the algebraically closed field $\mathbb C_p$, without requiring convergence of the Puiseux series. Taking the norm gives $E^d\in\mathcal M_R$ for some positive integer $d$. This quotient of analytic series cannot have a pole anywhere on the closed disk. Away from zero its hypothetical $d$th root with negative Puiseux order would solve the homogeneous ODE at an ordinary point, which is impossible by the leading derivative. All other singularities have modulus 2 or are at infinity. This argument uses the embedding into local Laurent series at the point and its extension to the algebraic root. A pole-free quotient is analytic on the closed disk by the division argument below.

But
$$
 E(z)=\sum_{n\ge0}\binom{2n}n^2 z^{2n}(1+4z^2)^{-2n}
      \in1+4z^2\mathbb Z[[z]].
$$
At $n=2^k$, the coefficient of $z^{2n}$ has valuation exactly 2. The direct term has that valuation and all earlier terms acquire an extra factor of 4. For $E^d$ the same coefficient has valuation $2+v_2(d)$ since terms of degree $j\ge2$ in $E-1$ have valuation at least $2j+v_2(d)-v_2(j)>2+v_2(d)$. These coefficients do not tend to zero. This proves (10) also at 2.

## From meromorphy to integrality

For each fixed $p$ a finite lcm row gives only polynomial growth of the $p$-adic coefficient norms. Thus $T$ is analytic on the open unit disk. By (9), $W=P(Z)$ is a quotient of analytic functions there. It has no pole. Otherwise, extend the Laurent expansion at the pole to the field with the algebraic element $Z$ adjoined, using formal Puiseux series. The relation $P(Z)=W$ forces $Z$ to tend to one of $\pm i/2$. The recovered $Y$ is meromorphic in $T$, its derivatives, $x$ and $Z$, so is Puiseux there. Re-expanding in the uniformizer $1/w(Z)$ by formal ramified inversion contradicts (5) in the main proof. The recovered expressions have rational coefficients, so the differential identities at zero are identities of these fields at every $p$.

Here are two one-variable division facts used in this step. Rescale closed disks to radius one. In the algebra of series with coefficients tending to zero, normalize a nonzero series $A(X)$ to norm one and let $d$ be its last index of coefficient norm one, with that coefficient scaled to 1. Divide first by its monic truncation through $d$. Polynomial division does not increase norms of quotient or remainder, and therefore extends by continuity to convergent series. Repeatedly dividing the error from the omitted tail contracts by its norm $<1$, giving division by $A$ with remainder of degree below $d$. In particular dividing $X^d$ gives quotient of distance $<1$ from 1, a unit. Hence $A$ is a monic polynomial times a unit and every root of the polynomial is inside the closed disk. This proves that a pole-free quotient is analytic there, by cancelling its finitely many possible denominator zeros.

Second, if $A(0)=0$ and $A$ is nonconstant, the same division by $A(X)-U$, normalized as above with $U$ an independent unit-disk variable, works over the coefficient algebra of convergent series in $U$. Indeed $d>0$ and the leading coefficient is unchanged. Substituting $U=A(X)$ makes every convergent series in $X$ a combination of $1,X,\ldots,X^{d-1}$ over the series in $A(X)$. This is a finite module and the substitution is injective by the positive order. Thus the meromorphic field on a closed source disk is algebraic over the meromorphic field on the disk of its image radius, the Gauss norm of the map.

If any coefficient of $W$ had absolute value above 1, choose a closed disk of radius $r_0<1$ with $R=\|W\|_{r_0}>1$. By the two facts, $W$ is analytic there and $Y$ is algebraic over $\mathcal M_R(W)$, since (9) puts $Y$ in an algebraic extension of the source meromorphic field. Formally $Y=f(P^{-1}(W))$ on the branch at zero, and substitution by $W$ is injective. Hence $f(P^{-1})$ is algebraic over $\mathcal M_R$. At odd $p$, $P^{-1}$ has integral Taylor coefficients and integral inverse on the open unit disk. Thus $f(P^{-1})$ has unbounded coefficient norms by the same triangular argument used for $w$, contradicting the Gauss norm proof. At $p=2$ compose the resulting equation with $P(z)$ on a closed disk of radius $1<R'<\min(R,2)$. The composition is valid and injective since $\|P\|_{R'}=R'$ and $P$ has order one. This contradicts (10) there too. Hence $W$ has integral coefficients at every prime, and the rational Taylor series $Z=P^{-1}(W)$ lies in $x\mathbb Z[[x]]$.

## The growing-prime row cost

Write $Z=c x^r+\cdots$, $c\in\mathbb Z\setminus\{0\}$, and $E_Z=E(Z)$. For every fixed integer $j$ and all sufficiently large primes $p$,
$$
 p^2[x^{rp+j}]Y\equiv-ac[x^j]E_Z,\qquad
 p^2[x^{rp+j}]Y'\equiv-ac[x^j]E_Z'\pmod p.                         \tag{13}
$$
Negative indices mean zero. Coefficients of $Y$ below $rp$ are integral at such $p$. Indeed through degree $p+O(1)$ in $w$, the even column is integral by (11). The odd term at $w^p$ has residue $-a/4$ after scaling by $p^2$ by the finite sum for $\sqrt{e_j}$. Thereafter the ratio $\sqrt{e_n/e_{n-1}}=2n/(2n+1)$ at $n=(p-1)/2+\ell$ reduces to $(2\ell-1)/(2\ell)$ for fixed $\ell\ge1$. Thus the scaled residue block is $-a w^p F(w^2)/4$. In characteristic $p$, $w(Z)^p=4c x^{rp}+O(x^{rp+p})$. Differentiating gives the second congruence since $rp+j+1\equiv j+1$.

Take a polynomial equation $Q(x,Y,Y',T)=0$ over $\mathbb Q$ with $Q_T\ne0$ on this branch, using irreducibility after clearing denominators. It exists by finite linear descent on the now rational series. In the field of Laurent germs define
$$
           \Delta=-\frac{Q_Y E_Z+Q_{Y'} E_Z'}{Q_T}.
$$
At least one of the two implicit derivatives is nonzero. Otherwise differentiate the monic minimal polynomial over $\mathbb C(x,Y,Y')$ in each independent variable. Both resulting equations have lower degree in $T$, so their coefficients vanish by minimality, making $T$ algebraic over $\mathbb C(x)$. The independence in Lemma 2 of [rigidity](rigidity.md#differential-recovery) persists over the algebraic extension by $T$. Hence $\Delta$ is transcendental over $\mathbb C(x)$ and some fixed $j>0$ has $[x^j]\Delta\ne0$.

To justify (13) under the implicit equation, set $d=\operatorname{ord}_x Q_T$ and let $J$ be the truncation of $T$ before degree $M>d$. Substitute $J+x^M B$ for $T$ and divide the equation by $x^{M+d}$. The resulting constant equation in $B(0)$ is linear with nonzero coefficient. Replace $Y,Y'$ by their truncations strictly before $rp-1$. These are $p$-integral, leave the fixed initial jets unchanged, and give an implicit $p$-integral solution $\widetilde T$ by recursion for all large $p$. It agrees with $T$ through degrees $rp-O(1)$ since the division shifts by only a fixed power. Subtract the two polynomial equations. Terms quadratic in the differences start at order $2rp-O(1)$ even after division by $Q_T$. At the fixed offset only finitely many fixed Laurent coefficients of the implicit derivatives multiply input differences. The integral truncations and $\widetilde T$ contribute zero after scaling by $p^2$ and reduction. Thus
$$
 p^2[x^{rp+j}]T\equiv-ac[x^j]\Delta\ne0\pmod p
$$
for every sufficiently large prime. This uses the reduced row itself, so common factors cannot reduce the pole. At $rp+j$ each fixed lcm width supplies at most one $p$ and widths below $1/r$ supply none eventually. Also $p\nmid rp+j$. This proves the required cost in (1).
