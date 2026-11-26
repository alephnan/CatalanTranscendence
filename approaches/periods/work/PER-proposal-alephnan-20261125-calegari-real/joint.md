# Optimizing the joint real and dyadic test

Use the growing approximants $x_{n,N}$ and let $N/n\to\alpha>0$. Put $\theta_{n,N}=A/B$ and $x_{n,N}=p/q$, both in lowest terms with positive denominators. The exact rates and height comparisons below concern these primitive representatives. Write $I=I(\alpha)$ as in [equation (18)](growing.md).

## An exact common-factor target

Let $D$ be the odd part of $\operatorname{lcm}(1,\ldots,n+1)^2$. Put
$$
 P=D(Bu_{n+1}+16Au_n),\quad Q=D(Bv_{n+1}+16Av_n),\quad
 g=\gcd(P,Q)>0.
$$
If
$$
 \limsup_{n\to\infty}\frac1n\log\frac{g}{DB}>-\frac{I}{2},
 \tag{23}
$$
then at least one of $G\in\mathbb R$ and $\eta\in\mathbb Q_2$ is transcendental over $\mathbb Q$. The corresponding sufficient condition for $G$ alone replaces the right side by $4\log2-I/2$. The relationship to the primitive denominator is exact on the exponential scale:
$$
              \log q=4n\log2+\log(DB/g)+O(\log n).
 \tag{24}
$$
Indeed $q=|Q|/g$ and the denominator estimate for (20a) gives (24). All odd primes of $g$ divide $D$, since $g$ divides the determinant $|16D^2W|$ from that proof, whose numerator outside $D$ is a power of two. At two, $v_2(Q)=2s_2(n+1)-1$ and $x_{n,N}$ has valuation $-1$ since it approximates $\eta$ to positive precision and $v_2(\eta)=-1$. Thus $v_2(g)=2s_2(n+1)-2$.

For completeness, take real forms $X-GY,Y$ and dyadic forms $X-\eta Y,Y$. Their product at $(p,q)$, in their respective absolute values, is
$$
          q^2 |x_{n,N}-G|\,2^{-v_2(x_{n,N}-\eta)-2v_2(q)} .
$$
Here $v_2(q)=1$. By (18)–(19) the normalized logarithm of the product is $2(\log q)/n-I-8\log2+o(1)$. Under (23) it is bounded above by a negative constant on an unbounded subsequence, by (24). The primitive height is $O(q)\le e^{O(n)}$. If both local targets were algebraic, the two-place subspace theorem would put the primitive vectors in finitely many rational lines. The heights tend to infinity by (21), and the nonzero real errors tend to zero, excluding such a finite set. The real-only assertion follows by (22). This criterion distinguishes a disjunction from a claim about the real target alone. [Evertse, two-place subspace theorem, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

By $g\le n^{O(1)}D^2$, (23) fails whenever $\liminf(\log B)/n\ge2+I/2$. The odd part of $g$ requires studying prime powers dividing $D$ in the two displayed integers. The manuscript and finite calculations establish neither (23) nor its failure in general.

For the canonical lengths $N=\lfloor\alpha n\rfloor$ this restricts the promising indices sharply. For every fixed $0<t<(I+8\log2)/2$, at most $O_{\alpha,t}(\log X)$ integers $n\le X$ have $q\le e^{tn}$. To see distinctness across neighboring totals write $N'=\lfloor\alpha(n+1)\rfloor=N+d_n$, where $d_n$ is bounded and nonnegative. By (18a) the ratio of the real errors at $n+1,n$ is
$$
 (1+o(1))(1+\alpha)^{-1}
              \left(\frac{\alpha}{1+\alpha}\right)^{d_n}.
$$
This follows by taking the two derivatives of $n\log n+N\log N-(n+N)\log(n+N)$ at bounded increments. The expression stays strictly below one for all large $n$, so all subsequent slopes are distinct. If $n<m$ are two eligible indices with $m/n$ bounded, their nonzero integer cross determinant has dyadic order at least $8n-O(\log m)$ by (19). Its real size is at most $\exp(t(n+m)-(I+o(1))n)$. Hence $m/n\ge(I+8\log2-t)/t-o(1)>1$. Indices with unbounded $m/n$ already have the required gap. This proves the logarithmic count on the full sequence of integers.

## A second height bound and its optimum

In addition to (21), the primitive weight satisfies
$$
 \limsup_{n\to\infty}\frac{\log B}{n}\le
 \mathcal B(\alpha)=\min\{2(1+\alpha)+(4\alpha-2)\log2,\
                            I(\alpha)+(1+6\log2)\alpha\}.
 \tag{25}
$$
For the second entry normalize the weights by $B_{n,0}$ from (20). They become
$$
 w_j=f_j\frac{\prod_{i=1}^j(2i+1)}
                   {\prod_{i=1}^j(2n+2i+1)},\qquad
 q_j=\frac{2n}{2n+2j+3},\qquad
 \theta_{n,N}=\frac{\sum_{j<N}q_jw_j}{\sum_{j<N}w_j}.
$$
The sums are bounded independently of $n,N$ for large $n$ because dropping the truncation in the denominator gives $16h_n/(\pi B_{n,0})\to1$ by (7), and $0<q_j<1$. Write $L_N$ for the odd part of $\mathrm{lcm}(1,\ldots,N)$. A common odd denominator for both sums is
$$
             \Omega=
        L_N\,\frac{\prod_{i=1}^N(2n+2i+1)}
                         {\operatorname{oddpart}((N-1)!)} .
$$
This is an integer, since a progression of $s$ consecutive odd values contains at least $\lfloor s/\ell^v\rfloor$ multiples of every odd prime power $\ell^v$. After multiplying $q_jw_j$ by $\Omega$, the surviving odd factors include two progressions of lengths $j$ and $N-1-j$. They supply the odd parts of $j!$ and $(N-1-j)!$, and the missing factor $\binom{N-1}{j}$ has odd part dividing $L_N$. The latter follows, for instance, by the base-$\ell$ carry formula. The same argument for $w_j$ alone uses the extra numerator factor $2n+2j+3$. A dyadic clearing factor $2^{4(N-1)}$ suffices in both sums. Stirling's formula, $v_2((N-1)!)=N+O(\log N)$ and $\log L_N=(1+o(1))N$ give
$$
 \log\Omega\ \le\ (I(\alpha)+(1+2\log2)\alpha+o(1))n.
$$
This proves (25). The first entry is the beta denominator bound in (21).

The resulting upper estimate for $\limsup(\log q)/n$ is $4\log2+2+\mathcal B(\alpha)$ by (20a). Subtracting the joint threshold $4\log2+I(\alpha)/2$, the infimum of the resulting gap over all $\alpha>0$ is **two**. For the first branch of (25), $I(\alpha)\le(1+\alpha)\log2$ gives a strictly positive lower bound for $\mathcal B_1(\alpha)-I(\alpha)/2$. For the second branch the difference is $I(\alpha)/2+(1+6\log2)\alpha>0$, tending to zero with $\alpha$. Thus the best of these two uniform clearing bounds alone misses the joint test by $2n$ in the logarithmic primitive denominator in the limiting optimization. The exact common factor in (23) may improve an individual denominator.

## Can an adjacent rational weight change the local target?

The dyadic value $\eta$ is irrational. Indeed the original quotients have primitive height at most $e^{(4\log2+2+o(1))n}$ by the denominator bound in [the shift proof](shifts.md). If $\eta$ were a fixed rational, their nonzero cross determinants with it would be divisible by $2^{8n-O(\log n)}$ by the exact precision derived there. This contradicts $8\log2>4\log2+2$.

For arbitrary rational $z_n$ with nonzero resulting denominator set
$$
       y_n=\frac{u_{n+1}+16z_n u_n}{v_{n+1}+16z_n v_n},
       \qquad z_n^*=-\frac{v_{n+1}}{16v_n}.
$$
Let $d=s_2(n)$, $r=v_2(n)$ and $s=v_2(n+1)$. If $y_n$ converges in $\mathbb Q_2$ to **any** $\xi\ne\eta$ on an unbounded sequence of indices, then eventually
$$
 v_2(z_n)=-2-2s,\qquad
 v_2(z_n-z_n^*)=8n-5-4d-2r-2s-v_2(\xi-\eta).
 \tag{26}
$$
In particular the weights from (17), which have $v_2(\theta_{n,N})=1+r$ at every $N$, cannot give a different fixed local target by changing the truncation length. A fixed invertible fractional linear transformation over $\mathbb Q$ preserves algebraicity in each local field. Such a transformation cannot turn the unknown algebraicity of $\eta$ into a known algebraic target.

To prove (26), $v_2(v_n)=2d-1$ and $v_2(v_{n+1})=2d+1-2s$. Unless $v_2(z_n)=v_2(z_n^*)=-2-2s$, one summand in $v_{n+1}+16z_nv_n$ strictly dominates at two. Each corresponding numerator summand in $\delta_{n+1}+16z_n\delta_n$ gains at least $8n-O(\log n)$ bits over its denominator summand by the original recurrence precision. Thus $v_2(y_n-\eta)\ge8n-O(\log n)$, also covering $z_n=0$. At $v_2(z_n)=-2-2s$, the two numerator valuations are $8n+2-2d$ and $8n-2-2d-2r-2s$. The denominator is $16v_n(z_n-z_n^*)$. Since $v_2(y_n-\eta)=v_2(\xi-\eta)$ eventually when $\xi\ne\eta$, (26) follows. The distinct rational weights $z_n,z_n^*$ in (26) have a nonzero cross determinant divisible by $2^{8n-O(\log n)}$. As $H(z_n^*)\le e^{(4\log2+o(1))n}$ by (7), this forces $H(z_n)\ge e^{(4\log2-o(1))n}$ in the usual primitive projective height.

Thus no alternative algebraic local value is supplied by the positive beta truncations or by a fixed invertible rational change of target. Reaching a prescribed different algebraic value with adjacent interpolation would require weights satisfying the exponentially precise matching in (26) together with sufficient real accuracy and control of the reduced output height.

There is an elementary moving interpolation realizing the known local target zero. It also shows the height cost concretely. Choose integers $s=s_n\to\infty$ and put
$$
             y_n=\frac{2^s}{2^s+1}\,x_{n,N}.
$$
Then $y_n\to G$ in the reals, $v_2(y_n)=s-1$, and the rational adjacent weight producing this same $y_n$ is
$$
 z_n=\frac{u_{n+1}-y_nv_{n+1}}{16(y_nv_n-u_n)}.
$$
For fixed $N/n\to\alpha>0$ and $s/n$ bounded away from zero, this expression is defined eventually, since $y_n$ tends exponentially to $G$ whereas $u_n/v_n$ has reciprocal logarithmic error. The resulting weights meet (26).

For $N=\lfloor\alpha n\rfloor$ and $s=\sigma n/\log2+O(1)$ with fixed $\sigma>0$, this interpolation cannot satisfy the strict two-place test for $G,0$. In fact
$$
             y_n-G=\frac{2^s(x_{n,N}-G)-G}{2^s+1}.                  \tag{27}
$$
The positive term $2^s(x_{n,N}-G)$ tends to zero for $\sigma<I$, and to infinity for $\sigma\ge I$, with the factor $n$ in (18a) deciding the equality case. Thus $|y_n-G|\gg2^{-s}$. The primitive numerator has valuation $s-1$ and the primitive denominator is odd. As $y_n\to G>0$, the denominator $q'_n$ is $\gg2^s$. The product for the real forms $X-GY,Y$ and dyadic forms $X,Y$ is therefore bounded below by a positive constant.

At $N=n=2^a$ this obstruction holds for **every** sequence $s_n\to\infty$. Indeed $x_{n,n}-G\sim Cn4^{-n}$ with $C=\pi^2\sqrt2/8$. The powers $2^t C$, $t\in\mathbb Z$, stay a positive distance from $G$ since $C/2<G<C$ (already $0.9<G<1$ and $1.7<C<1.8$ suffice). Formula (27) then gives $|y_n-G|\gg2^{-s}$ uniformly, whether $s-2n+a$ remains bounded or diverges in either direction. This proves a failure of the specific rational-target interpolation even with a freely chosen dyadic scaling at the balanced truncation. A different arithmetic interpolation would need a separate reduced-height argument.

The same balanced argument applies to a fixed rational $c$ using $y_n=(2^s x_{n,n}+c)/(2^s+1)$. Unless $G-c=2^t C$ for some integer $t$, the real error is again $\gg2^{-s}$. In the exceptional identity $G$ would already be transcendental, since $C$ is a nonzero algebraic multiple of $\pi^2$. At two one has $v_2(y_n-c)=s+v_2(\eta-c)$ eventually. The primitive denominator of $y_n$ is $\gg_c2^s$ by taking its nonzero integer cross determinant with $c$, using $G\ne c$ and ordinary boundedness. Its dyadic valuation is bounded since $y_n\to c$ there (it is zero for integral $c$). Therefore, under algebraicity of $G$, every fixed rational target of this form has a two-place product bounded below on balanced truncations for every $s\to\infty$.
