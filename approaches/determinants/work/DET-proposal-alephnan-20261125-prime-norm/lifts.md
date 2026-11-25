# Sharp lifting bounds at an algebraic target

Let $m=m_p$ with $m/p\to D>0$, fix $\rho>0$, and put $r=e^{-\rho p}$. Let $M=M_p\ge2$ be any integers with $\log M=O(p^2)$. A coefficient class modulo $M$ is *locally primitive* when for every prime dividing $M$, at least one of its $m+1$ coordinates is a unit at that prime. A representative has its coefficients in ascending powers. All estimates below refer to one fixed real algebraic irrational $\xi$ of any finite degree. The errors are uniform in the prescribed class. Neither modulus nor class has to be fixed as $p$ varies.

**Theorem 1.** For every $0<\tau\le\rho/2$ and every locally primitive coefficient class there exists a primitive irreducible $R\in\mathbb Z[X]$ of exact degree $m$ with positive leading coefficient in that exact class such that

$$
 \log\sup_{|z-\xi|\le r}|R(z)|\le\log M-D\tau p^2+o(p^2),\qquad
 \log\|R\|_1\le\log M+D\tau p^2+o(p^2).                         \tag{1}
$$

For large $p$ this gives $R(\xi)\ne0$. The supremum is over the complex disk. Taking the maximum, over locally primitive classes, of the minimum supremum norm of their primitive irreducible positive-leading representatives gives

$$
 \log(\max\min \|R\|_{\xi,r})=\log M-D\rho p^2/2+o(p^2).          \tag{2}
$$

The same formula holds for the real interval in place of the disk. If $\log M/p^2\to\gamma<D\rho/2-\eta$ and $\eta>0$, the construction gives, for each $\epsilon>0$ and all large $p$,

$$
 \|R\|_{\xi,r}\le e^{-\eta p^2},\qquad \log\|R\|_1\le(2\gamma+\eta+\epsilon)p^2 .    \tag{3}
$$

At a quadratic $\xi$ the joint height threshold in (3) is also optimal for unrestricted locally primitive classes, on the exponential scale. [Quadratic norm lower bound](sieve.md#sharp-joint-height-cost-in-degree-two)

## Consecutive approximants and exact congruences

Take the first regular continued-fraction convergent denominator $q_0\ge e^{\tau p}$ and its successor $q_1$, with numerators $u_0,u_1$. All real algebraic irrationals have irrationality exponent two by Roth's theorem. Since $|q_j\xi-u_j|<1/q_{j+1}$, it follows that $\log q_{j+1}/\log q_j\to1$ along the convergents. Thus $q_i=e^{\tau p+o(p)}$, $|q_i\xi-u_i|\le e^{-\tau p}$, and the two integer linear forms $E_i(X)=q_iX-u_i$ give a unimodular substitution on binary forms. The degree-two case needs only the elementary bound on successive quotients from the minimal polynomial. [Roth, *Rational approximations to algebraic numbers*, Mathematika 2 (1955), main theorem](https://doi.org/10.1112/S0025579300000644) · [Waldschmidt, *Continued Fractions*, §§1–2](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ContinuedFractionsOujda2015.pdf)

Consequently the coefficient maps between $R(X)$ and $F(U,V)=\sum_{i=0}^m h_i U^i V^{m-i}$ with $R(X)=F(E_0(X),E_1(X))$ are mutually inverse over $\mathbb Z$, after homogenizing in $X$. They preserve primitivity and transport every prescribed coefficient residue exactly, including scalar normalization.

We give details to avoid losing a scalar by dividing by the content. Choose a prime $s\nmid M$ of size $O(1+\log M)$, possible by the prime number theorem applied to the product of primes up to $2\log M$ and by adjusting the constant for bounded $M$. In addition to the prescribed $h_i\bmod M$, impose $F\equiv U^m+sV^m\pmod{s^2}$. Take nonnegative representatives modulo $D_0=Ms^2$ and, if necessary, add $D_0$ to $h_0$ so $0<h_0\le D_0$. For primes of $D_0$ the squared-prime condition and transported local primitivity already prevent common divisibility. The other primes dividing $h_0$ form a set of size $k$. By changing $h_1$ by a nonnegative multiple $vD_0$ one can avoid all these primes simultaneously with $v\le 2\cdot 4^k$. Indeed each prime forbids one residue of $v$. Inclusion–exclusion counts at least $N\prod_{l}(1-1/l)-2^k\ge N2^{-k}-2^k$ allowed integers in $0\le v<N$. Moreover $k!\le h_0\le D_0$, whence $k=o(p^2)$ under the assumed modulus budget. For $m\ge2$ this adjustment preserves the required residues and all $h_i$ are bounded by $M\exp(o(p^2))$. The vector is primitive at every prime.

The polynomial $F(U,1)$ is Eisenstein at $s$. Its nonzero leading coefficient makes its homogenization irreducible as a binary form over $\mathbb Q$. Unimodular substitution preserves irreducibility. After dehomogenizing the leading coefficient is $F(q_0,q_1)>0$ since $q_0,q_1>0$, $h_i\ge0$ and $h_0>0$. Thus the degree and positive sign hold in the original $X$ coordinate. Its degree eventually exceeds the fixed degree of $\xi$.

On the disk $|E_i(z)|\le e^{-\tau p}+q_i r\le e^{-\tau p+o(p)}$, and $\|E_i\|_1\le e^{\tau p+o(p)}$. The $m+1$ binary monomials give (1). Choose $D\tau$ just above $\gamma+\eta$ to obtain (3).

For the opposite direction of (2) use $\tau=\rho/2$. The *real* point $x_0=u_0/q_0$ is inside the interval, since $|\xi-x_0|<1/(q_0q_1)\le r$. Here $E_0=0$ and $E_1=\pm1/q_0$. Prescribe $h_0\equiv\lfloor M/2\rfloor\pmod M$ and $h_1\equiv1\pmod M$. Every representative in this locally primitive class has $|R(x_0)|\ge\lfloor M/2\rfloor q_0^{-m}$. Combined with (1), this proves sharpness. The maximization is essential. The lower bound need not hold for a specified determinant residue.

## Application to the Litsey data

Take $m=53p$ and the published $\rho,\eta$. The universal threshold $53\rho/2-\eta$ is **7322.284859817**. Any $\limsup p^{-2}\log M$ strictly smaller than this permits the published disk bound at every fixed real algebraic irrational, for every locally primitive coefficient class. Distinguish the following exact normalizations.

* **Primitive determinant.** Set the class equal to $P_p\bmod M$. The lift is primitive of the same sign and agrees coefficient by coefficient modulo $M$. For instance $M=L_p\prod_{p\le l\le2p,\ l\text{ prime}} l^{2m}$ has upper log rate $6393+106=6499$. Then the lift matches $P_p$ modulo each denominator prime to its entire exponent in $L_p$, with a further $2m$ digits in the indicated graded windows. In particular the integral index-prime polynomial $P_p(Y/p^2)$ agrees modulo $p$ with its model, including its full coefficients and scalar. The degree-53 local factorization and all its root-residue consequences from #34 persist at its good primes. Off-index graded assertions must be transported in the normalization in which they are stated.
* **Published integer polynomial.** A raw target $Q_p\bmod M$ may fail local primitivity. Put $g=\gcd(M,[X^0]Q_p,\ldots,[X^m]Q_p)$. The class of $Q_p/g$ is locally primitive modulo $M/g$ because a prime that still divides $M/g$ attains its exact common valuation in at least one original coefficient. Apply (1) to $M/g$, then multiply by $g$. The raw bound still costs $\log M$ in (1) and the irreducible primitive part has degree $m$. If $M/g=1$ use the unrestricted class, for example by prescribing one modulo $2$ at bounded extra cost. Thus the *raw* model agrees with $Q_p$ modulo $M$ and has the *raw* stated smallness. Its exact content is $g$. This content can differ from $C_p$.
* For a primitive model $R$, using $C_pR$ (with the sign of $Q_p$) instead reproduces the entire exact content by definition. It satisfies the published raw bound whenever the modulus cost **plus** $\log C_p$ stays below the threshold with a strict margin. An unconditional simultaneous assertion about an unbounded unspecified $C_p$ would require more information. The lifts do not assert equality of the moment matrices, their real signed values or exact real Taylor coefficients.

In particular define $K_p$ as the largest divisor of $L_p$ supported on the primes $p\le l\le2p$. For all sufficiently large index primes, the construction of $D_p$ gives $v_l(L_p)=116p+v_l((53p)!)$ on this interval. The same holds at $l=p$ by the pole-count and corank ranges in the Proposition 3.4 proof. The extra factorial valuations are bounded by 53 for $p>53$. Hence $p^{-2}\log K_p\to116$. Taking $M=K_p$, even $M$ times $\prod_{p\le l\le 2p}l^{2m}$, lies far below the threshold. In the raw version agreement modulo $K_p$ retains every coefficient of $l^{116p}\Delta_p(Y/l^2)\bmod l$ throughout the window: $r_l=v_l(L_p)-116p$, and the needed exponent at order $j$ is $r_l+2j+1\le r_l+106p+1\le v_l(K_p)$. Division by the local unit $L_p/l^{v_l(L_p)}$ gives the precise original scalar. In the primitive version the modulus $K_p$ matches every $p$-graded coefficient of the normalized determinant, while the model already has coefficient-height exponent at most $232+\eta+\epsilon$ by (3). This is a coefficient statement. Relations among several non-scalar minors are additional data. [Full index-prime reduction, #34](../DET-proposal-alephnan-20261124-pencil-roots/proof.md) · [Published prime window, Litsey v7, §3](https://hexagonmath.org/pdf/2610.00187v7#page=14)
