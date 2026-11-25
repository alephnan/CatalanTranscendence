# The Dirichlet-convolution lift of every nonlinear polynomial has two boundary obstructions

Let $P(X)=\sum_{j=0}^d h_j X^j\in\mathbb Q[X]$ have exact degree $d\ge2$. Write $\tau_j(n)$ for the number of ordered factorizations of $n$ into $j$ positive integers, with the Dirichlet convolution identity $\tau_0(1)=1$ and $\tau_0(n)=0$ for $n>1$. For odd $n$ put $b(n)=\sum_{j=0}^d h_j\tau_j(n)$ and define
$$
 D_P(z)=\sum_{n\ {\rm odd}}\frac{b(n)}{n^2}z^n,\quad
 z\,g_P\!\left(\frac{-2z^2}{1-z^2}\right)=D_P(z),\quad
 H_P(t)=D_P(ie^{-t})/i .
$$
The constant coefficient $h_0$ contributes $h_0z$ to $D_P$, $h_0$ to $g_P$, and $h_0 e^{-t}$ to $H_P$. At $t=0$ the sum is absolutely convergent and the Euler products give $H_P(0)=g_P(1)=P(G)$, where the value at $1$ is radial.

**Proved here.** The line $\operatorname{Re}u=1$ is a natural boundary for $g_P$ from $\operatorname{Re}u<1$. Its dyadic Taylor radius at zero is exactly $1/2$. The Taylor series even fails to converge at $u=2$. Nevertheless the weighted radial value has a one-sided derivative
$$
                          H'_P(0+)=-P(\pi/4)\ne0.                              \tag{1}
$$
Thus any hypothetical polynomial relation gives a simple one-sided radial zero for this particular lift. It affords no holomorphic continuation through that zero.

## Complex natural boundary

Let $R_P(z)=\Theta^2D_P(z)$. Clear the fixed denominators of $P$ to obtain integral coefficients. They grow at most $O_P(\sqrt n)$. Indeed for $j\ge1$ the local factor is $\tau_j(\ell^e)=\binom{e+j-1}{j-1}\le j^e$. For $\ell\ge j^2$ this is at most $\ell^{e/2}$; at each of the finitely many smaller primes a polynomial in $e$ times $\ell^{-e/2}$ is bounded. Multiplicativity gives the bound. On powers of any fixed odd prime, $b(\ell^e)$ for $e\ge1$ is a polynomial in $e$ of exact degree $d-1$ with leading coefficient $h_d/(d-1)!$. These values are unbounded, and the complex radius of $R_P$ is one.

If $R_P$ were rational, each unit-circle pole would be simple: the coefficient bound gives $R_P(r\xi)=O_P((1-r)^{-3/2})$ for $|\xi|=1$, $r\uparrow1$, ruling out poles of order at least two. Partial fractions would then make the coefficients bounded, contrary to the prime powers. The Pólya–Carlson theorem now gives a natural boundary on the entire unit circle, and any continuation of $D_P$ through an arc would continue $\Theta^2D_P$ there too. The coordinate $z^2=-u/(2-u)$ has modulus less than one exactly for $\operatorname{Re}u<1$ and modulus one on the boundary. At every finite point of that line it has a nonzero local square root and a nonzero derivative. A continuation of $g_P$ would continue $D_P$ through the corresponding point, proving the assertion in $u$. [Pólya–Carlson theorem, stated in Bell, Miles and Ward, §1](https://arxiv.org/abs/1307.2369)

## Dyadic radius and valuations

For integral $P$ put $A(k)=b(2k+1)/(2k+1)^2\in\mathbb Z_2$. The [binomial transform](interpolation.md) gives
$$
 v_2([u^j]g_P)=-j+v_2(\Delta^{j-1} A(1))\ge-j \qquad(j\ge1).
$$
The inequality gives dyadic radius at least $1/2$. All odd primes have the same normalized coefficient $b_*=\sum_{j=1}^d j h_j$. Since the prime-power polynomial equals $b_*$ at exponent one and has degree $d-1$, at least one integer $e$ between $2$ and $d$ satisfies $b(3^e)\ne b_*$. For every sufficiently large $L$, pick an ordinary prime $\ell\equiv3^e\bmod 2^L$ of arbitrarily large size. Such primes exist in this odd class by Dirichlet's theorem. For $t=v_2(b(3^e)-b_*)$,
$$
 v_2\!\left(A((3^e-1)/2)- A((\ell-1)/2)\right)=t
$$
when $L$ is sufficiently large. The argument is valid without sign restrictions on $P$; the denominators are odd.

If all sufficiently late forward differences had valuation at least $t+1$, the Newton formula modulo $2^{t+1}$ on nonnegative integers would be a *fixed finite* sum of continuous binomial polynomials for $A(k)$, $k\ge1$. Its values would agree modulo $2^{t+1}$ at the two arbitrarily close arguments just exhibited, a contradiction. Hence infinitely many $j$ satisfy
$$
               -j\le v_2([u^j]g_P)\le -j+t.                                  \tag{2}
$$
In particular $[u^j]g_P\,2^j$ does not tend to zero. The radius and divergence assertions follow. For rational $P$, choose a fixed positive denominator $L_0$ clearing all $h_j$ and apply (2) to $L_0P$, subtracting $v_2(L_0)$ to recover valuations for $P$. Only the availability of primes arbitrarily far out in each specified odd class is used; no uniform distribution in a growing modulus enters the proof.

## A derivative at the real boundary

For $j\ge1$ and $X\ge1$ let $S_j(X)=\sum_{n\le X}\chi_4(n)\tau_j(n)$. Then $S_j(X)=O_j(X^{1-1/j})$. For $j=1$ this is boundedness of the periodic partial sums of $\chi_4$. For induction write the sum over products $n_1\cdots n_j\le X$, and put $Y=\lfloor X^{1/j}\rfloor$. At least one variable is at most $Y$. Use inclusion–exclusion on these $j$ events. When $r<j$ variables are restricted, sum the inductive bound for the remaining $k=j-r$ variables. With $\gamma=1-1/k$ the absolute bound is $O_j(X^\gamma(\sum_{n\le Y}n^{-\gamma})^r)=O_j(X^{1-1/j})$, also for $k=1$. When all variables are restricted the product constraint is automatic and the term is $(\sum_{n\le Y}\chi_4(n))^j=O(1)$. This proves the induction.

Partial summation gives convergence of $\sum \chi_4(n)\tau_j(n)/n$, uniformly for a real exponent tending down to one in the denominator. Taking the limit in the product of the $j$ absolutely convergent beta series proves that it equals $\beta(1)^j=(\pi/4)^j$. At positive $t$ termwise differentiation of $H_P(t)$ is legitimate. Abel convergence now gives $\lim_{t\downarrow0}H'_P(t)=-P(\pi/4)$, including the Dirichlet-unit contribution. Continuity at $t=0$ gives the one-sided derivative there. Since $\pi$ is transcendental, its rational polynomial in (1) is nonzero for every nonzero $P$.

For example one may force arbitrarily many exact sparse matches without removing either boundary. For any $r\ge2$ choose $P(X)=X+(X-1)^r$. In the Dirichlet coefficient sequence, the extra term is the $r$th convolution power of the function that equals one on odd integers $>1$ and zero at $1$ and at even integers. Its coefficient vanishes whenever the total number of prime factors with multiplicity is $<r$. Thus the coefficients agree with the true normalized weights at every such odd integer, including $1$, while the real center changes by $(G-1)^r\ne0$. A zero at the central point cannot be inferred from either boundary obstruction.
