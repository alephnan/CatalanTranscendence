# A long Taylor zero in one irreducible factor

Use the original three functions, the eightfold Taylor condition, $h=h_s$, and the centered variables of [the contact theorem](contact.md). All constants in this note concern that fixed system. Write $m(F)$ for the logarithmic Mahler measure of the whole integer polynomial $F(y,X,Z,K)$ and $t(F)$ for its total degree in $X,Z,K$.

**Unconditional theorem.** Fix sufficiently large $s$. For every sufficiently large $n$ and every short matched $P$ supplied by the contact theorem with $P(0,X,Z,K)\ne0$, an irreducible factor $F$ over $\mathbb Q$ has at least two distinct powers of $X$. It has a nonzero endpoint and an integer $N$ such that
$$
 n/(2s)<N\le8n,\qquad
 \operatorname{ord}_{u=0} F(u-1,f(u),j(u),k(u))\ge N,\qquad
 6\deg_y F<N,\qquad m(F)< hN.
$$
Here $F$ is chosen primitive and integral. At fixed $s$, its $y$ degree tends to infinity with $n$.

**Conditional factor bound.** If $G$ has algebraic degree $d$ and primitive minimal polynomial $A$, then for all sufficiently large fixed $s$ the endpoint of this **one irreducible multivariate factor** is divisible by both
$$
 A(X-2ZK/c+K^2/c^2)^e,\qquad A(X-2ZK/c-K^2/c^2)^e,\qquad c=-1/32,
$$
where $e\asymp_d s/(\log s)^4$. In particular the selected factor has $X$-degree at least $2de$. The multivariate factor can be irreducible while its specialization at $y=0$ is reducible. This conclusion narrows the possible form of a factor carrying the long Taylor zero. It leaves room below the original degree budget.

## An additive choice of factor

For a polynomial of separate degrees $d_i$ in variables $x_i$, its coefficient of $x^k$ has modulus at most $e^{m(F)}\prod_i\binom{d_i}{k_i}$. In one variable this follows by writing the coefficient in terms of the roots and bounding it by the leading coefficient times the product of their maxima with 1, times the corresponding binomial. Apply this inequality in one variable and integrate the logarithm over the remaining unit circles. It bounds the logarithmic Mahler measure of each coefficient polynomial. Repetition proves the assertion, with the constant-polynomial case as the final step. The one-variable formula follows by integrating $\log|e^{i\theta}-a|$, whose mean is $\log\max(1,|a|)$. In particular integer polynomials have $m(F)\ge0$ by successively taking leading coefficients. Logarithmic measure is additive on products. Also $m(P)\le\log\|P\|_2$ by the geometric-to-quadratic mean inequality and orthogonality of the torus monomials. Thus
$$
 |F(x)|\le e^{m(F)}\prod_i(1+|x_i|)^{d_i},\qquad
 m(P)\le hn+O_s(\log(n+1)).
$$

Factor $P$ over $\mathbb Z$, counting repeated factors separately. Each factor germ is nonzero by functional independence, proved in [the source construction](contact.md). Their Taylor orders add. Allocate integers $N_i$ between zero and their respective actual orders so that $\sum_i N_i=8n$. The sum over factors of
$$
 6\deg_y F_i + m(F_i)/h + nt(F_i)/(2s)
$$
is at most $6n+n+n/2+o_s(n)<8n$. Choose a factor where $N_i$ exceeds its summand. A factor depending only on $y=u-1$ cannot have order exceeding its degree. Thus the selected factor has $t(F)\ge1$ and satisfies the stated four inequalities. The product endpoint is nonzero, so every factor has nonzero endpoint. If $\deg_y F$ stayed bounded on an unbounded subsequence, the factor germs would lie in a fixed finite-dimensional space of analytic functions. Its decreasing subspaces of germs vanishing to order $k$ eventually have zero intersection and hence eventually have dimension zero, contradicting $N>n/(2s)$.

The coefficient estimate is also given in [K. Mahler, *Inequalities for polynomials in several variables*](https://ems.press/content/book-chapter-files/27423).

## Estimates for the selected factor

The earlier estimates used true coefficient height. Here the Mahler bound controls the real continuation on two disks of different radii. Put $\gamma=1/12$. On $|u|\le3/2$, the three function coordinates are bounded and $1+|u-1|\le7/2$. A zero of order $N$ at $u=0$ gives on $|u|\le10/9$ the extra factor $(20/27)^N$. Since $\log(27/20)-\tfrac16\log(7/2)>\gamma$, the supremum there is at most $C_s e^{(h-\gamma)N}$. At $Y=\pi/4$, the contact theorem's ordinary endpoint parametrization on $|v|\le1/20$ therefore gives
$$
 |b_w(\pi/4)|\le C_s e^{(h-\gamma)N}20^w .
$$

When bounding conjugates and unknown coefficients, use instead $|v|=s^{-4}$. There $|y(v)|\le3s^{-4}$, so the $y$-variable costs at most $\exp(s^{-4}N/2)\le\exp(hN)$ at large $s$. For $|Y|\le1$, all function coordinates on the formal family are bounded by constants depending on $s,\alpha$ at each embedding; their degrees are bounded independently of $n$. The same observation holds after either first return on $|Y|,|w'|\le1$, where $w'$ is the formal return parameter. Cauchy's bound costs $s^{4w}$ at Taylor index $w$. After the exact denominator clearing $D_s^1(w)$ of the contact theorem, each of these coefficient polynomials has conjugate coefficient heights at most
$$
 \exp(2hN+Vw+o_{s,\alpha}(N)),\qquad V=4\log s+\log64+2H_s .
$$
This is uniform for $0\le w\le N$. Constants from fixed algebraic denominators and finitely many embeddings are absorbed in the error.

For a hypothetical $G=\alpha$ of degree $d$ take $E_{ds}$ from the contact theorem, $U=d(1+E_{ds})$ and
$$
 \tau=\frac{\gamma}{8(UV+\log20)},\qquad
 t=\frac{\tau}{32s(V+2)},\qquad e=1+\left\lfloor\frac{t}{4h}\right\rfloor .
$$
For each fixed $d$, take $s$ large enough that $2Uh<\gamma/4$ and $2h<\tau/(16s)$. For a nonzero cleared norm polynomial $Q_w$ as in the contact theorem the two bounds give
$$
 \log H(Q_w)\le 2dhN+dVw+o(N),\quad
 \log|Q_w(\pi)|\le(2dh-\gamma)N+(dV+\log20)w+o(N).
$$
The fixed-degree transcendence measure for $\pi$ cited and stated there would then imply $\gamma\le2Uh+(UV+\log20)w/N+o(1)$, impossible for $w\le\tau N$. Thus the exact swept-family contact holds through $\lfloor\tau N\rfloor$ for $F$.

At the first prime return the conjugate coefficient bound on the smaller disk applies to its residual order $i\le tN$. The primes of either class in $(tN,(\tau-t)N/(2s))$ have log-product divided by $N$ tending to $((\tau-t)/(2s)-t)/2>2h+Vt$. Apply (R2) of [the return proof](return.md), with its fixed-denominator clearance and norm argument, to the same ordinary coefficients. This gives full contact through $\lfloor tN\rfloor$ on each returned family. In the opposite class, the endpoint expression (R4) there has conjugate sizes only $O_{s,\alpha}(e^{hN})$: at $y=0$ the $y$-degree costs nothing in the Mahler bound. A supposed factor order $a\le t/(4h)$ would require its nonzero transverse coefficient to be divisible by primes of log-rate $t/(2a)\ge2h$. This contradicts the size bound. For $a=0$ use the first-return vanishing itself. Conjugation proves both claimed powers. Since $U\asymp_d s\log s$, $V\asymp\log s$ and $h\asymp\log s/s^3$, these choices give the stated asymptotic.

Finally suppose the selected $F$ were independent of $X$. All endpoint-family coefficients then lie in $\mathbb Q[Y]$ before clearing even without algebraicity of $G$. The preceding first swept-family proof applies with $d=1$, since the coordinate containing $G$ never occurs. In the class $p\equiv1\pmod4$, all primes from $2s+2$ up to $\tau N/s$ force $F(0,Y+w',cw')=0\pmod p$ by (R2) at residual order zero. Its integer coefficients after fixed clearing are $O_s(e^{hN})$ and these primes have log-rate $\tau/(2s)>h$. Therefore $F(0,Y+w',cw')=0$ in characteristic zero. The substitution is invertible in its two free variables, contradicting the nonzero endpoint. If a single positive power of $X$ were the only power in $F$, irreducibility would force $F$ to be associated to $X$, whose Taylor order is zero. This establishes the unconditional assertion.

## A degree bound after using the actual size of the factor

Under the same algebraicity hypothesis, the total functional degree $r=t(F)$ of the selected irreducible satisfies
$$
                         r\gg_d\frac{s}{(\log s)^{4/3}}.
$$
The original additive selection gives the stronger $N>nr/(2s)$ for this very factor. Its conditional Taylor contact is therefore $N\gg_d n/(\log s)^{4/3}$. Both estimates concern the same irreducible factor in the original polynomial, before specialization.

Indeed keep the disk $s^{-4}$ and $V$ above, so all the coefficient estimates hold uniformly for $1\le r\le s$. In the arithmetic argument replace $U$ by $U_r=d(1+E_{dr})$, using $E_{\max(2,dr)}$ for degree one. The first returned family has degree at most $2r$ in its return parameter. Thus one can take $\tau_r=\gamma/[8(U_r V+\log20)]$ and $t_r=\tau_r/[32r(V+2)]$. The size hypotheses hold because they already hold at $r=s$. For a fixed $s$ there are only finitely many possible $r$, so the required index thresholds can be made common. The nonzero endpoint has total degree at most $r$. The two powers previously proved therefore give
$$
 r\ge 4d\left(1+\left\lfloor\frac{t_r}{4h}\right\rfloor\right)>\frac{d t_r}{h}.
$$
Since $U_r\ll_d r\log(2s)$ and $V\ll\log(2s)$, this yields $h r^3(\log(2s))^3\gg_d1$. Use $h\ll\log(2s)/s^3$ to conclude. This argument uses the actual measured degree of a selected factor and the original height budget.

The [exact constant check](irreducible_check.py) gives $e\ge33{,}774{,}331{,}839{,}673$ at $s=2^{144},d=2$ in this conditional theorem. The calculation checks rate inequalities. It does not construct a form at that size.
