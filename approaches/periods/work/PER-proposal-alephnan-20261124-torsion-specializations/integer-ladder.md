# Independent real values at integral arguments of increasing degree

For each odd prime $p$ take the positive real $\rho_p=2^{1/p}$, put $\delta_p=(\rho_p-1)^2$, and define
$$
 u_{p,+}=1+\delta_p,\qquad u_{p,-}=1-\delta_p.
$$
These are real algebraic integers of degree exactly $p$ in $(0,2)$. Both tend to $1$, with $p|u_{p,\pm}-1|<1/p$. At most one prime can have both actual Catalan-germ values $f(u_{p,+}), f(u_{p,-})$ algebraic. One can choose one value from **every** pair so that the entire sequence is linearly independent over $\overline{\mathbb Q}$. After discarding at most two primes one can instead choose a sequence linearly independent modulo $W=\operatorname{span}_{\overline{\mathbb Q}}\{1,G,\pi^2\}$. All these selected values converge to $G=f(1)$.

## Multiplicative independence of the reciprocal parameters

Put $K_p=\mathbb Q(\rho_p)$ and $r_p=(1+\delta_p)/(1-\delta_p)>1$. Eisenstein at $2$ gives $[K_p:\mathbb Q]=p$. Neither $1\pm\delta_p$ is rational: otherwise $\rho_p$ satisfies a quadratic equation over $\mathbb Q$. Each thus generates the prime-degree field $K_p$. Also $\rho_p<1+1/p$ by the binomial theorem, giving the stated distance.

For $p\ge5$ we prove a more general field statement to use twice. Let $B$ be a positive integer, $h\ge2$ an even integer with $2h<p$, and assume $B(\rho_p-1)^h<1$. Set
$$
 R_{B,h}(z)=\frac{1+B(z-1)^h}{1-B(z-1)^h},\qquad r=R_{B,h}(\rho_p).
$$
Every positive integer power of $r$ generates $K_p$. Indeed let $H(z)=R_{B,h}(z)R_{B,h}(\rho_p^2/z)$. It has a pole at the positive real $z_0=1+B^{-1/h}$. The second factor cannot cancel the pole, since a real argument of $R_{B,h}$ cannot be a zero when $h$ is even. Clearing the two denominators (and multiplying the second factor's numerator and denominator by $z^h$) gives a quotient of polynomials of degrees at most $2h$. If a positive power of $r$ were rational, all conjugates $R_{B,h}(\rho_p\zeta_p^j)$ would have the same modulus as $r$; all are defined since the principal denominator is nonzero. Because $\rho_p^2/(\rho_p\zeta_p^j)$ is the complex conjugate of $\rho_p\zeta_p^j$, the nonconstant $H(z)$ would equal $r^2$ at all $p$ distinct arguments. This is impossible with $2h<p$. A nonrational element of $K_p$ generates the field.

Apply this with $B=1,h=2$. For $p=3$, use the embedding $\rho_p\mapsto z=-\rho_p e^{-\pi i/3}$. Write $D=(z-1)^2$ and $C=63/50$; $C^3>2$ gives $1<\rho_p<C$. Thus $\Re D=1+\rho_p-\rho_p^2/2\ge1+C-C^2/2$ and $|1-D|=|z(2-z)|\le C(2+C)$. Writing $r_p'$ for the conjugate, direct rational comparison gives
$$
 |r_p'|^2=1+\frac{4\Re D}{|1-D|^2}
 \ge \frac{142107361}{105452361}>\frac43
 >\frac{7123561}{5433561}
 =\left(\frac{1+(C-1)^2}{1-(C-1)^2}\right)^2\ge r_p^2 .
$$
Hence positive powers of $r_p$ generate $K_p$ also at this prime.

Now $x_p=\sqrt{r_p}>1$ are multiplicatively independent. Square a putative integer-power relation and let $p$ be the largest participating prime. A nontrivial power of $r_p$ belongs to the compositum of the splitting fields of $X^q-2$ for participating $q<p$. Each splitting field has degree dividing $q(q-1)$: it is obtained by adjoining a $q$th root to the cyclotomic field of the $q$th roots of unity, and the Galois group of that extension injects into the group of $q$th roots of unity. Restriction embeds the Galois group of their compositum in the product of the individual Galois groups. Its degree is prime to $p$, so it cannot contain $K_p$. This contradicts the preceding paragraph.

## Taking one real value from each pair

We have $u_{p,+}=2x_p^2/(1+x_p^2)$ and $u_{p,-}=2-u_{p,+}$. The [real reciprocal identity](real-neighborhood.md) gives
$$
 D_p=x_p f(u_{p,+})-x_p^{-1}f(u_{p,-})=\tfrac\pi2\log x_p.
$$
By multiplicative independence and Baker's linear independence theorem, the $D_p$ together with $\pi^2$ are linearly independent over $\overline{\mathbb Q}$. Indeed the real logarithms and $\log(-1)=i\pi$ are independent over $\mathbb Q$, and one may multiply the resulting independent logarithms by the common factor $\pi$. If both values are algebraic then $D_p\in\overline{\mathbb Q}$, a one-dimensional space over itself, so this can happen for at most one prime. [Baker's theorem, Waldschmidt, p. 44](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IMC34.pdf)

For any finite initial list of primes, the exterior product of the $D_p$ is nonzero. Expanding each factor in its two germ values gives a term with nonzero exterior product, hence an independent choice of one member per pair. The independent choices form a finitely branching tree with nodes at every depth. Choosing at each step a child with descendants of unbounded depth produces an infinite independent sequence.

Let $V$ be the span of the $D_p$. Since $\pi^2\notin V$ but $\pi^2\in W$ and $\dim W\le3$, the dimension $k$ of $V\cap W$ is at most two. Express a basis of this intersection in the independent $D_p$. Its vectors have finite support; choose $k$ pivot coordinates on which the resulting matrix has full rank. Deleting those indices leaves the remaining $D_p$ independent in $\mathbb C/W$. Applying the same exterior-product and tree argument in the quotient proves the asserted choice modulo $W$. Each selected value for that choice is transcendental. Continuity of $f$ at $1$ gives the limits.

## A single sequence attaining every finite congruence

There is a second explicit sequence, indexed by **every prime $p\ge5$**, with the same independence and selection conclusions. It approaches $1$ faster than any fixed inverse power of the degree, and the arguments eventually equal $1$ modulo every fixed positive integer in their integer rings. Set
$$
 k=\lfloor p/4\rfloor,\qquad h=2k,\qquad B_p=p\,k!,\qquad
 \widetilde\delta_p=B_p(\rho_p-1)^h,\qquad
 \widetilde u_{p,\pm}=1\pm\widetilde\delta_p.
$$
Here $2h=4k<p$, and $0<\widetilde\delta_p<p\,k!\,p^{-2k}\le p^{1-k}/4^k<1$, by $\rho_p<1+1/p$ and $k!\le(p/4)^k$. Thus the field statement applies. Every positive power of the new ratio $R_{B_p,h}(\rho_p)$ generates $K_p$, as does each argument since the ratio is a rational function of either one. They are integral of degree exactly $p$. The same largest-prime, logarithm and exterior-product proofs apply, now with $p\ge5$.

Since $\rho_p-1=(\log2)/p+O(p^{-2})$ and $\log(k!)=k\log p+O(p)$, the real distance satisfies
$$
 \log |\widetilde u_{p,\pm}-1|=-\tfrac14 p\log p+O(p).
$$
At the finite places, both arguments equal $1$ modulo $p\,k!\,\mathcal O_{K_p}$, hence modulo $p$ itself and modulo each fixed integer at all sufficiently late indices. For each fixed rational prime $\ell$ the exponent of the guaranteed $\ell$-power is at least $v_\ell(k!)=p/[4(\ell-1)]+O_\ell(\log p)$ by Legendre's formula. These congruences hold at all primes above $\ell$ in the varying fields. The conclusions concern actual values tending to $G$; its arithmetic nature at the limit remains open.
