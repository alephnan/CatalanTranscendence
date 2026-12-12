# Joint denominators in the Legendre rank determinant

## Rate check and theorem

The question left by [#105](../PER-proposal-alephnan-20261128-adelic-descent/README.md) and [#131](https://github.com/alephnan/CatalanTranscendence/pull/131) is whether one can lower the arithmetic cost of the Catalan rank determinant itself. Individual reduced coefficients of the particular solution and its derivative can both have prime-square denominators. Their leading polar parts modulo $p$ come from the **same** homogeneous solution. The resulting cancellation survives polynomial shifts of length comparable to $p$.

Use $z=t/16$, $\Theta=z\,d/dz$, $v=(1-16z)^{1/2}$ with $v(0)=1$. Define $Y=Y_X(z)\in\mathbb Q[X][[z]]$ by
$$
  Y(0)=X,\qquad (1-16z)^2\Theta^2Y+4zY=-z(1-16z).                  \tag{1}
$$
This is the twisted equation of #131. Its real distinguished solution has $X=g=G/2$ for Catalan's constant $G=L(2,\chi_{-4})$. We use an indeterminate $X$ throughout the arithmetic argument. Primes on functions denote ordinary $z$ derivatives.

Fix $k\ge1$, $m=(k+1)(k+2)/2$, $M=mN$. Form the $M$ columns
$$
             z^j Y^{r-b}(Y')^b,\qquad 0\le r\le k,\quad
           0\le b\le r,\quad 0\le j<N                                      \tag{2}
$$
in this order. For $0\le n_0<\cdots<n_{M-1}$ write $\Delta(X)$ for the determinant of their Taylor coefficients at those indices. Put $q=\min\{d\ge1:d\Delta\in\mathbb Z[X]\}$, taking $q=1$ for a zero determinant. Thus factors common to all coefficients have already been accounted for in this denominator.

Write $H_r=\sum_{a=1}^r1/a$, $H_0=0$. Give the $r+1$ monomials of degree $r$ the consecutive row costs $\sigma_i=2H_r$, starting with $i=1$ at degree zero. Set
$$
 B_k=\tfrac12\sum_{i=1}^m(2i-1)\sigma_i,\qquad
 S_k=\sum_{\ell=1}^k\ell H_{k-\ell+1}-\tfrac16-
                             \tfrac1{12}\mathbf1_{k\ge2},\qquad
 T_k=\begin{cases}107/100& k=1,\\10/3&k=2,\\ S_k&k\ge3.\end{cases}
$$

**Theorem 1 (proved here).** For every fixed $k$ and fixed nonnegative integer $C$, uniformly over the row choices with $n_{M-1}<M+C$,
$$
                   \log q\ \le\ (B_k-T_k+o(1))N^2 .                    \tag{3}
$$
For **every** complex value $X_0$, selecting successive coefficient rows when they increase rank on (2) at $X_0$ gives a nonzero determinant at $X_0$ and satisfies this delay condition with $C$ independent of $N$. This last assertion follows from [the order bound](rank.md#order-of-contact).

**Criterion.** In a number field with $X=X_0$, let $L$ be the weighted log derivative of local analytic templates at zero and $I$ their boundary term, defined in [the rank proof](rank.md#the-analytic-comparison). The determinant test needs $mL-I$ strictly **above** the arithmetic cost $2\log q/(mN^2)$ in the limit. Separate row clearing gives $2B_k/m$. Theorem 1 permits $2(B_k-T_k)/m$. Fixed denominators of $X_0$ cost only $O(N)$ in the log since $\deg_X\Delta=O_k(N)$.

| $k$ | $m$ | $B_k$ | $T_k$ | old cost | new cost |
|---:|---:|---:|---:|---:|---:|
|1|3|8|$107/100$|$16/3$|$231/50$|
|2|6|$97/2$|$10/3$|$97/6$|$271/18$|
|3|10|$995/6$|$91/12$|$199/6$|$633/20$|

**Three sizes.** These are the first $M$ rows. The last two columns use natural logs divided by $N^2$. The height diagnostic uses the $\ell^1$ norm of the primitive positive-leading polynomial obtained from $\Delta(X)$ at $X=T/2$ as a polynomial in $T$. The rate in (3) uses $q$ before this variable substitution.

| $k$ | $N$ | $\deg\Delta$ | $\log q/N^2$ | $\log\lVert P\rVert_1/N^2$ |
|---:|---:|---:|---:|---:|
|1|6|12|5.146817|8.576937|
|1|9|18|5.679792|9.008871|
|1|12|24|5.924264|9.242055|
|2|3|24|30.065003|45.389537|
|2|4|32|33.088411|47.012954|
|2|5|40|34.890646|47.883174|

[Exact witnesses](witnesses.json) give ascending coefficients, heights, norms, raw factors and rational intervals for $P(G)$. The finite checks do not predict the asymptotic savings.

**Decision.** This improves the arithmetic bound for all fixed cutoffs. It leaves a gap. For example at a hypothetical quadratic $g$ even the favorable dyadic match in #131 admits the [stronger local comparison](boundary.md)
$$
     3L-I\le6\log2,\qquad 6L-I\le22\log2-6\log(4/3).
$$
The new costs exceed these upper bounds by $0.46111\ldots$ and $1.53241\ldots$, respectively. An exact denominator or a more effective determinant may still do better. We make no claim of optimality or degree exclusion.

## The ordinary cost

The homogeneous solution with constant term one is $A=vE$, with $E=\sum_{j\ge0}\binom{2j}{j}^2 z^j$. This follows by substitution in (1). Both $A$ and $1/A$ are integral by the binomial series and the unit constant term. The Wronskian equation is
$$
   \Theta\{A^2\Theta(Y/A)\}=-zE/v.                                  \tag{4}
$$
Integration twice in $\Theta$, using $Y/A=X+O(z)$, shows that $\operatorname{lcm}(1,\ldots,n)^2$ clears the coefficient of $z^n$ in $Y$. Here $E/v$ is integral and an empty lcm is one.

For each prime $p$ and coefficient index $n$, a monomial of degree $r$ in (2) has denominator exponent at most
$$
          2\sum_{a\ge1}\min\{r,\lfloor(n+k)/p^a\rfloor\}.
$$
Indeed the sum of the $r$ original indices is at most $n+k$ even after differentiation, and each factor paying at level $a$ requires index at least $p^a$. For a fixed threshold $\ell$ put
$$
 A_\ell=N\sum_{r=\ell}^k(r+1),\qquad
 U_{\ell,a}=\#\{i:n_i+k\ge \ell p^a\}.
$$
A determinant term can pay at threshold $(\ell,a)$ at most $2\min(A_\ell,U_{\ell,a})$ powers of $p$. Simultaneously sorting the columns by degree and the rows by index attains each of these assignment bounds. On summing the bounds over primes with weight $\log p$, the sorted row of type $r$ at index $n$ costs
$$
            2\sum_{\ell=1}^r\psi((n+k)/\ell)=2 H_r n+o(N)
$$
uniformly through $M+C$, by the [prime number theorem](https://dlmf.nist.gov/25.16.E3). As $i\le n_i\le i+C$, summation gives $(B_k+o(1))N^2$. This argument bounds a common denominator for all coefficients of $\Delta(X)$.

## A linear relation modulo each large prime

Fix an odd prime with $p^2>M+C+k$. Reduce through degree $M+C+k-1$ in what follows, using one fewer degree for derivatives. Write
$$
 h=(p-1)/2,\quad d=h+1,\quad P=\sum_{j=0}^h\binom{2j}{j}^2 z^j,\qquad
 D=(1-16z)P,\quad B=(1-16z)P'-8P .
$$
The series $A_*=vP$ solves the homogeneous equation modulo $p^2$. Indeed $E$ satisfies $\Theta^2 E=4z(2\Theta+1)^2 E$. Truncating at $h$ leaves just the term with factor $(2h+1)^2=p^2$. The substitution from $E$ to $vE$ uses only $p$-integral unit denominators.

Consequently, for some $F\in\mathbb F_p[[s]]$ with $F(0)=0$,
$$
                 p^2Y\equiv vP\,F(z^p)\pmod p.                        \tag{5}
$$
The left side is integral through the truncation by (4), its $X$ term vanishes on reduction, and it solves the homogeneous equation modulo $p$. Any such solution is a multiple of $A_*$ by a series in $z^p$ to that precision. Subtract matching constants times $z^{jp}A_*$ successively. A first unmatched exponent $n$ not divisible by $p$ is impossible because the coefficient of the new unknown in (1) is $n^2$.

Differentiating (5) shows that
$$
           R=D Y'-B Y\qquad\text{satisfies}\qquad pR\text{ integral} .\tag{6}
$$
The degree of $D$ modulo $p$ is exactly $d$ and $\deg B\le d$. This gives a linear form in the two functions costing one power of $p$ in place of two.

## All homogeneous degrees

At degree $r$, use formal variables $U,V$ for $Y,Y'$. Over $\mathbb F_p$ filter the space of degree-$r$ homogeneous forms with coefficients of $z$-degree below $N$ by divisibility by $(DV-BU)^e$. The dimension at depth at least $e$ is
$$
             c_{r,e}=(r-e+1)(N-ed)_+\qquad(0\le e\le r),             \tag{7}
$$
where $x_+=\max(x,0)$. Indeed degrees in $z$ add in the polynomial ring over $\mathbb F_p[U,V]$. Set $c_{r,r+1}=0$. Choose bases for successive complements and lift each basis entry at depth $e$ as $R^e$ times a form of degree $r-e$ and $z$-degree below $N-ed$. These are $p$-integral column operations with unit determinant at $p$ because their reductions form a basis.

For a column of exact depth $e$, at coefficient index $n$ put $u=\lfloor(n+k)/p\rfloor$. Its exponent is at most
$$
                 \min(r,u)+\min(r-e,u).
$$
At most $u$ factors can have poles. Each of the $e$ factors $R$ costs at most one by (6), and the remaining factors at most two. For threshold $\ell$ the second summand can use only
$$
       A_\ell-D_\ell,\qquad
       D_\ell=\sum_{r=\ell}^k c_{r,r-\ell+1}
              =\ell\sum_{s=1}^{k-\ell+1}(N-sd)_+
$$
columns. The reduction from the ordinary bound is at least
$$
 \min(A_\ell,U_{\ell,1})-\min(A_\ell-D_\ell,U_{\ell,1}).
$$
Changing $p$ to the scaled variable $x=p/N$, this is $N\delta_\ell(x)+O_k(1+C)$ with
$$
 \delta_\ell(x)=\ell\left[
   \sum_{s=1}^{k-\ell+1}(1-sx/2)_+-
                  \left(x-\frac{\ell+1}{2}\right)_+
                       \right]_+.                                    \tag{8}
$$
Here $m-A_\ell/N=\ell(\ell+1)/2$. The expression vanishes for $x\ge2$.

The integral over $x\ge0$ of the first sum times $\ell$ is $\ell H_{k-\ell+1}$. The second term affects only $\ell=1,2$, in an interval where just $s=1$ remains. At $\ell=1$ the corrected triangle stops at $4/3$, losing area $1/6$. At $\ell=2$ it stops at $5/3$, losing $1/12$ including the factor two. Thus the total integral is $S_k$. The prime number theorem gives
$$
  N\sum_{p\le 2N}\delta_\ell(p/N)\log p
          =N^2\left(\int_0^2\delta_\ell(x)\,dx+o(1)\right).
$$
This follows first for step functions, then by uniform approximation. The omitted primes up to $\sqrt{M+C+k}$ contribute $o(N^2)$ to this saving. The bounded errors per prime cost $O_k((1+C)N)$. This proves (3) with $S_k$ at every cutoff. [Lifting and residue classes](residue.md) prove the two improvements in $T_k$.
