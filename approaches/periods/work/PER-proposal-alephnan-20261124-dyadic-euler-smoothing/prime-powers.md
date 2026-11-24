# Repeated powers in individual Euler factors

For odd primes $q$, let $N_T(q)$ count the odd primes $p\le T$ such that $q\mid p^2-\chi_{-4}(p)$. Set $B_T=\prod_{2<p\le T}(p^2-\chi_{-4}(p))$. The following **global**, unconditional estimate is used in the [localization of the residual gcd](proof.md). It concerns repeated powers *within an individual factor*, not the repetition of a prime in different factors.

**Lemma.** With $\rho(q)=2+2\mathbf1_{q\equiv1\bmod4}$,
$$
 H_T:=\sum_{q>2\text{ prime}}(v_q(B_T)-N_T(q))\log q
 =\pi(T)\sum_{q>2\text{ prime}}\frac{\rho(q)\log q}{2(q-1)^2}+o(T/\log T).
$$

**Small moduli.** Expand the left side over $q^j\mid p^2-\chi_{-4}(p)$ with $j\ge2$. The solutions consist of exactly $\rho(q)$ reduced residue classes modulo $4q^j$. The two roots of $1$ and, when they exist, the two roots of $-1$ lift uniquely because the derivative $2p$ is a unit at the odd prime $q$. The condition $p\bmod4$ fixes the sign. Put $Z=\sqrt T/(8\log^B T)$ inside the Bombieri–Vinogradov range of [Pascadi, equation (1.1)](https://www.cambridge.org/core/journals/compositio-mathematica/article/smooth-numbers-in-arithmetic-progressions-to-large-moduli/D8E4EE07BDAA6D41CCD8C5455D81CD7A), choosing a fixed error exponent $A\ge6$. For $q^j\le Z$, all the moduli $4q^j$ are distinct, so even after weighting by $\log q$ and taking at most four classes the total error is $O_A(T/\log^{A-1} T)$. The main term is $\pi(T)$ times the corresponding finite sum of $\rho(q)\log q/\varphi(4q^j)$. As $Z\to\infty$ these sums tend to the displayed convergent constant: $\sum_{j\ge2}1/\varphi(4q^j)=1/(2(q-1)^2)$.

**Large powers with $q\le Y=T/\log^2T$.** For $q^j>Z$, the number of eligible integers $p$ is $O(T/q^j+1)$, since there are at most four classes. The weighted reciprocal tail is $O(\log Z/\sqrt Z)$: if $q\le\sqrt Z$, its geometric tail is $O(1/Z)$ per $q$, before the log weight; otherwise start at $j=2$ and majorize $\sum_{n>\sqrt Z}\log n/n^2$. Thus the $T/q^j$ part is $o(T/\log T)$. For the unit errors, $q^j\le T^2+1$ implies $O(\log T/\log q)$ possible powers for each $q$; summing costs $O(\pi(Y)\log T)=O(T/\log^2 T)$.

**Very large primes $q>Y$.** For large $T$ only $j=2$ can appear, and $q^2>T+1$. Such a square cannot divide $p^2-1$: an odd $q$ divides at most one of $p\pm1$. It remains to count
$$
 p^2+1=mq^2,\qquad 1\le m\ll\log^4T.
$$
A square $m$ would give two positive squares differing by 1, impossible here. For fixed nonsquare $m$, order all positive integer solutions by $w=p+q\sqrt m=p+\sqrt{p^2+1}\le2T+1$. They are units of norm $-1$ in $\mathbb Z[\sqrt m]$, since the negative conjugate gives an inverse in that ring. The quotient $z>1$ of consecutive units has norm $1$ and trace $z+z^{-1}=2a$ for an integer $a\ge2$. Hence $z\ge2+\sqrt3$, uniformly in $m$, and there are $O(\log T)$ solutions per $m$ even without requiring $p,q$ prime. Their total contribution is $O(\log^6T)=o(T/\log T)$, proving the lemma.

In particular replacing $v_q(B_T)$ by $N_T(q)$ inside a minimum with any nonnegative integer $k_q$ changes the total logarithmic mass by at most $H_T=O(T/\log T)$. This conclusion would be false if the definition of $N_T(q)$ were replaced, without further argument, by the indicator of $q\mid B_T$.
