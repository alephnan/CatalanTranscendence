# Saturated coordinates on the original interval

Put $P=\pi/4$, $G=L(2,\chi_{-4})$, $a_j=[u^j]f_1$, $c_j=[u^j]\,(f_1f_2)$, $A_l=\sum_{j=0}^l a_j$ and $C_l=\sum_{j=0}^l c_j$, where
$$
 f_h(u)=\sum_{n\ge0}\frac{[-u/(2-u)]^n}{(2n+1)^h}.
$$
The product is formed before truncation. Write $\lambda=\lambda_m=-a_{m+1}>0$, $Z_l=(A_l,C_l)/\lambda$ and $K_m=\operatorname{conv}\{Z_l:m\le l\le4m\}$. The imported coefficient estimates give
$$
 \lambda\asymp 2^{-m}m^{-3/2},\qquad
 Z_l=(P,PG)/\lambda+O(1)\quad(l\ge m).                         \tag{1}
$$
In particular the diameter of the entire array in these units is bounded independently of $m$. All estimates below allow any sequence of integers $m$ tending to infinity, including a subsequence. A positive quantity bounded by $\exp(o(m))$ has $\log^+$ divided by $m$ tending to zero. We assign bounded height to zero. For a rational vector, denominator means the least positive common denominator.

For integral weights $w_l$ let $S=\sum_l w_l$, $(U,V)=\sum_l w_l(A_l,C_l)$. Call the array saturated here if $\operatorname{den}((U,V)/\lambda)\le\exp(o(m))$. This definition uses the two actual sums. The reduced denominator of their quotient $V/U$ can be exponentially large.

**Lemma 1 (positive anchors).** For any prescribed indices $m\le l\le4m$ and $0<\epsilon_m\le1$ with $1/\epsilon_m\le\exp(o(m))$, there are nonnegative integer weights of positive mass $S\le\exp(o(m))$ with a saturated sum and
$$
 \left\|\frac{(U,V)}{S\lambda}-Z_l\right\|\le\epsilon_m .
$$
The bounds are uniform in $l$.

**Proof.** Theorem 3 of PR 98 preloads movable nonnegative integer allocations of total size $O(m^{10})$, then removes prime powers through three triangular modular steps. Put $H=\lceil C m^{10}/\epsilon_m\rceil$ additional fixed units at the desired cutoff *before* choosing any residues. This adds an allowed right-hand side at each step. Every pivot in the first step is a unit, the cross-prime congruences at shared indices use CRT, and the two remaining steps use units preserving the equations already imposed. The bounds on the initial pole orders hold at every cutoff in $[m,4m]$ and hence for the enlarged initial sum. Thus precisely the same modulus bound applies to the final $U,V$. The odd denominator of each divides $\operatorname{odden}(\lambda)h_m$ for a single $h_m=\exp(o(m))$ depending only on $m$. The numerator of $\lambda$ is a power of two. At 2 the sums at cutoffs $l\ge m$ have valuation at least $m-O(\log m)$, by the common dyadic zero, while $v_2(\lambda)\le m+O(\log m)$. This proves saturation. The additions and transfers preserve the $H$ fixed units. By (1), the remaining $O(m^{10})$ units change the mean by at most $\epsilon_m$ for a suitable absolute $C$. [PR 98, Theorem 3 and its three pivot steps, exact revision](https://github.com/alephnan/CatalanTranscendence/blob/8b2b19c92591c81e7173a7fd3540cd206917d2ba/approaches/periods/work/PER-proposal-alephnan-20261128-interpolation-arithmetic/saturation.md)

**Theorem 2 (positive realization).** Suppose $z_m\in K_m\cap\mathbb Q^2$ has common denominator at most $\exp(o(m))$ and Euclidean distance to $\partial K_m$ at least $\rho_m>0$, with $1/\rho_m\le\exp(o(m))$. There are nonnegative integer weights on $[m,4m]$ with $1\le S\le\exp(o(m))$ and
$$
                           (U,V)/(S\lambda)=z_m .                         \tag{2}
$$

**Proof.** Approximate each vertex of $K_m$ within $\rho_m/2$ by a positive anchor as in Lemma 1. The support function of their convex hull falls short of that of $K_m$ by at most $\rho_m/2$ in every unit direction, so this new hull contains $z_m$. A point in a planar polygon is a convex combination of at most three vertices. Choose an affinely independent such set, allowing a singleton or segment when appropriate. The barycentric coefficients are nonnegative rationals with denominators at most $\exp(o(m))$. Indeed the anchor means and $z_m$ have such denominators, and their pairwise differences have bounded real size by (1). The numerators and denominators of those differences, of their two-by-two determinants, and of the resulting ratios therefore have subexponential size. For a segment use a nonzero coordinate difference. If an anchor has mass $S_i$ and barycentric coefficient $\theta_i$, multiply its weights by $D\theta_i/S_i$ with $D$ the product of the at most three masses and the denominators of the $\theta_i$. These are nonnegative integers, the new total mass is $D\le\exp(o(m))$, and the mean equals $z_m$ exactly. Its sum is saturated by (2). $\square$

**Theorem 3 (signed phase test).** Let $p_m/q_m$ be reduced, $q_m>0$, and assume $|G-p_m/q_m|/\lambda_m\le\exp(o(m))$. The following conditions are equivalent along the given sequence.

1. There are signed integer weights on $[m,4m]$ with $S\ne0$, $\sum_l |w_l|\le\exp(o(m))$, $U\ne0$, saturated sum and $V/U=p_m/q_m$.
2. There are integers $s_m\ge1,k_m$ with $s_m\le\exp(o(m))$ and $|s_mP/\lambda_m-k_m q_m|\le\exp(o(m))$.

In condition 2, $P/\lambda$ may be replaced by the computable rational $A_m/\lambda$. If $\log q_m\ge c m$ for a fixed $c>0$, all choices eventually give the same fraction $k_m/s_m$ across any two witnessing sequences. Positive weights additionally force the normalized mean to lie in $K_m$. When $z_m=(k_m q_m/s_m,k_m p_m/s_m)$ lies in the interior with the distance bound of Theorem 2, that theorem realizes the same slope with nonnegative weights.

**Proof.** Change all signs if necessary so that $S>0$. Let $b=\operatorname{den}((U,V)/\lambda)$. Coprimality gives $b(U,V)/\lambda=k(q,p)$ for a nonzero integer $k$. Equation (1) now gives $|bSP/\lambda-kq|\ll b\sum|w_l|\le\exp(o(m))$. This accounts for a genuinely nonzero $s=bS$.

Conversely $z=(kq/s,kp/s)$ has common denominator at most $s$. Equation (1), condition 2 and the slope assumption imply $z-(P,PG)/\lambda=O(\exp(o(m)))$ in each coordinate. The first coordinate is eventually positive since $P/\lambda$ grows exponentially. Start with the normalized mean of any positive anchor from Lemma 1. We describe two rational changes of this mean that preserve mass and span the plane with coefficients of polynomial size.

Write $r_j=c_j/a_j=s(j)H_j+t_j$ as in equations (2)–(3) of PR 77. The four rational rows $M_i=(\alpha_i,\alpha_i s(j+i),\alpha_i\beta_i,\alpha_i(\tau_i+s(j+i)\eta_i))$ for $0\le i<4$ express $(a_{j+i},c_{j+i})/a_j$ as $(M_{i1},M_{i2}H_j+M_{i3}t_j+M_{i4})$. The recursions, determinant and two row operations appear in the [four-shift calculation](moves.md). For all large $j$ there are integer combinations, with coefficients polynomially bounded in $j$, giving $K(j)a_j(1,0)$ and $K(j)a_j(0,1)$ for a fixed nonzero integer polynomial $K$. At $j=m+1$ each increment is the difference of two consecutive cutoffs, and the normalized pure changes have size $|K(m+1)|$. The two differences between $z$ and the anchor mean have rational numerators and denominators of subexponential size. The same holds after division by $K(m+1)$. Apply these rational multiples of the two pure moves to the mass-one anchor, then multiply by a common positive denominator covering its initial mass, both correction coefficients and their integer combinations. This gives integer weights of nonzero positive total mass and subexponential absolute mass, with mean $z$ and saturated sum. Their slope is $p/q$.

Replacing $P$ by $A_m$ costs $O(s)$ in the phase inequality. Two distinct witness fractions differ by at least $1/(s s')$, whereas their distance is at most $\exp(o(m))/q$. This proves the last uniqueness claim. The distance bound for positive sufficiency is imposed only where stated. $\square$

**Continued-fraction version.** Under $\log q_m\ge cm$, condition 2 is equivalent to the following test on the known irrational number $x_m=P/(\lambda_m q_m)$. Its regular continued fraction must have a convergent $k'/s'$ with $s'\le\exp(o(m))$ whose next denominator $s^+$ satisfies $q_m/s^+\le\exp(o(m))$. Each height condition is along the same sequence of indices. To verify this, reduce $k/s$ in the phase inequality. Then $|s'x_m-k'|\le\exp(o(m))/q_m$ and $s'\le\exp(o(m))$, so Legendre's criterion $|x_m-k'/s'|<1/(2s'^2)$ applies eventually. For a convergent, the exact complete-quotient formula gives
$$
 \frac{1}{s^++s'}<|s'x_m-k'|<\frac1{s^+}.
$$
The lower bound forces $s^+\ge q_m\exp(-o(m))-s'$, while the upper bound proves the converse. This is a test on a moving real number; the argument establishes no frequency of hits. [F. Beukers, *Elementary Number Theory*, §8.1, Corollary 8.1.4 and Theorem 8.1.5](https://webspace.science.uu.nl/~beuke106/getaltheorie/getalscript.pdf)

**Finite denominator lists.** Fix a common envelope $B_m\ge2$ with $\log B_m=o(m)$. All $q$ satisfying the rational phase test with $1\le s\le B_m$ and $|sA_m/\lambda-kq|\le B_m$ belong to an explicit list of size
$$
                     O(B_m^2)\exp\!\big(O(m/\log m)\big)=\exp(o(m)).
$$
This holds across all heights at the given index. Enumerate the positive integers $t$ lying within $B_m$ of $sA_m/\lambda$, for each allowed $s$, and take their positive divisors. There are $O(B_m^2)$ such integers, each of logarithm $O(m)$, and every admissible $q$ divides one of them. For completeness, in the divisor count for any $t\le\exp(Cm)$ the primes $\le\sqrt m$ contribute at most $O(\sqrt m\log m)$ to $\log\tau(t)$. For the larger primes their exponents sum to $O(m/\log m)$ and $\log(e+1)\le e\log2$ for exponent $e\ge1$. This proves the displayed bound. For signed arrays with common bounds on mass and denominator, the proof of Theorem 3 provides such an envelope after taking products. Thus the eligible denominators have zero limiting proportion in every block $[\exp(cm),2\exp(cm)]$, $c>0$. The list may still contain individual exceptional denominators.
