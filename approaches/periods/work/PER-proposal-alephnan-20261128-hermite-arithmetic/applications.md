# Primitive height and the real remainder

## 1. All original cofactors have an upper bound at the equilibrium rate

For the rectangular matrix $\mathcal M_n$ of [equation (1)](ensemble.md), take its alternating vector of maximal minors in the displayed column order. Regard the first and second blocks of that vector as the ascending coefficients of $p(y)$ and $q(y)$. Its overall sign can be chosen arbitrarily. The coefficient of $y^n$ in $q$ has absolute value $D_n$. We prove
$$
 \lim_{n\to\infty}\frac1{n^2}\log
  \max_{0\le j\le n}\big\{|[y^j]p|,|[y^j]q|\big\}
                  =-\frac92\log3. \tag{12}
$$
The lower bound follows from (1), (4) and (10) since the determinant $D_n$ is positive. For an upper bound on $[y^j]q$, omit column $j$ in the second block. The remaining $n$ Cauchy columns have powers indexed by $\{0,\ldots,n\}\setminus\{j\}$. The monomial part of $x^{k+1}/(x-t)$ has degree $k\le n$ and is absorbed by the full first block. In the resulting symmetrization one of the two exterior Vandermondes becomes the alternant with these missing powers. Its quotient by $\Delta(t)$ is $e_{n-j}(t)$, the elementary symmetric polynomial. Indeed expansion of the Vandermonde at the extra node $y$ gives the coefficients of $\prod_{l=1}^n(y-t_l)$. Thus each cofactor in $q$ is bounded by the absolute integral (1) with the weight multiplier $\prod_l(1+|t_l|)$.

After compactification the new exterior density is $(1+|t|)|t|\,d\sigma(t)/b(t)^3$. It is finite since its ordinary tail is $O(|t|^{-3/2}(1+\log |t|))$. The upper bound (4) therefore still gives $-\tfrac92\log3$ on the $n^2$ scale, uniformly in $j$. These determinant expansions can be made first with $\sigma$ truncated to compact subsets of $E$. The original moments converge there to their stated values since each original Cauchy integral converges absolutely. The absolute majorants are integrable by (3), so taking the limit is legitimate.

For the first block put $g(y)=p(y)+h(y)q(y)$. Up to sign this is the determinant obtained by appending the feature row
$$
                 (1,y,\ldots,y^n,h(y),yh(y),\ldots,y^nh(y)).
$$
Fix $1/4\le y\le3/4$. Expand the other $N$ moment rows and symmetrize over their nodes $x_i$. Their test-function determinant gives $\Delta(x)$. The complete feature alternant at $x_1,\ldots,x_N,y$ has $n+1$ ordinary and $n+1$ Cauchy columns. After absorbing their polynomial parts, the Cauchy–Vandermonde formula gives the following absolute bound:
$$
 |g(y)|\le\frac{1}{N!(n+1)!}
 \int
 \frac{\Delta(x)^2\Delta(t)^2}{\prod_{i,j}|x_i-t_j|}
 \prod_i |y-x_i|\,d\alpha(x_i)
 \prod_{j=1}^{n+1}\frac{|t_j|}{|y-t_j|}\,d\sigma(t_j). \tag{13}
$$
Indeed the extra node in the feature Vandermonde supplies $\prod(y-x_i)$, and the exterior Cauchy denominators acquire $\prod(y-t_j)$. The formula holds by compact truncation as above. Uniformly on this $y$ interval we have $|y-x_i|\le1$ and $|y-t|\ge c b(t)$ on $E$ for a fixed $c>0$. The compactification exponents from the remaining pair products are now $3n-1$ on the inner arc and $-1$ on the exterior arc. Include $b(t)^{-1}$ from the fixed-node bound. The outer base $|t|d\sigma(t)/b(t)^2$ is finite, with tail $O(|t|^{-3/2}(1+\log|t|))$. The factor $c^{-(n+1)}$ has logarithm $O(n)$. Inequality (4) proves the same uniform bound for $g(y)$.

The boundedness of $h(y)$ there and the estimates on the coefficients of $q$ give the same bound for $\sup_{1/4\le y\le3/4}|p(y)|$. Lagrange interpolation on $n+1$ equispaced nodes in this interval bounds each coefficient of $p$ by $(n+1)(4n)^n$ times its supremum. Indeed each denominator in the interpolation basis is at least $(2n)^{-n}$ in absolute value and the numerator polynomial has coefficient norm at most $2^n$. Its contribution to the normalized logarithm tends to zero. This proves (12).

## 2. Simultaneous integer normalization of the original diagonal

For $n\ge1$ the original type-I problem takes polynomials $A,B,C\in\mathbb Q[z]$ of degree at most $n$ with
$$
                         A+BF+CF^2=O(z^{3n+2}).
$$
Reversal gives $p(y)=y^n B(-1/y)$ and $q(y)=y^n C(-1/y)$. Indeed the coefficient equations in orders $r=n+1+k$, $k=0,\ldots,2n$, give the moments of $p+qh$ against $x^k\,d\alpha$, up to the common sign $(-1)^r$. The lower equations set $A$ equal to the negative truncation of $BF+CF^2$ through degree $n$. Since $D_n\ne0$, the displayed cofactor choice gives a generator.

Let $d_s$ be the least common multiple of the positive odd integers at most $s$. One **common** odd multiplier for all entries of the cofactor vector is
$$
 W_n=\prod_{r=n+1}^{3n+1} d_{2r+1}^{\,2}
                       \prod_{j=0}^{n} d_{3n+2-j}^{\,2}. \tag{14}
$$
Return to ordinary, unreversed column $j$ of the Taylor equations. Each entry of $F$ there has odd denominator at most $(2r+1)^2$ in the sense that its denominator divides $d_{2r+1}^2$. Each summand of $[z^{r-j}]F^2$ has denominator $(ab)^2$ with positive odd $a+b=2(r-j)+2$. The larger is at most $2r+1$ and the smaller is at most $r-j+1\le3n+2-j$. The first product in (14) clears the rows and the second product clears all second-block columns. If a column has been omitted one can still use the full multiplier (14). Multiplying subsequently by $d_{2n+1}^4$ also clears all coefficients of $A$. In particular no denominator outside these common scalars has been discarded.

The rational cofactors simultaneously have a dyadic divisor of exponent $6n^2-O(n\log(n+1))$. Here is an explicit bound. Write $\lambda=\lceil\log_2(3n+1)\rceil$, $S=3n^2+n$, and
$$
                         E_n=\max(0,\ 2S-(2n+1)(2\lambda+2)).
$$
Make forward differences separately in the row index and in each whole column block of $\mathcal M_n$. These unit triangular integral operations preserve the ideal generated by all maximal minors over the local integers at 2, since each minor is an integral combination of the old minors and conversely. In entry $(k,j)$ the order of difference is $l=k+j\le3n$. PR #29, equations (7)–(8) of its [dyadic calculation](../PER-proposal-alephnan-20261124-pade-large-prime-content/border-bound.md), gives at any nonnegative shift
$$
 v_2(\Delta^l u)\ge l+v_2(l!),\qquad
 v_2(\Delta^l v)\ge
 \min_{i+j=l-1}\big(i+v_2(i!)+j+v_2(j!)\big)\quad(l\ge1).
$$
For the second bound, in the Newton expansion of the convolution every surviving term has $i+j\ge l-1$ and the minimum is increasing in that sum. Thus each block entry has valuation at least $2l-2\lambda-2$, using $v_2(i!)=i-s_2(i)$ and integrality when $l=0$. Every determinant term uses all row indices and all but one column. Its sum of $k+j$ values is at least $S$ since the omitted index is at most $n$. Both old blocks consequently have every cofactor divisible by $2^{E_n}$ in the local integers. Reconstructing $A$ uses only dyadically integral coefficients.

We now have the same integer lift at every coordinate,
$$
  \frac{W_n d_{2n+1}^4}{2^{E_n}}\,(A,B,C)\ \in\ \mathbb Z[z]^3 . \tag{15}
$$
This formula concerns the unscaled rational cofactors used in (12). The extra denominator-clearing factor for $A$ has logarithm $O(n)$. The ordinary prime number theorem in Chebyshev's form gives $\log d_s=s+o(s)$, hence $\log W_n=(21+o(1))n^2$ by summing (14). The row factors contribute 16 and the column factors contribute 5 to the coefficient 21. PR #29 used the same estimate for a single border. [NIST DLMF, equation 25.16.3](https://dlmf.nist.gov/25.16.E3)

For the specialization $P_n(X)=A(1)+B(1)X+C(1)X^2$ in primitive positive-leading integer normalization, define $H_n=\|P_n\|_1$. The specialization is nonzero: if all three component polynomials had the factor $z-1$, the quotient triple and $z$ times that quotient would be independent solutions of the original degree bounds and contact, contrary to rank $2n+1$. The absolute coefficients of $F$ through degree $n$ are at most 1 and those of $F^2$ at most $n+1$, so rebuilding $A$ and evaluating at 1 cost polynomial factors in (12). From (12) and (15), followed by the actual primitive division, we obtain the all-index bound
$$
     \limsup_{n\to\infty}\frac{\log H_n}{n^2}
         \le 21-6\log2-\frac92\log3=11.8973616\ldots . \tag{16}
$$
In particular this bounds the contribution of every prime to the primitive coefficients collectively. The earlier $21-12\log2=12.6822338\ldots$ bound was for the part of the leading coefficient supported on primes $>6n+3$ at indices of exact quadratic degree. Equation (16) also covers a specialization of degree at most one. It provides an absolute height upper bound. A proof of a small nonzero real evaluation for the same primitive polynomial remains necessary to exclude exact degree two.

## 3. The shifted remainder at its exact exponential scale

In the shifted problem $A,B,C$ have degrees at most $n$, $C(0)=0$, and $R_n(z)=A(z)+B(z)F(z)+C(z)F(z)^2=O(z^{3n+1})$. Put $T_n=[z^{3n+1}]R_n(z)$ in the same normalization. PR #38, [kernel equation (4)](../PER-proposal-alephnan-20261124-hermite-normality/kernels.md), proves $T_n\ne0$ and
$$
 \frac{R_n(z)}{T_n z^{3n+1}}
              =\mathbb E_n\prod_{i=1}^{2n+1}(1+zx_i)^{-1}\quad(z>0).
$$
Combining equations (5) and (11) gives for every fixed $z>0$
$$
 \lim_{n\to\infty}\left(\frac{R_n(z)}{T_n z^{3n+1}}\right)^{1/n}
             =\left(\frac{3((1+z)^{1/3}-1)}{z}\right)^3 . \tag{17}
$$
Each ratio is positive. Take $z=1$, and now use $P_n$ and $H_n$ for the **shifted** specialized primitive polynomial and its coefficient norm. Scale $T_n$ along with that polynomial. Then $P_n(G)=R_n(1)\ne0$. With $\gamma=-\log(27(\sqrt[3]2-1)^3)=0.7462951\ldots$,
$$
 \frac1n\log(H_n|P_n(G)|)
         =\frac1n\log(H_n|T_n|)-\gamma+o(1). \tag{18}
$$
Hence a fixed positive margin below $\gamma$ in the liminf of $n^{-1}\log(H_n|T_n|)$ would exclude exact degree two for $G$ by DET-0001. A liminf strictly greater than $\gamma$ obstructs the shifted coefficient-norm test. Equality leaves the subexponential factor to be determined. The prior finite-index bounds placed the real correction between $0$ and $2\log2$ in the limit. The coefficient product on the right is rational and its rate remains open.
