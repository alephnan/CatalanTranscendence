# One possible nonvanishing test

For the lattice in [the rate check](proof.md), the following is sufficient at any of the four indicated slopes. It is **open** whether the short vectors can meet it. Fix $c<\log\alpha-\log2$ and $\epsilon>0$. If for unbounded $n$ a nonzero vector has norm at most $e^{cn}$ and
$$
                         v_2(t)<(3/2-\epsilon)n ,
$$
then $\theta_r$ is irrational. This compares the valuation of the integer *before* any cancellation in the pair $(t,k)$.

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

For integral $u,v$ in the adjacent pair of [the rate check](proof.md), the last bounds and the valuation of $a_n$ give
$$
 \nu(Q-\rho P)\ge 3n/2-O(\log(n+2)),\qquad
 v_2(k-\rho t)\ge 3n/2-O(\log(n+2)).
$$
Taking rational components costs at most one in valuation by averaging conjugates. If $\theta_r$ is rational, the real bound forces $k=\theta_r t$ eventually for every vector in the stated norm range. Since $\rho\ne\theta_r$ the last display implies $v_2(t)\ge 3n/2-O(\log(n+2))$. This proves the test. No identity between the real and dyadic constants is presumed.
