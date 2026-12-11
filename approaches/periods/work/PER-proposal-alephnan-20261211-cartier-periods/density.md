# Reduced denominators outside a sparse exceptional set

All notation here is from [the rate check](proof.md). We count primes common to the two reduced denominators at indices within a short multiplicative interval. Their square poles cancel in the difference. Independently, the same difference has an exponentially large dyadic numerator. This gives both contributions after arbitrary reductions to primitive terms.

## Exceptional slopes

Let $z_m=b_m/a_m=u_m+s v_m$ with $u_m,v_m\in\mathbb Q$ and $s=\sqrt3>0$. We show that the positive rational numbers $u_m/v_m$ for $m\ge1$ are pairwise distinct. Write $w_m=-\bar z_m$. Both $z_m,w_m$ are positive alternating approximants, with increments of alternating sign beginning positive. In each sequence the absolute ratio of successive increments is at most $1/4$. Indeed by (3) that ratio is
$$
   \frac{2m^2}{(m+1)^2}\frac{a_{m-1}}{a_{m+1}}
$$
or its conjugate. For both signs $a_n/a_{n-1}>4$ at $n\ge2$ by (1) and $a_1>1$. This gives the bound also at $m=1$. Thus the sequences stay between their second and first terms.

Put $R_m=z_m/w_m$ and $D_m=(z_m-z_{m-1})/(w_m-w_{m-1})$. Direct substitution at $m=1,2$ yields $1<z_2/w_1\le R_m\le z_1/w_2<20$. For $m\ge2$,
$$
 D_m=\frac{1+s}{s-1}\frac{\bar a_m\bar a_{m-1}}{a_m a_{m-1}}>50 .
$$
In fact $\bar a_j/a_j\ge(3+s)/(3-s)$ for $j\ge1$, by the first two terms and positive induction in (1). Now
$$
 R_m-R_{m-1}=\frac{z_m-z_{m-1}}{w_m}
                  (1-R_{m-1}/D_m)\qquad(m\ge2).
$$
The signs alternate and the magnitudes decrease strictly since their successive ratio is bounded by $(w_1/w_2)/(4(1-20/50))<1$. Consequently the $R_m$ are distinct, as are $u_m/v_m=s(R_m-1)/(R_m+1)$. In particular $v_m\ne0$.

For a prime $\ell>3$ set $\chi=(-1)^{(\ell-1)/2}$. By [(9)](cartier.md), if $n=m\ell+j$, $m\ge1$ fixed, $0\le j<\ell$, and $a_j$ is a unit at every place over $\ell$, then for all sufficiently large $\ell$,
$$
 a_n\text{ is a unit there},\qquad
       \ell^2 x_n\equiv \chi u_m+r v_m\pmod\ell .                     \tag{13}
$$
We simply divide the two congruences, excluding the finitely many primes at which the fixed $a_m$ or its conjugate is a nonunit and those in the denominators of the fixed slope and components. Thus for each $r$ there is at most one pair $(m,\chi)$ for which the right side is identically zero. The exceptional slopes are exactly $\pm u_m/v_m$ for this residue test. All other fixed pairs give a pole of order two for large primes under the unit condition.

**Full block congruence.** Throughout a block $m\ell\le n<n'<(m+1)\ell$ the element $a_n b_{n'}-b_n a_{n'}$ is integral at every place over $\ell$. Indeed the consecutive Wronskian $(-2)^n b_1/(n+1)^2$ is a unit. The cross determinant is this Wronskian times the coefficient transferring the term at $n+1$ to $n'$ under (1), and none of the intervening denominators involves $\ell$. In particular if $0\le m<\ell$ and $a_m$ is a unit at every place over $\ell$, then $a_{m\ell}$ is also a unit by (9), and
$$
        b_n-z_{m\ell}a_n \text{ is integral at every place over }\ell
        \qquad (m\ell\le n<(m+1)\ell).
$$
This last statement includes nonunit $a_n$. Where $a_n$ is a unit, $\ell^2 z_n$ is constant modulo $\ell^2$ within the block. Equation (13) identifies its reduction modulo $\ell$ after projection.

## How often the unit condition fails

For fixed integer $M\ge1$ and real $\eta>0$, count primes with $1\le m=\lfloor n/\ell\rfloor\le M$ at which $a_{n-m\ell}$ is a nonunit. For at most $O_{M,\eta}(X^{2/3})$ indices $n\le X$ does this weight, summed with $\log\ell$, exceed $\eta n$.

To see this, restrict first to $X/2<n\le X$ and put $J=\lfloor X^{1/3}\rfloor$. For either residue-field choice of $s$, consider the zeros of $a_j$ for $0\le j<\ell$. Consecutive zeros are impossible by the invertible recurrence between indices $1$ and $\ell-1$ and the value $a_0=1$. If zeros occur at $j$ and $j+d<\ell$ with $d\ge2$, the transfer coefficient taking $a_{j+1}$ to $a_{j+d}$ must vanish. Clearing the factors $(j+2)^2,\dots,(j+d)^2$ gives a polynomial in $j$ of degree $2(d-1)$ with positive integer leading coefficient independent of the sign. Indeed each step in this continuant uses the quadratic $10n(n-1)+3-(2n-1)s$ and the fourth power $2(n-1)^4$ on the preceding two entries. The leading coefficients start at $c_0=1,c_1=10$ and satisfy $c_{i+1}=10c_i+2c_{i-1}$. The polynomial for gap $d$ has leading coefficient $c_{d-1}$.

The primes dividing $\prod_{i\le J}c_i$ have total log weight $O(J^2)$ by the exponential upper bound on $c_i$. For every other $\ell\le X$ the number of successive gaps of length at most $J$ is $O(J^2)$ by counting polynomial roots. Larger successive gaps number at most $\ell/J$. Taking the union over both signs gives $O(X^{2/3})$ indices $j$ for these primes. For each $\ell$ at most $M$ values of $n$ correspond to the same $j$. Thus the total failed weight summed over $X/2<n\le X$ is
$$
              O(XJ^2)+O_M(X^{2/3})\sum_{\ell\le X}\log\ell
                    =O_M(X^{5/3}).
$$
Divide by $\eta X/2$ and sum over dyadic intervals. Call the remaining indices good for $M,\eta$.

## The difference between two projections

Let $n<n'\le(1+\xi)n$ where $0<\xi<1/M$ is fixed and both indices are good. In each block $1\le m\le M$ keep primes in
$$
             n'/(m+1)<\ell\le n/m ,
$$
so both indices are in the same block. Discard the possible exceptional pair, the finitely many small primes and the failed units at either index. For all remaining primes,
$$
 v_\ell(q_n)=v_\ell(q_{n'})=2,\qquad v_\ell(x_{n'}-x_n)\ge0.            \tag{14}
$$
The second assertion follows by dividing the full block congruence by the unit $a_n a_{n'}$ and applying $L_r$. It holds even if intervening $a$ values are nonunits.

Use the [prime number theorem in arithmetic progressions, fixed modulus, p. 2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2) with modulus four and classes $1,3$. Each class contributes at least $(1/(2m(m+1))-\xi/(2(m+1)))n+o(n)$ in its interval, using the shorter interval starting at $(1+\xi)n/(m+1)$. Write $\delta_r=1/(m(m+1))$ if $r=\pm u_m/v_m$ and zero otherwise. The weight retained is at least
$$
   \left(1-\frac1{M+1}-\frac{\delta_r}2-
       \xi\sum_{m=1}^M\frac1{m+1}-(2+\xi)\eta\right)n-o(n).
$$

Let $\Delta=x_{n'}-x_n$. By the real error bound, $|\Delta|\le\exp(-Tn+o(n))$ uniformly. Also $\Delta\ne0$ eventually, since the absolute ratio of successive errors tends to $2/\alpha^2<1$. By [(12)](dyadic.md) applied to both indices and the same dyadic limit, its reduced integer numerator is divisible by $2^{2n-O(\log n)}$. Hence $\log\operatorname{den}(\Delta)\ge(T+2\log2)n-o(n)=2Hn-o(n)$. The product $q_n q_{n'}$ is divisible by this denominator and also by $\ell^4$ for each prime retained in (14), all coprime to this denominator. Consequently
$$
    \log(q_n q_{n'})\ \ge\
       2\left(H+2-\frac2{M+1}-\delta_r-
            2\xi\sum_{m=1}^M\frac1{m+1}-2(2+\xi)\eta\right)n-o(n).       \tag{15}
$$

For any small $\epsilon>0$ let $S$ be the indices with $\log q_n<(H+2-\delta_r-\epsilon)n$. Choose $M$ sufficiently large, then $\xi,\eta$ sufficiently small and positive that the right side of (15) exceeds $(2+\xi)(H+2-\delta_r-\epsilon)n$ eventually. This is possible because the limiting strict margin is $2\epsilon n$ before the vanishing errors. Thus the good indices in $S$ have successive ratios eventually greater than $1+\xi$. Only $O_{r,\epsilon}(\log X)$ of those can occur up to $X$. The failed indices number $O_{r,\epsilon}(X^{2/3})$. This proves (2) since $\delta_r\le1/2$.

## Joint height

Multiply the four rational coordinates of $(a_n,b_n)$ by the unique positive rational number $d_n$ that makes them primitive integers. At odd primes the upper contribution to $\log d_n$ is at most $2\log\operatorname{lcm}(1,\dots,n)$ by the [integrality lemma](cartier.md). The dyadic contribution is $(n/2+O(\log n))\log 2$ by (11), since the element and both components have minimum valuation differing by at most one via conjugation. At all odd primes the possible *negative* contribution is bounded by twice the valuation of $\operatorname{lcm}(1,\ldots,n)$ at that prime. Indeed the minimum coordinate valuation of the previous pair is at least minus that bound and the consecutive Wronskian has valuation $-2v_\ell(n)$ there, since the norm of $b_1$ is $-1/2$. At primes in the retained blocks of (13), without any slope exclusion, the contribution is exactly $2\log\ell$ because $b_n$ has a double pole. Those primes already have total log weight at least $(1-1/(M+1))n-o(n)$ in natural density, and the overall log lcm is $n+o(n)$. Sending $M$ to infinity proves $\log d_n/n\to2+\frac12\log2$ in natural density.

The maximum absolute primitive coordinate thus has log rate $H+2$ in density. Finally scale $a_n$ by $2^{\lceil n/2\rceil+6}$ to make it integral in $\mathbb Z[s]$. Use the same power of two for $b_n$ with the additional odd lcm squared there. This suffices since (11) gives $\nu(a_n)\ge-n/2-1$, $\nu(z_n)\ge-4$ and taking components loses at most one in valuation. The projection of the quotient has denominator dividing the norm of the integral $a_n$ times that odd lcm squared and the fixed slope denominator. This gives the all-index upper estimate in (2).
