# Algebraic coordinates in the adelic Catalan rank test

## Rate check and theorem

Can one contradict algebraicity of the **real** Catalan constant $G=L(2,\chi_{-4})$ by changing the Legendre coordinate in the basic adelic holonomy test? The [last question of #105](../PER-proposal-alephnan-20261128-adelic-descent/README.md) asks specifically about $x=4y/(1+4y)$, where the pole formerly at $y=-1/4$ moves to infinity. This removes a holomorphic-plane restriction on the template. A second possibility is to descend all the way to $t/16$, retaining a twisted solution analytic far into a possible matched dyadic disk. We allow both and all algebraic Puiseux substitutions. The decisive comparison is $m(L-\tau_m)>I$.

Suppose $g=G/2$ has degree $d\ge2$ over $\mathbb Q$. Set $K=\mathbb Q(g)$ with the given distinguished real embedding. Use
$$
 \begin{gathered}
 z=t/16,\qquad v=\sqrt{1-t},\quad v(0)=1,\qquad E=F(t)={}_2F_1(1/2,1/2;1;t),\\
 \mathcal L=\frac d{dt}t(1-t)\frac d{dt}-\tfrac14,\qquad
 \mathcal L V=-1/(16v),\quad V(0)=0,\quad V\text{ analytic at zero},\\
               A(z)=vE,\qquad Y_0(z)=v(gE+V).
 \end{gathered}
$$
Let $\theta(x)$ be any nonconstant algebraic Puiseux germ over $\mathbb C(x)$ of positive order $r$ and set $Y=Y_0(\theta)$. The field condition below includes the untwisted column $Y/v$ and its derivative since $v$ is algebraic. In #105's proposed Möbius variable, $v=1-2x$ and $\theta=x(1-x)/4$.

For each place $\lambda$ of $K$ over $p\le\infty$ put $w_\lambda=[K_\lambda:\mathbb Q_p]/d$, using $\mathbb Q_\infty=\mathbb R$. Write $|\cdot|$ locally for the usual absolute value, with $|p|=p^{-1}$ at finite places. Use analytic templates $\phi_\lambda$ over the completed algebraic closures on neighborhoods of the closed unit disks, fixing zero with nonzero derivative and equal to the identity at almost all places. With probability Haar measure on $\mathbb T$ set
$$
 \begin{aligned}
 L&=\sum_\lambda w_\lambda\log|\phi_\lambda'(0)|,\\
 I&=\sum_{\lambda\mid\infty} w_\lambda
       \iint_{\mathbb T^2}\log|\phi_\lambda(u)-\phi_\lambda(v)|\,d\mu(u)d\mu(v)
     +\sum_{\lambda\nmid\infty} w_\lambda\log\|\phi_\lambda\|_1 .
 \end{aligned}
$$
The last norm is the Gauss norm.

**Theorem (obstructed, conditional setup).** Take $m$ Taylor germs $T_i\in K[[x]]$ linearly independent over $K(x)$ and algebraic over $\mathbb C(x,Y,Y')$, with prime denoting $d/dx$. Assume they are meromorphic after the indicated substitution at every place. For each row let finitely many nonnegative widths $b_{ij}$ suffice to clear coefficient $n$ by
$$
             \prod_j \operatorname{lcm}(1,\ldots,\lfloor b_{ij}n\rfloor)
$$
outside a fixed finite set of primes. Empty products and lcms are one. Order by nondecreasing $\sigma_i=\sum_j b_{ij}$ and set $\tau_m=m^{-2}\sum_i(2i-1)\sigma_i$. Then
$$
                              I\ \ge\ m(L-\tau_m).                     \tag{1}
$$
This includes nested denominator arrays, even without imposing holonomicity. The expression is the basic rank test patterned on [Calegari, Dimitrov and Tang (CDT), Theorem 2.1](https://arxiv.org/html/2510.04156v1#S2.SS1) with the adelic normalization of [Sections 1.1 and 2.2](https://arxiv.org/html/2510.04156v1#S2.SS2). Their Theorem 2.1 is rational and archimedean. We prove (1) directly for the specified family. We do not assume a general number-field theorem with individually varying denominator types.

### Changed rates

When there is a transcendental row, $r$ is a positive integer. Every such row costs at least $2/r$. A row outside the affine span of $1,Y,Y'$ over algebraic functions costs at least $3/r$, and one outside their polynomials of total degree at most two costs at least $11/(3r)$. These floors come from [poles of the reduced rows](arithmetic.md) at three different scales.

Put $P=rL$ and $\rho_*=-\tfrac14\sum_{j\ge0}(4^j/((2j+1)\binom{2j}j))^2\in\mathbb Q_2$. A **match** means a dyadic embedding sends $g$ to this exact local value. Its existence is undecided. The [local bounds](local.md) give
$$
             P<(\log(119/20)+\log Q)/d ,                              \tag{2}
$$
where $Q=1$ without a match, $Q=256$ with one, and $Q=32$ suffices if $v$ is meromorphic on the matched disk. Indeed [differential recovery](parameter.md#differential-fields) gives $\theta=c x^r+\cdots\in xK[[x]]$. Sum the bounds for $|c\phi_\lambda'(0)^r|$ with the indicated weights, using the product formula for $c$. Both distinguished and matched places have weight $1/d$.

| $r$ | unmatched, $d\ge2$ | matched, $d\ge3$ | matched, $d=2$, Möbius | matched, $d=2$, general | minimum gap to $11/(3r)$ |
|---:|---:|---:|---:|---:|---:|
|1|0.891696|2.442857|2.624564|3.664285|0.002382|
|2|0.445848|1.221429|1.312282|1.832143|0.001191|
|4|0.222924|0.610715|0.656141|0.916072|0.000595|

Entries are upper bounds on $L$ except for the final lower bound. For a finite normalization check take $\theta=x^r$ and treat $g$ as a formal coefficient. In $Y_0$ the rational part $vV$ has reduced odd prefix log denominator divided by $N$ equal to $1.821118\ldots/r$, $1.818073\ldots/r$, $1.907490\ldots/r$ at $N=32r,64r,128r$. The $g$ coefficient is integral. These checks assign no polynomial to $g$. [Exact replay](replay.py) and [output](output.txt)

**Decision.** The bound on $L$ alone fails to settle the hardest cases. A [determinant for an algebraic tower](determinant.md) forces the boundary cost $I$ to rise sufficiently with $L$. Consequently algebraic changes of parameter alone cannot produce the desired strict inequality for this field. This is an obstruction concerning M3 and higher. No degree is excluded.

## Closing the rank inequality

Write $J=rI$ when a transcendental row is present. We may suppose $L>0$ since $I\ge L$ by (D) for $F_0=K(x)$ and $k=1$. If all rows are algebraic over $K(x)$ their composite field is meromorphic under the templates and has degree at least $m$. Equation (D) already gives (1).

First delete rows outside total degree two in $Y,Y'$ over algebraic functions. Each costs at least $11/(3r)>L$ by (2). To see deletion is justified let $h$ rows remain out of $m$ and put $s=m-h>0$. For $h>0$ write $A,R$ for the counts of retained and removed rows of costs below a variable level $u>0$. Then $m\tau_m-h\tau_h$ is the integral over $u$ of
$$
    s+A^2/h-(A+R)^2/m\ \ge\ s-R^2/s\ \ge\ s-R
$$
by summing the weights and using Cauchy–Schwarz. The integral of $s-R$ is the sum of the deleted costs. If $h=0$ the same comparison follows from $\tau_m\ge\min_i\sigma_i>L$. Hence (1) for the remaining tuple suffices.

Rename the remaining size $m$. Let $F_0$ be generated over $K(x)$ by $\theta$ and the algebraic coefficients of all the remaining polynomials in $Y,Y'$. By [implicit differentiation](arithmetic.md#the-row-cost-and-the-remaining-coefficient-field) and (P3) this is a field in $K((x))$ meromorphic under all templates. Write $D=[F_0:K(x)]$. There are at most $D$ algebraic rows, at most $3D$ through degree one, and $m\le6D$. This follows by counting monomials. For $u=m/D$ the three cost floors give
$$
        \frac{rm}{D}(L-\tau_m)
          \ \le\ uP-\frac{2(u^2-1)_++(u^2-9)_+}{u}.                  \tag{3}
$$
For $0<u\le1$ use $J/D\ge P$ by (D). The right side of (3) is convex on each of $[1,3]$ and $[3,6]$. Its endpoint values are
$$
                          P,\qquad 3P-16/3,\qquad 6P-97/6 .
$$
For $P\le8/3$ all are at most $P$. This covers all unmatched embeddings, all degrees $d\ge3$, and the proposed Möbius coordinate.

In the remaining case $d=2$ and $P>8/3$. The matched leading norm must exceed 32 by (L2) and the product formula. Thus [both quadratic extensions](local.md#the-two-algebraic-roots) by $v$ and $a=\sqrt{(1+v)/2}$ have full degree over $F_0$ successively. Use (D) on bases $(1,v)$ and $(1,v,a,va)$. Only the matched place has nonzero radius losses, namely $\log64/r$ for $v$ and $\log256/r$ for $a,va$, with weight $1/2$. This gives
$$
       J/D\ \ge\ \max\{2P-3\log2,\ 4P-(23/2)\log2\}.                 \tag{4}
$$
The average of these two bounds is $3P-(29/4)\log2>3P-16/3$. The second exceeds $6P-97/6$ because $P<11/3$ and $\log2<0.694$. This completes (1).

## Checks and boundaries

The [finite replay](replay.py) uses rational Machin and logarithm bounds for (L2), both transports of the negative signed cusp modulo four, and an independent twisted-equation check. It computes the residues for three derivative orders on powers and on the singular implicit branch $T^2=-zY_0$ with the input constant specialized to zero. The first derivative block is also tested after $z=\sqrt2\,x^r$ at primes starting with 5. The smaller prime 3 cannot be used at offset 3 since that offset already reaches the next block. This boundary is why (A3) and (A4) fix the offset **before** taking large primes. At 2 the test compares the first 17 coefficients of the matched identity modulo $2^{160}$. The omitted summands from $j=48$ on have valuations at least $4j-2s_2(j)-2>160$.

For the determinant at the matched place use $\theta=x$, $\phi(\xi)=\xi/256$ and coefficient basis $1$ or $1,\sqrt{1-1024x}$. The additional factor is analytic with norm at most one on the open matched disk. Its branch point is distinct from those of $v,a$. The script computes the actual determinants by pivoting on the first independent Taylor rows through $kDN=64$ columns. It applies the sorted assignment in (D1) at the finite sizes with the exact selected orders. For $D=2,k=4,N=2,4,8$ the valuation lower bounds $160,640,2560$ compare to $216,816,3168$. These are author checks of the formulas. The continuous complex-disk estimate and the quantifiers at all orders rest on the proofs.

## Scope and provenance

The statement treats one substituted particular solution and its derivative, algebraic extensions, arbitrary finite tuples from that field and all degrees $d\ge2$. It leaves open other differential systems, jointly inequivalent pullbacks, smaller effective costs in stronger criteria and simultaneous approximation to distinct local targets. It gives no information on whether the match occurs.

Rafael Guevara directed the research. The provisional scope is this periods directory at base `fe3b5abcf1024f6a8de7fff023a392ad07505226`. The question is the Möbius change left open in [#105](../PER-proposal-alephnan-20261128-adelic-descent/README.md) and its extension to all algebraic parameters. The first-round budget was 45 minutes plus 15 for verification. The stopping condition was a positive margin or an obstruction including the matched cases. The [#123 receipt](../PER-proposal-alephnan-20261211-independent-review/README.md) awaits the maintainer's decision and no reviewed input there is used.

The same base pins [#41, Section 2](../PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md), [#81, (3)–(4)](../PER-proposal-alephnan-20261125-calegari-real/real.md), [#99's reflected equations](../PER-proposal-alephnan-20261128-reflected-legendre/construction.md) and [#105's recovery](../PER-proposal-alephnan-20261128-adelic-descent/recovery.md), [places](../PER-proposal-alephnan-20261128-adelic-descent/places.md), [first block](../PER-proposal-alephnan-20261128-adelic-descent/arithmetic.md) and [winding calculation](../PER-proposal-alephnan-20261128-adelic-descent/quotient.md). They are predecessors, unreviewed for this use apart from advisory readings. The same campaign's reflected-coordinate work at `8e52cce0e63fcbc5a693cdb2191dba0e950ad443` uses the marked cusp comparison for two signed forcings in a rational M2 problem. Here the single signed forcing has a unique marked cusp. All needed project arguments are derived in this directory. The linked external result statements were checked at their cited sources. The rank comparison uses no assumed number-field extension of CDT.
