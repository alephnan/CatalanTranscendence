# The dual determinant gives the matching rate

The lower bound (19) is sharp as an exponential rate. With the [same shifted primitive normalization and constants](insertions.md),
$$
 \lim_{n\to\infty}\frac1n\log\frac{|P_n(G)|}{H_n}=-2\Lambda
             =-\frac92\log3-\frac32\gamma. \tag{25}
$$
Consequently the primitive integer height alone determines the quadratic score away from the critical exponent:
$$
 \frac1n\log(H_n|P_n(G)|)=
            2\left(\frac{\log H_n}{n}-\Lambda\right)+o(1). \tag{26}
$$
An infinite sequence a fixed margin below $\Lambda$ would exclude exact degree two for $G$. A liminf above $\Lambda$ would obstruct the shifted family. Rates at the boundary can depend on subexponential factors.

## 1. Removing a particle gives the reverse comparison

Change the inner base measure to $d\alpha'(x)=x(1+x)d\alpha(x)$. In this file $Z(a,l;v)$ denotes the same positive integral as in the [insertion argument](insertions.md) with this new inner weight. Set
$$
 Z_*=Z(2n-1,n-1;1),\qquad B=Z(2n,n-1;b),\qquad C=Z(2n,n;1/b).
$$
All three have the same compact exterior base $|t|d\sigma(t)/b(t)^3$ and differ by fixed bounded powers of $b(x)$ on the inner interval. The extra $x(1+x)$ preserves the endpoint integrability and the entropy calculation in the [concentration proof](ensemble.md). The three normalized integrals concentrate with speed $n^2$ at the same equilibrium.

We claim
$$
 \limsup n^{-1}\log(B/Z_*)\le -E_0+B_0,\qquad
 \limsup n^{-1}\log(C/Z_*)\le -E_0-B_0. \tag{27}
$$
For the first inequality sample from $B$ and designate one labeled inner variable $Y$. Write $R$ for its one-particle insertion factor from the [proof of (21)](insertions.md). Relative to $Z_*$ it is $\prod_{x\ne Y}|Y-x|^2\prod_t b(t)/|Y-t|$. Choose a probability on $J=[1/4,3/4]$ with bounded density $f$ relative to $\alpha'$, bounded below on a nonempty closed subinterval $J_0$ in its interior. Integrating the designated variable after cancellation gives the exact identity
$$
                     \mathbb E_B[f(Y)/R]=Z_*/(2n B).
$$
For $C$, also designate one exterior variable $S$ and use the two-particle insertion factor in (21), with the other particles as the old configuration. For the designated $S$ the fixed measure is $|s|d\sigma(s)/b(s)$. Take a probability density $g$ relative to this measure supported on $K=[-2,-1]$ and bounded below on an interior interval $K_0$. The parallel identity is
$$
                 \mathbb E_C[f(Y)g(S)/R]=Z_*/(2n\cdot n C).
$$

With probability bounded below by a positive constant the designated $Y$ is in $J_0$, the designated $S$ when present is in $K_0$, and the full empirical measures are in any fixed open neighborhood of equilibrium. Indeed typical configurations have positive fixed fractions in these intervals by (7), and exchangeability gives exactly these fractions, or their product, as the conditional probability for the labels. Endpoints of the selected intervals have zero limiting mass.

On that event the normalized logarithms of $1/R$ have lower bounds arbitrarily close to $E_0-B_0$ and $E_0+B_0$ respectively, by choosing the neighborhood sufficiently small and $n$ sufficiently large. For detail, the one-particle logarithm is a sum of $-2\log|Y-x|$ over the other inner particles and $\log(|Y-t|/b(t))$ over the exterior particles. For two particles the terms over the others are
$$
  -2\log|Y-x|+\log|S-x|,\qquad
  -2\log(|S-t|/b(t))+\log(|Y-t|/b(t)),
$$
together with $\log|Y-S|$. The possible singularities of these sums are positive. Truncate each negative logarithm of a same-species distance from above at a fixed $L$ to obtain a lower bound. The resulting tests are uniformly bounded and continuous on the compact particle arcs times $J_0,K_0$. Omitting the designated particles changes their normalized sums by $O_L(1/n)$. A finite net in $J_0,K_0$ gives uniform convergence of the tests on sufficiently small weak neighborhoods of equilibrium. Now let $L$ increase. The equilibrium integrals converge uniformly for the designated locations: the densities are bounded on neighborhoods of $J_0,K_0$, and the integral of the truncated logarithmic tail there is $O(e^{-L})$ up to a fixed factor. Infinity is harmless since the ratios involving $b(t)$ tend to 1. The two equilibrium potential identities used in (21) give the stated lower bounds. Combining the positive probability, density lower bounds and exact removal identities proves (27).

## 2. Two Cauchy transforms for the dual polynomial

Put $k=2n-1$. Let $\Pi$ be the monic polynomial of degree $k$ orthogonal, for the positive inner measure $\alpha'$, to
$$
               1,x,\ldots,x^{n-1},\qquad h,xh,\ldots,x^{n-2}h .
$$
This defines a unique polynomial. The coefficient matrix has the odd determinant $Z_*>0$ in absolute value. Expanding a final row of monomials and symmetrizing also gives $\Pi(z)=\mathbb E_*\prod_{i=1}^k(z-x_i)$. Indeed the new Vandermonde includes the extra node $z$, giving those factors. In particular $|\Pi(x)|\le1$ on the inner interval, since every factor between two points of $[0,1]$ has absolute value at most 1.

Consider
$$
 V_1(z)=\int\frac{\Pi(x)}{z-x}\,d\alpha'(x),\qquad
 V_2(z)=\int\frac{\Pi(x)h(x)}{z-x}\,d\alpha'(x).
$$
For each nonreal $z$ the following comparisons hold:
$$
\begin{aligned}
 |Z_* V_1(z)|
 &\le B\ \mathbb E_B
       \left[\frac{\prod_j(|z-t_j|/b(t_j))}{\prod_i|z-x_i|}\right],\\
 |Z_*(V_2(z)-h(z)V_1(z))|
 &\le C\ \mathbb E_C\prod_j\frac{b(t_j)}{|z-t_j|}. \tag{28}
\end{aligned}
$$
To verify the first inequality, append the feature column $1/(z-x)$ to the $k$ features for $\Pi$, testing against $1,x,\ldots,x^k$. Expansion by the appended column gives the determinant $Z_* V_1(z)$ up to sign. Integrating the ordinary and Cauchy features as before, the fixed exterior point $z$ in the Cauchy determinant supplies $\prod_j(z-t_j)/\prod_i(z-x_i)$. Taking the modulus gives the first bound. For the second use the feature
$$
            \frac{h(x)-h(z)}{z-x}
                =\int_E\frac{t}{(x-t)(z-t)}\,d\sigma(t).
$$
The previously existing Cauchy columns have residual numerators $t^{j+1}$ after removing their polynomial parts, and the additional column has $t/(z-t)$. Factoring the common $t$ and symmetrizing yields the alternant of $1,t,\ldots,t^{n-2},1/(z-t)$. Multiplying its rows by $z-t$ shows that it equals $\pm\Delta(t)/\prod_j(z-t_j)$. There are now $2n$ inner and $n$ exterior variables. The second bound follows. All identities can be expanded on compact truncations of the exterior measure. The absolute bounds in (28) are integrable for nonreal $z$.

Apply the continuous-tilt consequence of concentration and (27). The $B_0$ terms cancel, giving
$$
 \begin{aligned}
 \limsup n^{-1}\log |V_1(z)|&\le -E_0+L_2(z)-L_1(z),\\
 \limsup n^{-1}\log |V_2(z)-h(z)V_1(z)|&\le -E_0-L_2(z).
 \end{aligned}
$$
Both $V_1,V_2$ are holomorphic near $-1$. They are bounded uniformly in $n$ on $|z+1|<1/2$ by the integrals of $2$ and $2h$ against $\alpha'$, using $|\Pi|\le1$. Apply the circle submean inequality and the reverse Fatou argument from the [boundary step](insertions.md) to each of $V_1,V_2$. In the second case take the maximum of the two nonreal upper bounds since $h(z)$ is fixed at each such point. Both bounds agree at $-1$ because $L_1(-1)=2L_2(-1)=\gamma$. Thus
$$
           \limsup n^{-1}\log\max(|V_1(-1)|,|V_2(-1)|)
                       \le -E_0-\gamma/2 . \tag{29}
$$

## 3. An identity at the actual evaluation point

Normalize the raw shifted cofactors by their signed next moment. Write $\widehat p,\widehat q$ for the resulting polynomials, so the moment of $x^{2n}(\widehat p+h\widehat q)$ against $\alpha$ is 1 and its preceding moments vanish. The absolute normalizer is $D_n$. Define
$$
 L(z)=\int\frac{\widehat p(x)+h(x)\widehat q(x)}{z-x}\,d\alpha(x),\qquad
 Q(z)=z(z+1)\Pi(z).
$$
Then the following polynomial identity is valid off the inner support:
$$
                Q(z)L(z)-\widehat p(z)V_1(z)-\widehat q(z)V_2(z)=1. \tag{30}
$$
Indeed $Q(x)d\alpha(x)=\Pi(x)d\alpha'(x)$. Combining the three integrals, the respective numerators
$Q(z)\widehat p(x)-\widehat p(z)Q(x)$ and
$Q(z)\widehat q(x)-\widehat q(z)Q(x)$ are divisible by $z-x$, leaving a polynomial in $z$. Its limit at infinity is 1: the first term tends to 1 by the moment normalization and monicity of degree $2n+1$, while the two dual orthogonalities give $V_1(z)=O(z^{-n-1})$ and $V_2(z)=O(z^{-n})$. The degrees of $\widehat p,\widehat q$ are at most $n,n-1$.

At $z=-1$ the first term of (30) vanishes. Equation (29) forces
$$
       \liminf n^{-1}\log\max(|\widehat p(-1)|,|\widehat q(-1)|)
                       \ge E_0+\gamma/2 .
$$
These are two coefficients of the raw specialization divided by $D_n$, up to signs. The upper bound (24) and the formula for its constant coefficient give the same limit for the full raw norm divided by $D_n$. Its evaluation divided by $D_n$ has absolute logarithmic rate $-\gamma$ by (17). Dividing the two proves (25), invariant under the actual primitive normalization.


## 4. A single primitive-height condition implies transcendence

Write $\lambda_*=\liminf_n n^{-1}\log H_n$ for the shifted primitive specializations. Then
\[
 \boxed{\quad \lambda_*<\frac{2\Lambda}{3}
       =2.021066022494\ldots\quad\Longrightarrow\quad
       G\text{ is transcendental over }\mathbb Q.\quad}                 \tag{31}
\]
The inequality itself is open. More generally if the real $G$ has algebraic degree $d\ge1$, its primitive heights must satisfy
\[
                   \lambda_*\ \ge\ \frac{2\Lambda}{\min(d,3)}.           \tag{32}
\]
The case $d=2$ recovers the stronger threshold $\Lambda$ specific to exact quadratic degree.

Indeed $P_n(G)\ne0$ for every $n$, and (25) implies $H_n\to\infty$. Otherwise a bounded subsequence would repeat one of finitely many nonzero integer coefficient vectors, while its normalized value tends to zero. For a real algebraic $\xi$ of degree $d$, Schmidt's theorem gives $w_2(\xi)=\min(2,d-1)$. Thus, for every $\epsilon>0$ and all sufficiently large heights, every integer polynomial $P$ of degree at most two with $P(\xi)\ne0$ has $|P(\xi)|\ge \|P\|_1^{-\min(2,d-1)-\epsilon}$. Schmidt's coefficient maximum and the present coefficient sum differ by at most a factor three; one can also use the maximum-height inequality directly since the sum is at least the maximum. [Bugeaud–Evertse, *Approximation of complex algebraic numbers by algebraic numbers of bounded degree*, (1.1), real algebraic case and definition of $w_n$](https://journals.sns.it/index.php/annaliscienze/article/download/174/167/393) · [W. M. Schmidt, *Simultaneous approximation to algebraic numbers by rationals* (1970)](https://www.mathnet.ru/eng/mat617)

If $\xi=G$, (25) now gives $(1+\min(2,d-1)+\epsilon)n^{-1}\log H_n\ge2\Lambda+o(1)$. Take the lower limit and then $\epsilon\downarrow0$ to get (32). Since the denominator on its right is at most three, (31) follows. The exact rate and Schmidt's theorem are enough for the implication in every degree. An upper bound at the scale $n^2$, or evidence at any finite set of indices, does not verify its hypothesis.
