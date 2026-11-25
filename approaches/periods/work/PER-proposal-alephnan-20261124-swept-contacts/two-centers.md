# Simultaneous Taylor contacts at a prescribed algebraic terminal value

Fix any real algebraic number $\alpha$ of degree $d$. The original scalar Taylor matching at $u=0$ and the swept formal contact at $u=1$ are simultaneously attainable at the height of the [three-coordinate construction](contact.md), even with this independently prescribed terminal value. The constructed form has a nonzero endpoint polynomial. The result gives a limitation on arguments using only these two sets of Taylor conditions, total degree and centered coefficient height. It leaves open methods using analytic information that identifies the actual endpoint, selecting particular factors or imposing additional conditions on the forms.

The assertion applies both to the original logarithm and to the [single-coordinate slope constructions](many-slopes.md). Fix the auxiliary germ at each profile before taking $n$ large, and use its clearing scale $Q$ ($Q=64$ for the original logarithm). Set
$$
 N_m=\binom{m+3}{3},\quad H_m=\sum_{j=1}^m1/j,\quad
 V_m=2H_m+\log(3Q),\quad
 B_m=32(\log Q+4H_m)+8\log2,\quad b_s=B_s/(N_s-8).
$$
Here $b_s$ is the sufficient threshold in the original counting proof, whose stated existence rate is $h_s=2b_s$.

Choose $s=s_0+s_1$ and $0<\tau<1$ such that $(1-\tau)N_{s_0}>8$ and $N_{s_1}>2d(s_1+1)$. Define
$$
 b_0=\frac{32(\log Q+4H_{s_0})+8(1-\tau)\log2}{(1-\tau)N_{s_0}-8},
 \qquad
 b_1=\frac{2d(s_1+1)V_{s_1}\tau}{N_{s_1}-2d(s_1+1)}.               \tag{1}
$$
For every fixed $h>b_0+b_1$ and all sufficiently large $n$ there is an integral polynomial $P(y,X,Z,K)$ of $y$-degree at most $n$, coordinate total degree at most $s$, height at most $e^{hn}$, and $P(0,X,Z,K)\ne0$, with
$$
 P(u-1,f(u),j(u),k(u))=O(u^{8n}),\qquad
 P(y(v),\Psi_v(\alpha,Y,0))=O(v^{\lceil\tau n\rceil})
       \quad\hbox{in }\mathbb Q(\alpha)[Y][[v]] .                  \tag{2}
$$
Here $\Psi$ is the same triangular family as in the [return proof](return.md), using the chosen auxiliary $k$. The second condition allows one extra terminal Taylor row as well: replace $T=\lceil\tau n\rceil$ below by $T=\lfloor\tau n\rfloor+1$. The $f,j$ used at the rational origin are the actual Catalan and arctangent germs. No algebraicity of their actual terminal values is used to construct $P$.

## Two independent counts

Write $T=\lceil\tau n\rceil$. First allow $y$-degree $n-T$ and coordinate degree $s_0$ in the origin form $P_0$. The number of integer unknowns is $N_{s_0}(n-T+1)$. Match the first **$8n$** rows. At row $w$, the origin clearing and Cauchy estimate in the contact theorem bound the logarithm of each cleared matrix entry by
$$
 (n-T)\log 2+(\log Q+4H_{s_0})w+o_s(n)
$$
uniformly on $0\le w<8n$, with constants also allowed to depend on the fixed germ. For inputs in the integer box of width $\lfloor e^{g_0 n}\rfloor$, a row output costs at most an additional $g_0n+O_s(\log(n+1))$ in log-cardinality. Summing, the leading input-minus-output log count divided by $n^2$ is at least
$$
 ((1-\tau)N_{s_0}-8)g_0-32(\log Q+4H_{s_0})-8(1-\tau)\log2 .
$$
For $g_0>b_0$ two inputs agree. Their nonzero difference is matched and respects the coefficient box. Divide out its largest common power of $y$. At $u=0$ one has $y=-1$, so this retains all $8n$ rows and yields a nonzero endpoint.

For the terminal form $P_1$ allow $y$-degree $T$ and total coordinate degree $s_1$. Require $2T$ formal rows at $v=0$. Each row is a polynomial in $Y$ of degree at most $s_1$, because $\Psi_v(\alpha,Y,0)$ is affine in $Y$. Choose an integral basis of $\mathbb Q(\alpha)$; a fixed integer clears the powers of $\alpha$ through $s_1$. The endpoint clearing in the contact theorem bounds the remaining common denominator at row $w$ by $\exp((\log Q+2H_{s_1})w+o_s(n))$. At every conjugate, all coordinate germs remain bounded on $|v|=1/3$, $|Y|=1$. Since $|y(v)|\le3/4$ there, the $y$-powers cost no exponential term in $T$. The embedding-to-basis coordinate map is fixed and bounded. Consequently every entry in the resulting $d(s_1+1)$ integer rows per order has log-size at most $V_{s_1}w+o_{s,\alpha}(n)$.

There are $N_{s_1}(T+1)$ unknowns. For coefficient exponent $g_1$ the leading input-minus-output log count divided by $n^2$ is at least
$$
  \tau\left[(N_{s_1}-2d(s_1+1))g_1-2d(s_1+1)V_{s_1}\tau\right].
$$
Here $\sum_{w<2T}w=2T^2-T$. For $g_1>b_1$ the nonzero integer difference has contact at least $2T$. Its common power $y^r$ has $r\le T$ and $y(v)$ has a simple zero. Division therefore leaves contact at least $T$ and a nonzero endpoint. This explains why the terminal factor was constructed at twice the target order.

Take $P=P_0P_1$ with $g_0>b_0$, $g_1>b_1$, $g_0+g_1<h$. The degrees add within the stated bounds. The endpoint is the product of two nonzero polynomials over a field. The two Taylor orders in (2) hold by multiplication of analytic or formal germs. Coefficient convolution costs at most $O_s(n+1)$ times the two heights, absorbed by the strict height margin. Functional independence proved for the chosen germ ensures that the nonzero polynomial $P$ also evaluates to a nonzero analytic germ at the rational origin. This construction explicitly permits reducible forms.

## Cost at the two swept-contact rates

Take $\tau=1/[4(UV_s+\log20)]$ with the all-index or Davenport–Schmidt $U$ from the [contact theorem](contact.md). For fixed $d$ and either the original scale or the growing finite lists specified in [the slope construction](many-slopes.md), one has respectively
$$
 s\tau=O_d((\log s)^{-2})\quad\hbox{or}\quad
 s\tau=O_d((\log s)^{-1}) .
$$
For $s_1$ the nearest integer to $\theta s$, $\theta=o(1)$ and $\theta s\to\infty$, (1) gives
$$
  b_0/b_s\le 1+O(\theta+\tau+1/s),\qquad
  b_1/b_s\ll_d \frac{s\tau}{\theta^2}.
$$
Indeed $B_{s_0}\le B_s$, $N_{s_0}/N_s=1+O(\theta+1/s)$, and $V_{s_1}/B_s$ is bounded uniformly since $H_{s_1}\le H_s$. Choosing $\theta=(\log s)^{-2/3}$ in the all-index case and $\theta=(\log s)^{-1/3}$ in the subsequence case shows that (2) costs at most $(1+O_d((\log s)^{-2/3}))b_s$ and $(1+O_d((\log s)^{-1/3}))b_s$, respectively, with any strict margin under the box estimates. In particular both are below the stated $2b_s$ rate at all sufficiently large fixed $s$. In this construction the terminal contact with the subsequence value of $\tau$ is available at every sufficiently large $n$, since $\alpha$ was prescribed directly.

Thus a conclusion that every form satisfying (2) and the original height bound has zero endpoint would contradict these constructions. This includes deductions made from the modular returns of these same Taylor rows, regardless of correlations between the arithmetic progressions. The examples do not identify $G$ with $\alpha$, and the argument does not control irreducible factors selected from globally matched forms.
