# The actual Catalan germ leaves the quadratic center field for large units

Let $p$ be a prime, $Y=\sqrt{p/(p-1)}$ and $K=\mathbb Q(Y)$. At the exact center used in the quadratic norm test, one has the unconditional implication
$$
p\ge 2\cdot10^{13}\quad\Longrightarrow\quad f(1-Y)\notin K.
\tag{1}
$$
At **every** fixed prime the same conclusion holds at an explicit infinite sequence of quadratic centers reducing to the same residue at $p$. These assertions use the linear independence theorem of David, Hirata-Kohno and Kawashima for Lerch values. They require no short Taylor lifts. The cited criterion is insufficient for the original single centers at $p=5$ and $41$.

## A real quadratic unit specialization

Suppose $E>1$ is a real quadratic algebraic integer of norm $1$ with other conjugate $E^{-1}$, and set $K=\mathbb Q(E)$. For any positive integer $k$ set
$$
u_k=-\frac{2}{E^k-1},\qquad
C=8+2\log 2+6\log 3=8+\log 2916.
$$
If $k\log E>2C$, then $f(u_k)\notin K$. The theorem in fact gives three elements linearly independent over $K$:
$$
1,\qquad \Phi_1(1/2,E^{-k}),\qquad f(u_k),
$$
where $\Phi_j(x,w)=\sum_{i\ge0}w^{i+1}/(i+x+1)^j$. Indeed $-u_k/(2-u_k)=E^{-k}$ and $f(u_k)=1+\Phi_2(1/2,E^{-k})/4$.

Apply Theorem 1 of David, Hirata-Kohno and Kawashima with the rational shift $x=1/2$, denominator $b=2$, $\mu(x)=b\prod_{q\mid b,\ q\text{ prime}}q^{1/(q-1)}=4$, two orders $r=2$, one argument $m=1$, $\alpha_1=1$, $\beta=E^k$, and the distinguished real place $v_0$ of $K$ where $E>1$. In their normalization $|a|_{v_0}=|a|^{1/2}$. The height $h(1,\beta)$ equals $k\log E/2$, with no contribution at the finite places or the other real embedding. Also $\log\|\alpha\|_{v_0}=0$ and $\log\|(1,\beta)\|_{v_0}=k\log E/2$. The terms $-rm h(1,\beta)+rm\log\|(1,\beta)\|_{v_0}$ cancel. Their archimedean criterion therefore becomes
$$
V=\frac{k\log E}{2}-
\left[2\log 2+2\{\log3+2\log(3/2)\}+2\log4+8\right]
=\frac{k\log E}{2}-C>0.
$$
This proves the assertion using an absolutely convergent germ at $E^{-k}\in(0,1)$. [David, Hirata-Kohno and Kawashima, *Linear forms in polylogarithms*, Ann. Sc. Norm. Super. Pisa 23 (2022), 1447–1490](https://doi.org/10.2422/2036-2145.202010_047) · [Theorem 1 and place normalizations, pp. 4–5](https://arxiv.org/pdf/2010.09167)


## The rational center tail

The same theorem also settles the degree-one condition on the rational Taylor centers $u=1/b$ once $b\ge4\,346\,238$. In fact $\beta=-(2b-1)$ gives $-u/(2-u)=1/\beta$. Take $K=\mathbb Q$, with the same $\alpha_1$, shift and two orders. The only height contribution is $\log(2b-1)$ and it cancels the local maximum as before. The remaining criterion is $\log(2b-1)>C$. Thus $1,\Phi_1(1/2,-1/(2b-1)),f(1/b)$ are linearly independent over $\mathbb Q$. For the stated effective bound use
$$
2916e^8 <
2916\left(\sum_{j=0}^{44}\frac{8^j}{j!}
+\frac{8^{45}}{45!}\frac{1}{1-8/46}\right)
< 8\,692\,475.
$$
In particular this proves the irrationality consequence throughout the sufficiently large tail $b\equiv1\pmod5$ in the degree-one rational-center test at contact ratio $19/12$. The calculation gives no degree-two exclusion at the seven small positive-margin denominators $6,11,16,21,26,31,36$.


At every rational or quadratic center $u$ covered by these strict inequalities, the full set of ordinary derivatives has the exact arithmetic rank
$$
\dim_K\operatorname{span}_K\{1,f(u),f'(u),f''(u),\ldots\}=3.
$$
Here $K$ is the field in the corresponding application. Indeed for $w=-u/(2-u)$ the Euler operator $2w\,d/dw$ becomes $u(2-u)\,d/du$. Writing $j(u)=\sum_{i\ge0}w^i/(2i+1)$ gives
$$
f+u(2-u)f'=j=1+\tfrac12\Phi_1(1/2,w),\qquad
j+u(2-u)j'=\frac{1}{1-w}=\frac{2-u}{2}.
$$
The three values $1,f(u),f'(u)$ are therefore independent over $K$. The two differential identities express every higher derivative in the $K$-span of these three by repeated differentiation, since the rational coefficients have poles only at $0,2$, and the centers lie outside $\{0,2\}$.

## The centers at a prime

Take
$$
E=E_p=2p-1+2\sqrt{p(p-1)}=(\sqrt p+\sqrt{p-1})^2.
$$
This is a norm-one quadratic unit, the larger root of $X^2-(4p-2)X+1$. The field is quadratic since $p$ occurs to odd valuation in $p(p-1)$, and equals $\mathbb Q(Y)$. We have $Y=(E+1)/(E-1)$, hence the original center is exactly $u_1$. The inequality $E>4p-3$ follows from $\sqrt{p(p-1)}>p-1$. For $p\ge2\cdot10^{13}$ it implies $E>e^{16}2916^2=e^{2C}$, which proves (1). For instance $e<68/25$ by its Taylor series, and $2916^2(68/25)^{16}<8\cdot10^{13}-3$ by integer arithmetic.

For a fixed prime $p$ let $k$ run over positive odd integers with $k\log E>2C$. Put $Y_k=(E^k+1)/(E^k-1)$, so that $u_k=1-Y_k$. Then $f(1-Y_k)\notin K$ for every such $k$. For $p=5$ all odd $k\ge13$ work and for $p=41$ all odd $k\ge7$ work, using $17^{13}>e^{2C}$ and $161^7>e^{2C}$. These are new centers within the original field.

To check their residue at every prime above $p$, set $a=\sqrt p+\sqrt{p-1}$ and $a^{-1}=\sqrt p-\sqrt{p-1}$. For odd $k$ the binomial theorem gives positive integers $A_k,D_k$ such that
$$
a^k+a^{-k}=2\sqrt p\,A_k,\qquad a^k-a^{-k}=2\sqrt{p-1}\,D_k,\qquad
Y_k=Y\frac{A_k}{D_k}.
$$
In the binomial expansion for $D_k$ the only term independent of $p$ as a factor is $(p-1)^{(k-1)/2}$. Thus $p\nmid D_k$, and $Y_k$ reduces to zero, including at $p=2$. The conclusion at these centers concerns the actual analytic value. It uses the algebraic conjugate of the argument only to compute its height.

## How the known exclusions meet the quadratic norm tests

For readers applying the Taylor criterion, write $x=3-\sqrt8$, $v(u)=(1-\sqrt{1-u/2})/(1+\sqrt{1-u/2})$, and
$$
\mathcal L_\lambda(u)=\lambda\log(1/|v(u)|)
 +\log\left|\frac{x(1+v(u))^2}{(1-xv(u))^2}\right|.
$$
At a fixed powered center, the hypothetical $f(u_k)\in K$ would give the quadratic norm margin
$$
\Gamma_k=\mathcal L_\lambda(u_k)-\log Y_k-\log(p-1)-2\log D_k.
$$
Indeed $D_k^n(p-1)^{\lceil n/2\rceil}Y_k^i$ is integral for $0\le i\le n$, and the conjugate of $Y_k$ is $-Y_k$. Only the distinguished real place uses the conformal estimate. The bound at the other place costs $\log Y_k$ per unit of Taylor degree. Consequently, at a fixed $k$ with $\Gamma_k>0$, the quadratic norm argument for a full-degree endpoint residue with least factor degree tending to infinity would require $f(u_k)\notin K$ from any subexponential-height diagonal with endpoint degree $o(n)$.

As $k\to\infty$ through odd integers at fixed $p$, we have $u_k\sim-2E^{-k}$, $v(u_k)\sim-E^{-k}/4$, and
$$
\log(p-1)+2\log D_k
=k\log E-\log4+2\log(1-E^{-k}).
$$
It follows that
$$
\Gamma_k=(\lambda-1)k\log E + (\lambda+1)\log4+\log x+o(1).
$$
For $\lambda>1$ the margin tends to infinity. At $\lambda=1$ it tends to $\log(16x)>0$. In both ranges the actual field exclusions above discharge the quadratic-field consequence at all sufficiently large odd $k$. For $\lambda<1$ this specific margin becomes negative. The application fixes $k$ before the Taylor degree grows.

## The original small golden center

At $p=5$, $k=1$, put $\varphi=(1+\sqrt5)/2$. The real evaluation is
$$
f(1-\sqrt5/2)=\frac{\varphi^3}{24}(\pi^2-18\log^2\varphi).
$$
Krisman's November 2026 preprint explicitly proves irrationality of $\pi^2-18\log^2\varphi$. Its §11 displays the Lean statement with Mathlib's predicate for exclusion from $\mathbb Q$ and reports a kernel check. This excludes $f(1-\sqrt5/2)\in\varphi^3\mathbb Q$ and leaves the stronger exclusion from $\mathbb Q(\sqrt5)$ unresolved here. [Krisman, Corollary 1.2 and §11, *Irrationality of χ₂ and Ti₂ at units of real quadratic fields*](https://hexagonmath.org/pdf/2611.00265v1)
