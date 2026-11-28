# Root concentration and the leading coefficient after primitive normalization

Let $G=L(2,\chi_{-4})$ for the odd primitive character of conductor four. Use Litsey v7's fixed unshifted design $(n,b,q,g,h)=(58,9,3,5,3)p$ at a rational prime $p$, and write $\Delta_p(X)=\det(A_p^0+XL_p)\in\mathbb Q[X]$. All limits below run over primes. The eventual degree is $m=53p$. If $\lambda_p=(53p)!\,D_p$ is Litsey's positive clearing scalar, put
\[
 Q_p=\lambda_p\Delta_p,\qquad C_p=\gcd_j|[X^j]Q_p|,\qquad
 P_p=\pm Q_p/C_p,\qquad q_p=\operatorname{lc}P_p>0.
\]
Thus $q_p$ is the least common denominator of all the coefficients of the **monic** polynomial $\Delta_p/\operatorname{lc}\Delta_p$. For a complex polynomial $F=a\prod_i(X-z_i)$ use the multiplicative Mahler measure $M(F)=|a|\prod_i\max(1,|z_i|)$, with multiplicities. All logarithms are natural.

Use the following conservative constants. Litsey's actual decay rate exceeds $D$ and his interval exponent is $\rho$. The previously proved weighted upper bound on $p^{-2}\log\|\Delta_p\|_1$ is strictly below $U$ in the limit.
\[
 D=6447.47,\quad \rho=278.376313578,\quad U=911.786,\quad
 B=569\log 2-710,\qquad
 f(z)=\frac{(D+z)((D+z)/\rho-1/2)}{106}.
 \tag{1}
\]
Litsey's Theorem 5.1 is used on the *rational* determinant and its full real interval. The normalizing scalar in (3.5) of his paper does not enter that theorem. [Litsey v7, Theorem 5.1 and Section 8](https://hexagonmath.org/pdf/2610.00187v7) · [Weighted coefficient estimate, (1)](../DET-proposal-alephnan-20261125-prime-norm/weighted-height.md)

## Theorem

For each sufficiently large prime define
\[
 z_p=p^{-2}\log M(\Delta_p),\qquad b_p=p^{-2}\log|\operatorname{lc}\Delta_p|.
\]
Then $B-o(1)\le b_p\le z_p\le U+o(1)$ and
\[
\begin{split}
 p^{-2}\log M(P_p)&\ge f(z_p)-o(1),\\
 p^{-2}\log(\lambda_p/C_p)&\ge f(U)-U-o(1),\\
 p^{-2}\log q_p&\ge B+f(U)-U-o(1).
\end{split}\tag{2}
\]
In particular, the last lower rate exceeds **573.29**. The lower rate for $M(P_p)$ exceeds **1245.30**. Formula (2) controls the integer **after the full content is divided out**, without any hypothesis about $G$.

For $0<s<\rho$ let $K_p(s)$ count the complex roots, with multiplicity, satisfying $|\beta-G|\le e^{-sp}$. Then
\[
 \liminf_{p\to\infty}\frac{K_p(s)}p
 \ \ge\ \max\left(0,\frac{D+B-53s}{\rho-s}\right).
 \tag{3}
\]
In particular there are more than $22p$ roots within $e^{-p/10}$, more than $15p$ within $e^{-50p}$, and more than $4.66p$ within $e^{-100p}$, eventually. Each disk contains at least one point for every fixed $s<(D+B)/53$. On the density-at-least-$53^{-3}$ set of primes of the earlier local-factor theorem, there is a single irreducible factor with **at least 23 distinct conjugate roots** inside the first disk.

## 1. Size of the rational leading coefficient

At all sufficiently large prime indices the top-coefficient formula of #17 gives $\operatorname{lc}\Delta_p=u_p k_p$, with $k_p=\det\binom{S}{E}\ne0$. The $d=53p$ upper slope rows are $S_{ij}=[z^{s_0+i-j}]\,(1-z)^{h+q}(1-z^2)^{-1/2}$, where $s_0=16p$. The $g=5p$ lower rows $E_{ij}$ are integral linear combinations of
\[
 Z(A,B')=\frac{H_A-H_{B'}}{A-B'},
 \quad A=L+i+v,\quad B'=b+j+w,\quad
 L=70p,\quad 0\le v\le h,\quad 0\le w\le q .
\]
The indices satisfy $0\le i<g$, $0\le j<n$, $A>B'$. The scalar obeys $p^{-2}\log|u_p|\to1417\log 2$. [Top-coefficient formula (1) and eventual nonvanishing](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md)

Write $\mathcal L_k=\operatorname{lcm}(1,\ldots,k)$. The two separate denominators in the harmonic quotient show that the whole lower row $i$ is cleared by
$\mathcal L_{L+i+h}\mathcal L_{L+i+h-b}$. A nonzero upper entry of offset $v$ has denominator dividing $2^v$ by its binomial expansion. In any product contributing to the determinant the $d$ upper rows use distinct column indices, whose sum is at least $\binom d2$. Their total nonnegative offset is at most $d s_0$. Hence the nonzero rational $k_p$ has magnitude at least
\[
 2^{-d s_0}\prod_{i=0}^{g-1}
 \bigl(\mathcal L_{L+i+h}\mathcal L_{L+i+h-b}\bigr)^{-1}.
\]
The prime number theorem gives $\log\mathcal L_k=k+o(k)$ uniformly in these row indices as $p\to\infty$. The two lower-row costs total $(710+o(1))p^2$, since $5(73+64)+25=710$. The upper cost is $848p^2\log2$. This proves $b_p\ge B-o(1)$. The upper bounds for $b_p,z_p$ follow from $|\operatorname{lc}F|\le M(F)\le\|F\|_1$ and the pinned weighted determinant estimate.

## 2. How much root proximity the real interval forces

Write $r=e^{-\rho p}$ and define the truncated proximity (in units of $p$) of a root $\beta$ by
\[
 t_\beta=\min\{\rho,\ \max(0,-p^{-1}\log|\beta-G|)\},
\]
taking $t_\beta=\rho$ when $\beta=G$. The exact integral
\[
 \frac1\pi\int_0^\pi\log|G+r\cos\theta-\beta|\,d\theta
    =\log(r/2)+\log |w|,\qquad
 (w+w^{-1})/2=(\beta-G)/r,\quad |w|\ge1
\]
follows by factoring the difference at $e^{i\theta}$ and averaging $\log|e^{i\theta}-a|$ over the full unit circle. The latter average is $\log^+|a|$, from the logarithmic power series and the integrable boundary limit. The identity includes a root on the interval or at an endpoint. Since $|w|\ge\max(1,|\beta-G|/r)$, the average is at least $\log\max(r,|\beta-G|)-\log2$.

For the fixed real $G$, this last bound is at least
$\log^+|\beta|-p t_\beta-O(1)$ with an absolute constant uniform in $p,\beta$. Indeed if $|\beta-G|<1$ then $|\beta|\le1+|G|$, and otherwise $|\beta|\le(1+|G|)|\beta-G|$. Sum over the $m$ roots with the leading coefficient and use Theorem 5.1 to bound the average of $\log|\Delta_p|$ from above. With $S_p=\sum_\beta t_\beta$ counted with multiplicity, this gives
\[
 S_p/p\ge D+z_p-o(1). \tag{4}
\]
Since $S_p\le (m-K_p(s))s+K_p(s)\rho$, (3) follows. On the specified positive-density set every rational irreducible factor has degree divisible by 53 by #34. The weighted average over factors of their fractions of roots in the disk equals $K_p(s)/m$. At $s=1/10$ this exceeds $22/53$. At least one irreducible factor attains that fraction, has degree at least 53, and has simple roots in characteristic zero. It therefore has at least 23 distinct roots in this disk. [Local-factor theorem](../DET-proposal-alephnan-20261124-pencil-roots/proof.md)

## 3. A discriminant inequality allowing repeated irreducible factors

For the actual $\Delta_p$, each complex root has multiplicity at most $(p-1)/2$ for every sufficiently large $p$. In fact the scaled polynomial $p^{2n}\Delta_p(Y/p^2)$ has integral coefficients at $p$ and unit leading and constant terms. Up to a scalar and a sign substitution its reduction is $\overline D_0(\overline D_+\overline D_-)^{(p-1)/2}$, where the three fixed degree-53 polynomials have squarefree pairwise coprime reductions for all sufficiently large primes. Divide by the leading unit to get a monic integral polynomial. Its roots in an algebraic closure of $\mathbb Q_p$ are integral, so a root of characteristic-zero multiplicity $w$ gives a reduction of multiplicity at least $w$. The three fixed factors are separable and pairwise coprime over $\mathbb Q$ by #34, which removes only finitely many primes from this argument. An embedding of the finite splitting field into $\overline{\mathbb Q}_p$ preserves characteristic-zero multiplicities. Denote by $w_*$ the maximum of these multiplicities. [Full reduction (2) and irreducibility checks](../DET-proposal-alephnan-20261124-pencil-roots/proof.md) · [Support theorem and the finite exceptional set](../DET-proposal-alephnan-20261124-taylor-support/support.md)

Factor the positive-leading primitive $P_p=\prod_i F_i^{e_i}$ over $\mathbb Z$ with primitive distinct irreducible positive-leading factors. Write $a_i=\operatorname{lc}F_i$. Assign each distinct complex root $\beta$ of $F_i$ its weight $w_\beta=e_i$. The nonzero integer
\[
 \mathcal D=\left|\prod_i\operatorname{disc}(F_i)^{e_i^2}
                 \prod_{i<j}\operatorname{Res}(F_i,F_j)^{2e_i e_j}\right|
 \ge 1
\]
uses the discriminant 1 for linear factors. Multiplication of the usual root formulas gives
\[
 \log\mathcal D=
 \sum_i2e_i(m-e_i)\log a_i+
 \sum_{\beta\ne\gamma} w_\beta w_\gamma\log|\beta-\gamma| ,
 \tag{5}
\]
where pairs in the last sum are ordered. This avoids taking the zero discriminant of a polynomial with repeated roots.

For distinct roots we have
\[
 \log|\beta-\gamma|\le\log2+
 \log^+|\beta|+\log^+|\gamma|-p\min(t_\beta,t_\gamma).
\]
When both proximities are positive, use the triangle inequality about $G$; if either vanishes, use $|\beta-\gamma|\le2\max(1,|\beta|)\max(1,|\gamma|)$. All $a_i\ge1$. Substituting in (5) therefore gives
\[
 2m\log M(P_p)\ \ge\
 p\int_0^\rho\!\left(K_p(v)^2-
       \sum_{t_\beta\ge v}w_\beta^2\right)dv-O(m^2).
\]
Here $K_p(v)$ inside the integral counts root multiplicities; its endpoint value at $0$ does not affect the integral. The integral of $K_p$ is $S_p$. The subtracted integral is at most $w_*S_p$. Cauchy–Schwarz gives $\int K_p^2\ge S_p^2/\rho$. Thus
\[
 2m\log M(P_p)\ge p\bigl(S_p^2/\rho-w_*S_p\bigr)-O(m^2). \tag{6}
\]
This estimate requires no lower bound on $|P_p(G)|$. In particular, it also covers a hypothetical equality $\Delta_p(G)=0$ at a particular index.

Now $m=53p$, $w_*/p\le1/2$, and $D+z_p\ge D+B-o(1)>\rho/4$. The function $s\mapsto s(s/\rho-1/2)$ is increasing in this range. Equations (4) and (6) prove the first line of (2). Multiplicativity of $M$ under scalar multiplication gives the exact identities
\[
 \log(\lambda_p/C_p)=\log M(P_p)-p^2z_p,\qquad
 \log q_p=\log(\lambda_p/C_p)+p^2 b_p .
\]
The function $f$ increases on $[B,U]$ while $f(z)-z$ decreases there, as its derivative is $(2(D+z)/\rho-1/2)/106-1$. This proves the other two lines.

## 4. The signed conjugate test in the new normalization

Suppose $G$ has exact algebraic degree $t\ge2$ with primitive minimal polynomial $T$ of positive leading coefficient $a$. Every fixed conjugate is integral above all sufficiently large primes, whereas every root of $\Delta_p$ has $p$-adic valuation $-2$ there. Thus the resultant is nonzero. For the other fixed conjugates $\alpha$ we have $|\Delta_p(\alpha)|\le(1+|\alpha|)^m M(\Delta_p)$. Using $\Delta_p$ at *all* $t$ places, the absolute resultant is
\[
 a^m(q_p/|\operatorname{lc}\Delta_p|)^t
             \prod_{\sigma}|\Delta_p(\sigma G)|\ \ge 1.
\]
Consequently, on every sufficiently large prime sequence,
\[
 \frac{\log q_p}{p^2}\ \ge\
 b_p+\frac{D-(t-1)z_p}{t}-o(1)
 \ \ge\ B+\frac{D-(t-1)U}{t}-o(1).                         \tag{7}
\]
For $t=2,3,4$ the constants on the right are respectively greater than $2452.24$, $1225.70$, and $612.42$. Thus, for instance, $\liminf_p p^{-2}\log q_p<2452.24$ would exclude exact degree two using just the actual monic denominator, without separately estimating the signed value at the fixed conjugate. The unconditional floor in (2) excludes searching for a subsequence with $p^{-2}\log q_p<573.29$. For $t\ge5$ the **uniform** threshold $B+(D-(t-1)U)/t$ is below this floor. The stronger first inequality of (7) keeps both measured quantities $b_p,z_p$ and may behave differently.

The earlier weighted-height criterion called for enough raw content $C_p$ relative to the chosen clearing. Equation (2) gives an unconditional lower bound on $\lambda_p/C_p$ and on the leading coefficient after removing that content. Equation (7) restates the positive target in terms of an intrinsic integer available in any rational normalization. A direct signed estimate at $\alpha$, a sharper coefficient estimate or a determination of the actual asymptotics of $q_p$ can improve the test. None of (2), (3) or (7) determines the algebraic degree of $G$.
