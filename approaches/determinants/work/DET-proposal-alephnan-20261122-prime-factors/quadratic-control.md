# The determinant estimates can hold at every real quadratic irrational

Fix any real number $\xi$ of exact degree two over $\mathbb Q$. Let $\rho=278.376313578$, $\eta=54.68745$ and $B_p=(\prod_{p\le\ell\le2p,\ \ell\ {\rm prime}}\ell)^2$. We construct a different polynomial for each sufficiently large prime $p$. The threshold may depend on $\xi$.

**Theorem.** There are primitive, positive-leading polynomials $R_p\in\mathbb Z[X]$, irreducible over $\mathbb Q$, with all of the following properties.

1. $\deg R_p=53p$.
2. $R_p\in\mathbb Z[B_p X]$ and $\gcd(R_p(0),B_p)=1$. Every root at every prime $\ell\mid B_p$ has $v_\ell\le-2$, with $v_\ell(\ell)=1$.
3. $R_p(\xi)\ne0$ and $\sup_{|z-\xi|\le e^{-\rho p}}|R_p(z)|\le e^{-\eta p^2}$, even for complex $z$.

These imply all four polynomial hypotheses (a)–(d) in Litsey v7, Proposition 2.2, with $\xi$ as the target. In particular, if $p^2\nmid b$ then $v_p(a/b)>-2$ for nonzero integers $a$ and positive $b$, so $R_p(a/b)\ne0$. The constant term handles $a=0$. For every fixed algebraic argument the nonvanishing is eventually automatic, by the leading-coefficient condition in the [prime-factor proof](proof.md). The construction establishes an obstruction to deducing a quadratic exclusion from these properties alone. [Litsey v7, Proposition 2.2](https://hexagonmath.org/pdf/2610.00187v7)

## Two accurate integer linear forms

Write $A(X)=a_2X^2+a_1X+a_0$ for the primitive minimal polynomial of $\xi$, with $a_2>0$, and $\xi'$ for its other root. There is $c_\xi>0$ such that $|\xi-u/v|\ge c_\xi/v^2$ for every rational $u/v$, $v>0$. Indeed $|v^2 A(u/v)|\ge1$. If $|u/v-\xi|\le1$, the other factor $|u/v-\xi'|$ is at most $1+|\xi-\xi'|$. For points at distance greater than one take $c_\xi\le1$.

Consecutive regular continued-fraction convergents $h_j/k_j$ of $\xi$ have determinant $\pm1$ and $|k_j\xi-h_j|<1/k_{j+1}$. Both facts follow from the two-term recurrence for adjacent columns. Substituting the next complete quotient $t$ gives $\xi=(t h_j+h_{j-1})/(t k_j+k_{j-1})$ with $t k_j+k_{j-1}> k_{j+1}$. The quadratic lower bound therefore gives $k_{j+1}<k_j/c_\xi$. Take the first denominator at least $T=2^{16p}$ and the one immediately after it. Write the two columns as $(h_1,k_1),(h_2,k_2)$. Each denominator is in $[T,c_\xi^{-2}T]$, and each linear error is less than $T^{-1}$. [Waldschmidt, *Continued Fractions*, §§1–2](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ContinuedFractionsOujda2015.pdf)

Take $p>3$ and abbreviate $B=B_p$. Choose $s\in\{0,1,2\}$ with $3\nmid A(s)$. Such an $s$ exists since $A\bmod3$ is nonzero of degree at most two. By the Chinese remainder theorem prescribe

$$
(a,b)\equiv(1,0)\pmod B,\qquad (a,b)\equiv(s,1)\pmod3 .
$$

The two convergent columns form an invertible matrix modulo $3B$. Choose $0\le u,v<3B$ whose combination $(a,b)=u(h_1,k_1)+v(h_2,k_2)$ has those residues. They cannot both be zero, so $b>0$. This gives the simultaneous bounds

$$
0<|b\xi-a|\le6B/T,\qquad 0<b\le 6B c_\xi^{-2}T.
$$

The product of primes $p<\ell\le2p$ divides $\binom{2p}{p}\le4^p$, so $B\le p^2 16^p\le e^{3p}$ eventually. Hence for all sufficiently large $p$ we have $|b\xi-a|\le e^{-5p}$ and $b\le e^{16p}$. This construction uses only a fixed quadratic and elementary inequalities.

## Irreducibility and the whole interval

Set $m=53p$, $L(X)=bX-a$, and form

$$
W_p(X)=L(X)^m+3\big(B^2 A(X)\big)^p,\qquad
R_p=W_p/c_p,\quad c_p=\gcd_j|[X^j]W_p|>0 .
\tag{7}
$$

Its degree is $m>2p$ and the leading coefficient is positive. Both $L(X)$ and $B^2 A(X)=a_2(BX)^2+a_1B(BX)+a_0B^2$ belong to $\mathbb Z[BX]$. The constant coefficient of $W_p$ reduces to $(-1)^m$ modulo every prime dividing $B$. Thus $c_p$ is coprime to $B$ and division by it preserves the full grading. At any $\ell\mid B$, substitution of a value of valuation greater than $-2$ leaves a unit constant term plus terms of positive valuation.

To prove irreducibility, translate by $s$. Modulo 3 we have $W_p(X+s)\equiv b^m X^m$, with $3\nmid b$. Its constant coefficient is

$$
(bs-a)^m+3\big(B^2 A(s)\big)^p\equiv 3\big(B^2 A(s)\big)^p\not\equiv0\pmod9 .
$$

It is divisible by 3. Eisenstein's criterion at 3 proves irreducibility over $\mathbb Q$, which translation and scalar normalization preserve. Equivalently, a factorization of its primitive part would reduce to two positive-degree monomials modulo 3, since both leading coefficients are units. Both constant coefficients would then be divisible by 3, contradicting the displayed congruence.

At $\xi$, (7) gives $R_p(\xi)=L(\xi)^m/c_p\ne0$. For $|z-\xi|\le e^{-\rho p}$, the bounds for $L(\xi)$ and $b$ give $|L(z)|\le e^{-4p}$ eventually. Also $|A(z)|\le C_\xi |z-\xi|$ when $|z-\xi|\le1$, for example with $C_\xi=a_2(1+|\xi-\xi'|)$. Thus $|B^2 A(z)|\le e^{-260p}$ eventually. Since $c_p\ge1$,

$$
|R_p(z)|\le e^{-212p^2}+3e^{-260p^2}\le e^{-\eta p^2}
$$

for all sufficiently large $p$. This proves the theorem.

At the second conjugate the added term in (7) also vanishes. The resultant has an exact expression

$$
\operatorname{Res}(A,R_p)
=\frac{(a_2a^2+a_1ab+a_0b^2)^m}{c_p^2}\in\mathbb Z\setminus\{0\}.
\tag{8}
$$

Indeed $(b\xi-a)(b\xi'-a)=b^2A(a/b)/a_2$, so (8) follows from the product formula. This displays the conjugate contribution that makes the small value at $\xi$ consistent with degree two.

One can even realize these examples by a locally integral pencil with the same matrix dimensions. Write $R_p(Y/p^2)=r_0+\cdots+r_mY^m\in\mathbb Z[Y]$. Use an $m$-square matrix with first row $(r_0+r_1Y,r_2Y,\ldots,r_mY)$, and with entries $-Y$ on the subdiagonal and $1$ on the diagonal of the remaining rows, zero elsewhere. Expansion in the first row gives the stated polynomial. Adjoin an identity block of size $5p$ and substitute $Y=p^2X$. The resulting $58p$-square pencil has unit determinant at $X=0$ modulo $p$. The Catalan moment entries in Litsey's pencil impose additional structure beyond these properties.

## An exact example

The replay takes $\xi=\sqrt2-1$, $A=X^2+2X-1$, $s=0$ and $p=5$. Here $B=1225$, $m=265$, $c_p=1$, and

$$
a=8006164032385344606837489651,\qquad
b=19328589789568366320247760575 .
$$

The signed resultant in (8) is $(-15610174)^{265}$. Reducing the expanded polynomial modulo $A$ and taking its quadratic norm gives the same integer. On the disk $|z-\xi|\le2^{-278p}$ the exact rational checks give $|L(z)|<2^{-4p}$ and $|B^2 A(z)|<2^{-112p}$. For the first bound use $|(a+b)^2-2b^2|/(a+2b)$ as an upper bound for $|L(\xi)|$. For the second, $2\xi+2<4$ gives $|A(z)|\le5|z-\xi|$. Consequently $|R_p(z)|\le2^{-110p^2}$ there. This disk contains the real interval of radius $e^{-\rho p}$ and $110\log2>\eta$. This finite check is on the quadratic control, at its own prime index.

For the polynomial record at $G$, ENC-0001 gives $1/2<G<1$. The example's $W_p$ is increasing there because $m,p$ are odd, $b>0$ and $A'(x)=2x+2>0$. Its values at $1/2$ and $1$ give the sign-separated rational interval in the certificate. The target polynomial $A$ has ascending coefficients $(-1,2,1)$, height 2, length 4 and $1/4<A(G)<2$. The certificate encodes the control's whole ascending coefficient vector, height, length and endpoints by exact integer expressions. The expanded form can be printed with `replay.py --expand`. [Certificate](certificate.json) · [Replay](replay.py) · [ENC-0001](../../../enclosures/README.md)
