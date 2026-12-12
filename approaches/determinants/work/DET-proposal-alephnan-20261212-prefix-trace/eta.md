# The fixed dyadic exceptions

Only $\theta\ne r$ and $2\theta\ne r$ for rational $r$ are needed for the product tests. We give a short proof to keep the specialization independent of any assertion about a common polynomial. This reproduces the series normalization in [the dyadic Ramanujan calculation](../../../periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md), §§1–2, and the irrationality argument uses Calegari's elliptic equation. See [the source record](scope.md).

Put $d_j=4^j/((2j+1)\binom{2j}j)$, so the value in [the moment note](moments.md) is $\theta=\frac12\sum_{j\ge0}d_j/(2j+1)$ in $\mathbb Q_2$. Write $s_2(j)$ for the binary digit sum. The factorial formula gives $\nu d_j=2j-s_2(j)$. The recurrence $(2j+1)d_j=2j d_{j-1}$ gives for $f(z)=\sum d_jz^j$
$$
       2z(1-z)f'(z)+(1-2z)f(z)=1 .
$$
On the dyadic closed unit disc $f(z)+f(1-z)$ satisfies the homogeneous equation. Its constant and then all further coefficients vanish by the recurrence. Comparing coefficients at $z=-u$ gives
$\sum_{j\ge k}\binom jk d_j=-(-1)^k d_k$.
The rational beta integral $d_j=\int_0^1(1-t^2)^jdt=\sum_{k=0}^j(-1)^k\binom jk/(2k+1)$ follows by the same recurrence. Multiply it by $d_j$, sum and interchange to obtain
$$
                     \sum_{j\ge0}d_j^2=-2\theta .
$$
All translations and interchanges here are valid since valuations in the outer index $j$ tend to infinity uniformly over each finite inner sum.

Let $t=1+16x$ and define
$$
 \mathcal L=t^2(x\,d/dx)' -4,\qquad
 A=t^{1/2}\sum_{j\ge0}\binom{2j}j^2(-x)^j,\qquad
 D=-\frac14\sum_{j\ge0} d_j^2 t^{j+1},
$$
where $\mathcal L y=t^2(xy')'-4y$. Then $\mathcal L A=0$ and $\mathcal L D=t$. For the former, substituting $y=t^{1/2}F$ gives after division by $t^{3/2}$ the equation $xt F''+(1+32x)F'+4F=0$, which follows from the coefficient ratio. For the latter, in the variable $t$ the operator is $16t^2((t-1)d^2/dt^2+d/dt)-4$. Use the recurrence for $d_j$ squared. The series for $D$ converges near zero in $\mathbb Q_2$ with $D(0)=\theta/2$.

The solution $B$ of $\mathcal L B=t$, $B(0)=0$, is rational coefficientwise. In fact
$$
          B=A\int_0^x\frac{1}{s A(s)^2}
                   \left(\int_0^s\frac{A(y)}{1+16y}\,dy\right)ds .
$$
This follows by differentiation and $A(0)=1$. The coefficients of $A$ are integers since $16^k\binom{1/2}{k}$ is integral, as seen for $k>0$ from $(-1)^{k-1}2^{2k+1}\binom{2k-2}{k-1}/k$ and the integral Catalan numbers. Consequently $[x^m]B$ has denominator dividing $\operatorname{lcm}(1,\ldots,m)^2$ by the two formal integrations. The recurrence for either solution has nonzero leading coefficient $m^2$ and reads for $m\ge3$
$$
           m^2 y_m=(4-32(m-1)^2)y_{m-1}-256(m-2)^2 y_{m-2}.
$$
Thus $\log|y_m|\le(m\log16)+o(m)$ in real absolute value, with $\log0=-\infty$. Indeed the transfer matrix of $(y_m,y_{m-1})$ tends to a matrix with double eigenvalue $-16$. For any $\delta>0$ choose a fixed basis scaling its Jordan off-diagonal below $\delta/2$. Eventually the induced maximum norm of the transfer matrices is at most $16+\delta$. Let $\delta\downarrow0$ in the exponential rate.

Uniqueness at prescribed constant gives $D=B+(\theta/2)A$. For every $m\ge1$, the first contribution to $[x^m]D$ comes from $j=m-1$ with binomial coefficient one, and all later terms have strictly higher valuation since $2j-s_2(j)$ increases strictly. Hence
$$
            \nu [x^m]D=8m-6-2s_2(m-1).
$$
If $\theta$ were rational, multiplication of these nonzero coefficients by $\operatorname{den}(\theta/2)\operatorname{lcm}(1,\ldots,m)^2$ would give nonzero integers. By the prime number theorem their real absolute values are at most $\exp((\log16+2+o(1))m)$, while divisibility at two gives a lower bound $\exp((8\log2+o(1))m)$. Since $\log16+2<8\log2$, this is impossible. Thus $\theta$ is irrational.
