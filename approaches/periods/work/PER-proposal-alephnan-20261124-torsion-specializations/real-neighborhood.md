# Real transcendental specializations arbitrarily close to Catalan’s constant

Let $f(1)=G$ and let $f$ on $0<u<2$ be the real continuation of the Catalan germ. For every fixed $D\ge1$ there is an $\varepsilon_D>0$ such that for **every** real algebraic $u$ of degree at most $D$ with $0<|u-1|<\varepsilon_D$, at least one of $f(u)$ and $f(2-u)$ is transcendental. This includes every rational argument sufficiently close to $1$. The neighborhood is not made effective here and the assertion does not specify which member of each pair is transcendental.

A second assertion provides unbounded linear independence in every such neighborhood. Given an arbitrary finite-dimensional $\overline{\mathbb Q}$-vector space $W\subset\mathbb C$, there is a sequence of rational $u_j\to1$ for which $f(u_j)$ are linearly independent modulo $W$. In particular one may take $W=\operatorname{span}_{\overline{\mathbb Q}}\{1,G,\pi^2\}$. All the selected values converge to $G$. Neither result determines whether $G$ itself is algebraic.

## Reciprocal real arguments

For $x>0$ write $u(x)=2x^2/(1+x^2)$. Then $u(1/x)=2-u(x)$, and
$$
 x f(u(x))=x\int_0^1\frac{-\log t}{1+x^2 t^2}\,dt
          =\int_0^x\frac{\arctan t}{t}\,dt.
$$
For $0<x<1$ the integral gives the defining power series by integration term by term. The first integral is real analytic throughout $x>0$, giving the specified continuation even where the original series diverges. Integration by parts gives the second expression; the endpoint term at zero vanishes since $t\log t\to0$. The derivative of the difference between the last expression at $x$ and at $1/x$ is $(\arctan x+\arctan(1/x))/x=\pi/(2x)$. The difference vanishes at $1$. We obtain the classical inverse tangent integral identity in centered coordinates,
$$
  x f(u(x))-x^{-1}f(2-u(x))=\frac{\pi}{2}\log x. \tag{1}
$$
[Inverse tangent integral](https://mathworld.wolfram.com/InverseTangentIntegral.html)

## Bounded-degree exceptional arguments

Let $E$ be the multiplicative subgroup of positive real algebraic $x$ for which $\pi\log x$ is algebraic. If $A\in E$ with $A\ne1$ and $x\in E$, the quotient $q=\log x/\log A$ is algebraic. If it were irrational, the Gelʹfond–Schneider theorem would make $A^q=x$ transcendental, with the real logarithm defining the power. Thus $q\in\mathbb Q$ and $x=A^q$. This argument bounds the rational rank of $E$ by one. It does not assume that $E$ contains a nontrivial element. [Waldschmidt, Theorem 2.43](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture2.pdf)

No sequence of distinct elements of $E$ of bounded algebraic degree can approach $1$. Otherwise $E$ is nontrivial and $x_j=A^{q_j}\to1$ forces $q_j\to0$. The absolute logarithmic Weil height gives $h(x_j)=|q_j|h(A)\to0$ by $h(\alpha^m)=|m|h(\alpha)$. Only finitely many algebraic numbers of bounded degree can have height at most one: for a primitive minimal polynomial $P$ of degree $k$ its coefficients are bounded by $2^k\exp(kh(\alpha))$, by expanding the product over the conjugates. There are only finitely many such integer polynomials. This proves the asserted isolation.

Now $x=\sqrt{u/(2-u)}$ is positive and has degree at most $2D$ when $u$ has degree at most $D$. As $u\to1$, $x\to1$. If both values in (1) were algebraic, then $x\in E$. The isolation just proved excludes this possibility in the punctured neighborhood. For rational $x$ alone there is also an elementary argument: if $E\cap\mathbb Q$ is nontrivial, choose a prime whose valuation on a fixed $A\ne1$ in that subgroup is nonzero. Its valuation is injective on $E\cap\mathbb Q$, since every member is a rational power of $A$. The subgroup is therefore cyclic and has no accumulation at one.

## Independent values at rational arguments

For any distinct positive algebraic $x_1,\ldots,x_k$ that are multiplicatively independent, Baker's linear independence theorem gives that $\log x_1,\ldots,\log x_k$ are linearly independent over $\overline{\mathbb Q}$. Including $i\pi=\log(-1)$ is legitimate since a nonzero imaginary number is independent over $\mathbb Q$ from these independent real logarithms. Multiplying all the logarithms by $\pi$ shows that $\pi^2,\pi\log x_1,\ldots,\pi\log x_k$ are linearly independent over $\overline{\mathbb Q}$. By (1) the span of the $2k$ germ values has dimension at least $k$, and its span together with $\pi^2$ has dimension at least $k+1$. [Waldschmidt, Baker’s theorem on linear independence of logarithms](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IMC34.pdf)

Fix a positive integer $b$. For rational primes $\ell>b$ take $x_\ell=(\ell-b)/\ell$ with $\ell\nmid b$. These numbers are multiplicatively independent: in any putative finite relation the largest participating prime divides its own denominator and none of the preceding smaller numerators or denominators. Both arguments in (1) are rational, approach $1$ from opposite sides, and give the stated lower dimension in every tail. Hence each tail contains a value outside $W$ and outside the span of any finitely many values already selected. Choosing successively from farther tails proves independence modulo $W$. For $W=\operatorname{span}\{1,G,\pi^2\}$, at most two indices can have both germ values in $W$, since $W$ has dimension at most three and contains $\pi^2$.

The rational arguments may also satisfy the endpoint congruence in the lifting approach. For any fixed odd prime $p$, choose $b=p$. Then $x_\ell\equiv1\pmod p$ and both centered arguments $\pm(x_\ell^2-1)/(1+x_\ell^2)$ lie in $p\mathbb Z_{(p)}$. Thus the same real dimension bound is available on pairs congruent to the central argument at a prescribed odd prime. At the limiting argument $u=1$, (1) reduces to $G-G=0$.

## An explicit pair of real values recovers $G$

Take $x_-=2-\sqrt3$, $x_+=2+\sqrt3$ and $u_\pm=1\pm\sqrt3/2$. Then $u(x_\pm)=u_\pm$ and
$$
 x_- f(u_-) = \frac23 G-\frac{\pi}{12}\log(2+\sqrt3),\qquad
 x_+ f(u_+) = \frac23 G+\frac{5\pi}{12}\log(2+\sqrt3).
$$
Thus $5x_-f(u_-)+x_+f(u_+)=4G$. The algebraic linear span of these two real values is exactly the span of $G$ and $\pi\log(2+\sqrt3)$. This equality of spans does not establish its dimension.

Indeed let $x=\tan\theta$, $0<\theta<\pi/2$. In the inverse tangent integral, integration by parts gives
$$
 T_2(\tan\theta)=\theta\log(\tan\theta)-\int_0^\theta\log(\tan v)\,dv
 =\theta\log(\tan\theta)+\sum_{n\ge1,\ n\text{ odd}}\frac{\sin(2n\theta)}{n^2}.
$$
For the second identity apply the power series for $\log(1-z)$ separately to $z=\pm\rho e^{2iv}$, integrate, and let $\rho\uparrow1$. Their real-part difference tends to $\log(\tan v)$. Near $v=0$, $|1-\rho e^{2iv}|^2=(1-\rho)^2+4\rho\sin^2v$ gives an integrable logarithmic majorant for $\rho\ge1/2$. The other logarithm stays bounded on the closed integration interval. The resulting integrated series is absolutely convergent. At $\theta=\pi/12,5\pi/12$, the sum equals $2G/3$ by the [third-root calculation](torsion-specializations.md). Substitution gives the displayed formulas.

## What the derivatives at the central argument determine

Set $h(t)=T_2(e^t)$. Then $h(0)=G$, $h'(t)=\arctan(e^t)$ and $h''(t)=1/(2\cosh t)$. Therefore the full central expansion is
$$
 h(t)=G+\frac{\pi}{4}t+\frac12\int_0^t (t-v)\operatorname{sech}v\,dv.
$$
The integral has rational Taylor coefficients at zero and is supported on even powers of order at least two. In the original centered coordinate $y=u-1$, $t=\operatorname{arctanh}y$ and $h(t)=\sqrt{(1+y)/(1-y)}\,f(1+y)$. Every odd Taylor coefficient of this weighted germ is $\pi/[4(2j+1)]$ at order $2j+1$. Every even coefficient at order at least two is rational. Its constant term carries all the dependence on $G$. In particular $f'(1)=\pi/4-G$, and the $\overline{\mathbb Q}$-span of $1,f(1),f'(1),f''(1),\ldots$ is precisely the span of $1,G,\pi$. The algebraic change of variable and prefactor have rational series and can be inverted at the central argument. Thus even knowledge of every positive-order derivative of the weighted germ recovers the same derivatives for an arbitrary additive constant substituted for $G$. The condition that selects $G$ comes from continuation to the original normalization at $u=0$.
