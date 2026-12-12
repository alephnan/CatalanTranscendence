# One possible nonvanishing test

The integer $t$ in [the filtered test](proof.md) is taken before any primitive reduction. If for unbounded $n$ a nonzero input satisfies
$$
      \|(u,v)\|\le e^{cn},\qquad v_2(t)<(21/16-\epsilon)n
$$
with fixed $c<\tau$ and $\epsilon>0$, then $\theta_r$ is irrational. This criterion is **open**. The following derivation of the local limit uses the variables in [inputs.md](inputs.md) and includes the argument of [#140](https://github.com/alephnan/CatalanTranscendence/pull/140) for our normalization.

## A common irrational limit

The notation is as in [inputs.md](inputs.md). Put $\rho=W(1)=-\tfrac14\sum_{j\ge0}e_j\in\mathbb Q_2$. Indeed $\nu(e_j)=4j-2S(j)$ by the factorial valuation formula, so $W(y)$ is analytic for $|y|_2<4$. Replace $H$ by $W$ in $Y_s$ including both occurrences in $J$. The differential equations remain unchanged, and the new value of $Y_s$ at zero is $(\lambda^2-i\lambda)\rho=\rho$. Thus the resulting series $D_sY_s$ is $\rho A_s-B_s$.

This new expression converges for $|x|_2<\sqrt2$. Scale both $u,x$ by an element of absolute value $\sqrt2$ in the identity $x=uQ/P$. The rescaled series has integral coefficients with linear term one, hence integral reversion and $|u|_2=|x|_2$ in the open disk. We have $|l|_2<1$, $|w|_2<1/2$, $|v|_2=1$ and $|1-s|_2=1/\sqrt2$. In $J(v)$ the argument is $l^2$ and $1+v=2/(1+l^2)$. All denominators are therefore nonzero and the series converge throughout. The valuation of $a_n$ in [inputs.md](inputs.md) gives $z_n\to\rho$ in both embeddings. From the successive differences there we obtain the stronger error
$$
             \nu(z_n-\rho)\ge 2n-O(\log(n+2)).
$$

For completeness, the irrationality of this normalization follows directly from the differential equation in [#41, §2](../PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md). We give the argument to avoid a sign or normalization assumption about a dyadic $L$-value. Here $y$ is a fresh variable and $v=1+16y$. Put
$$
 A=v^{1/2}E(1-v),\qquad D=-\tfrac14\sum_{j\ge0}e_j v^{j+1},\qquad
 L=v^2\frac d{dy}y\frac d{dy}-4 .
$$
Then $LA=0$ by the Legendre equation, and $LD=v$ by
$(2j+1)^2e_j=4j^2e_{j-1}$. Thus $D=B+\rho A$ over $\mathbb Q_2$ where $LB=v$ and $B(0)=0$. The last equation determines $B$ uniquely over $\mathbb Q$. The series $A$ is integral since $16^j\binom{1/2}j$ and $\binom{2j}j^2$ are integers. With $\Theta=y\,d/dy$,
$$
              \Theta(A^2\Theta(B/A))=y A/v .
$$
Therefore $\operatorname{lcm}(1,\dots,n)^2[y^n]B$ is integral. Both $A,B$ are regular for $|y|<1/16$ in the complex plane by the equations and regular germs at zero. If $\rho$ were rational, clearing its fixed denominator and that lcm squared would give integers bounded in absolute value by
$\exp((4\log2+2+o(1))n)$ by the prime number theorem. But for $n\ge1$ the $j=n-1$ term in $[y^n]D$ has valuation $8n-6-2S(n-1)$, strictly below all later terms by the growth of $\nu(e_j)$. These integers would thus be nonzero multiples of $2^{8n-O(\log n)}$, impossible since $4\log2>2$.

## Applying the test

By the local bound and the indices of the filter, $Q-\rho P$ has valuation at least $21n/16-O(\log n)$. Taking the rational component loses at most one in valuation, so
$$
             v_2(k-\rho t)\ge 21n/16-O(\log n).
$$
If $\theta_r$ were rational, the real estimate would force $k=\theta_r t$ for all sufficiently large indices under consideration. Then $v_2(t)\ge21n/16-O(\log n)$, since $\rho-\theta_r\ne0$. This proves the test. It uses no identification of the dyadic limit with any real constant.
