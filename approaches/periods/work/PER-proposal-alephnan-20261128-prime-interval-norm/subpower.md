# Unconditional radical and norm estimates at unbounded orders

Fix a normal number field $F$ of degree $k$, constants $0<c_0<c_1$, and $C>0$. The rational support product $s_F(w)$ and the interval congruences are as in [Theorem 3](radical.md).

**Theorem 6.** For any fixed
\[
   0<\delta<\frac1{\max(3,k+1)},\qquad \rho=1-(k+1)\delta>0,
\]
there are $\kappa>0$ and $m_0$ such that, for every $m\ge m_0$, every $w\ne1$ reducing to one throughout $(c_0m,c_1m)$ and satisfying
\[
               h(w)\le Cm\exp((\log m)^\delta)
\]
has $\log s_F(w)>\kappa(\log m)^\rho$. In particular any fixed finite set of primes fails to contain its support at this height. The theorem is unconditional.

**Corollary 7.** Fix a primitive irreducible $T$ of degree $d\ge2$ and take $F$ to be its normal splitting field. In the positive-width triangle prime strip (10), at every order $1\le n\le\exp((\log m)^\delta)$ and for all sufficiently large $m$,
\[
        |R|>m^{\kappa'},\qquad
        \log\operatorname{rad}|R|\gg(\log m)^\rho,\qquad
        P^+(R)\gg(\log m)^\rho.                                    \tag{23}
\]
The constants can depend on $T,c_0,c_1,\delta$. In particular the order may tend to infinity, in any fixed degree. The stronger radical power $\operatorname{rad}|R|>m^{\kappa'}$ at bounded orders remains [Corollary 4](radical.md).

## Uniform upper and lower counts through a growing set of primes

Nonidentity torsion eventually fails the interval congruences in the fixed field. For nontorsion $w$, let $g$ be the largest exponent of an exact power $w=v^g$ in $F^\times$, as in [Corollary 5](growing.md). Northcott gives $g\ll_F h(w)$. Suppose
\[
       \log s_F(w)\le\kappa(\log m)^\rho,
       \qquad X=16(\log m)^\delta .                                \tag{24}
\]
Fix the lower cutoff $\ell_0$ in Theorem 1, Section 2. Consider **any** prime $\ell\in[\ell_0,X]$ such that $w$ is not an $\ell$th power in $F$. Its associated fields $L=F(\zeta_\ell)$ and $E=L((\sigma w)^{1/\ell}:\sigma\in\operatorname{Gal}(F/\mathbb Q))$ satisfy $N_E\ge\ell N_L$ by the norm and Kummer argument in Theorem 3. The rational ramification set of $E$ is contained in the prime divisors of $D_F\ell s_F(w)$ and $N_E\le k(\ell-1)\ell^k$. Serre's inequality gives a constant $A=A_F$ such that
\[
 \log(D_E N_E^{N_E})\le A\ell^{k+1}(1+\log\ell+\log s_F(w))
 \le A16^{k+1}\left(o(\log m)+\kappa\log m\right) .              \tag{25}
\]
The little-oh bound is uniform in $w$ and $\ell$ here. Indeed $(\log m)^{(k+1)\delta}(1+\log X)=o(\log m)$, and $(k+1)\delta+\rho=1$. Choose $\kappa$ so small that $bA16^{k+1}\kappa<1/4$, where $b$ is the absolute exponent in (6) of Theorem 1. Then $c_1m\ge(D_E N_E^{N_E})^b$ for all sufficiently large $m$. This verifies the varying-field upper-count range at every such $\ell$.

For the corresponding lower field $L$, only $D_F$ and $\ell$ can give ramification, and $N_L\le k(\ell-1)$. The same discriminant inequality gives
\[
    \log D_L\ll_F\ell\log(2\ell),\qquad
    D_L^{1/N_L}\ll_F\ell^2 .                                     \tag{26}
\]
The second inequality uses $\log D_L/N_L\le \log\operatorname{rad}(D_F)+\log\ell+\log N_L$. In the Lagarias–Odlyzko lower count the required quantity $10N_L(\log D_L)^2$ is $O_F(X^3(\log(2X))^2)=o(\log m)$ since $3\delta<1$. Stark's normal-field exceptional zero bound gives $1-\beta_0\gg_F\ell^{-2}$, so at $y=c_0m,c_1m$ we have $(1-\beta_0)\log y\gg_F(\log m)^{1-2\delta}$. The other relative error in (8) is $O(N_L\log m\exp(-c\sqrt{\log y/N_L}))=o(1)$ uniformly for $\ell\le X$. These inequalities verify (8) at both endpoints over the entire range in (24). [Analytic inputs and the split-prime comparison](prime-interval.md#2-the-unconditional-comparison-is-uniform-in-both-fields)

All the $L$-split primes in the interval split in $E$. Equations (6) and (8) with $N_E\ge\ell N_L$ contradict this by the fixed choice of $\ell_0$. We have proved *simultaneously* for every $\ell_0\le\ell\le X$ that $w$ is an $\ell$th power in $F$. By the exact-power Bézout argument these distinct primes all divide $g$. The prime number theorem yields, uniformly for large $m$,
\[
             \log g\ge\sum_{\ell_0\le\ell\le X}\log\ell\ge X/2.
\]
In particular $\exp((\log m)^\delta)\le g^{1/8}$. The height hypothesis, exact power and Northcott bound now give
\[
          h(v)\le Cm g^{-7/8},\qquad
          g\ll_{F,C} m\exp((\log m)^\delta)=m^{1+o(1)}.             \tag{27}
\]

## The small-order range still has a saving

Apply the three divisor ranges of [Theorem 3](radical.md#counting-orders-after-extracting-a-high-power) to reductions of $v$ above the split rational primes of $I_m$. For orders $d\mid g$ with $d\le\sqrt g$, (27) bounds the log norm of the numerator of $v^d-1$ by $O_{F,C}(m g^{-3/8}+1)$. The total count is at most $O_{F,C,I}(\tau(g)(m g^{-3/8}+1)/\log m)$. For $\sqrt g<d\le\sqrt m$ the Brun–Titchmarsh count remains $O_I(m\tau(g)^2/(\sqrt g\log m))$. For $d>\sqrt m$ the count of integers in the progression is $O_I(\tau(g)(1+\sqrt m))$. Now $g\to\infty$, $g\le m^{1+o(1)}$ and $\tau(g)=g^{o(1)}$. All three terms are $o(m/\log m)$, contradicting the fixed-field split-prime count. This proves Theorem 6.

For Corollary 7 take any quotient of two different conjugate evaluations of $P$ in $F$. In (10), #93 gives $h(w)\ll_T n(m+n)+n\log(n+1)\ll_T nm$. Under the present order bound it meets Theorem 6. By the triangle congruences, $w\ne1$, $R\ne0$, and $s_F(w)\mid\operatorname{rad}(aR)$ for fixed leading coefficient $a$. Thus $\log\operatorname{rad}|R|\gg(\log m)^\rho$, and Chebyshev gives the claimed largest prime. As $s_F(w)\to\infty$, the quotient eventually always has a prime valuation outside the divisors of $a$. The unconditional assertion of Corollary 5 now gives $|R|>m^{\kappa'}$ throughout the stated range. No Riemann hypothesis or $abc$ conjecture enters (23).

The proof leaves the unconditional problem open at orders as large as a fixed multiple of $m$. At the unramified interval primes, $v_{\mathfrak p}(w-1)=2$ yields $h(w)+\log2\ge h(1-w)\ge2\sum_{p\in I_m}\log p=(2(c_1-c_0)+o(1))m$. The available upper bound at those orders is quadratic in $m$. Effective bounds for $S$-unit equations $x+y=1$ require *both* summands to lie in the fixed $S$-unit group. Here $1-w$ has a positive valuation above every interval prime. [Győry, *Bounds for the solutions of S-unit equations and decomposable form equations II* (2019), equation (1.a)](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf)
