# The linear correction for an individual integer shift

**Theorem.** Fix a real $\alpha\ne G$ and $d=G-\alpha$. At every limiting crossing $\tau_j(d)$ in [the critical spectrum](crossings.md), the finite real crossing has position
$$
 \ell^*_{n,j}=\tau_j(d)n^2-(1+\tau_j(d))n+O_{d,j}(1).                 \tag{9}
$$
In particular the signed growth limit [(8)](crossings.md) holds for **every** fixed $\tau>0$ and **every** integer sequence $l=\tau n^2+o(n)$, even if $\tau$ is an exact limiting crossing for this $\alpha$. For $l=\tau n^2+bn+o(n)$, with $b$ real, the same conclusion holds whenever $D(\tau,d)\ne0$ or $b\ne-(1+\tau)$. If $d$ is nonreal then $D(\tau,d)$ never vanishes for positive real $\tau$, so the signed limit also holds on every convergent positive critical ratio.

**Proof.** Set $N=n-1/2$, $\theta=(l+n-1)/N^2$, $s_i=i/N$, $a_0=1/\sqrt2$ and $a_i=1$ for $i>0$. Uniformly for $\theta$ in a compact subset of $\Re\theta>0$ and for all $0\le i,j<n$,
$$
 \frac{N H_{ij}}{a_i a_j}=K_\theta(s_i,s_j)+O(N^{-2}).               \tag{10}
$$
Indeed put $x=e^{-X/N^2}$, $y=e^{-Y/N^2}$ in [(1)](outliers.md). The exponential containing $t$ becomes *exactly* $e^{-\theta(X+Y)}$. Relative to (4), the scalar weight gains
$$
 e^{-X/N^2-Y/(2N^2)}
 \sqrt{\frac{X/N^2}{1-e^{-X/N^2}}}
 \,\frac{(X+Y)/N^2}{1-e^{-(X+Y)/N^2}}.
$$
For $X+Y\le N^2/2$ this differs from 1 by $O((X+Y)/N^2)$ by smoothness at zero. The new cosine and hyperbolic-cosine arguments are $2i\arccos(e^{-X/(2N^2)})$ and $2j\operatorname{arcosh}(e^{Y/(2N^2)})$. Their respective differences from $2s_i\sqrt X$ and $2s_j\sqrt Y$ are bounded by $C(X^{3/2}+Y^{3/2})/N^2$ in this region. This follows from $\arccos(e^{-z/2})=\sqrt z(1+O(z))$ and $\operatorname{arcosh}(e^{z/2})=\sqrt z(1+O(z))$, uniformly for $0\le z\le1/2$. The trigonometric difference is at most its argument difference and the hyperbolic one costs an additional factor at most $e^{Y/N+2\sqrt Y}$ by the bound used for (4). These error terms have integrable majorants after extracting $N^{-2}$. In the complementary region the same global domination as in (4) makes both tails exponentially small in $N^2$. This proves (10) including index zero and complex $\theta$ as stated.

Write $w_i=a_i^2/N$. These positive weights total 1. The cells of width $1/N$ centered at $s_1,\ldots,s_{n-1}$ cover $[1/(2N),1]$. The remaining half-cell $[0,1/(2N)]$ has weight $w_0$ and uses its left endpoint. Thus this rule approximates the integral of a $C^2$ function on $[0,1]$ with error at most $C(\|f'\|_\infty+\|f''\|_\infty)/N^2$, by Taylor's formula, cancellation at the full midpoints, and the mean-value bound on the half-cell.

From (10) and these weights one obtains, locally uniformly in $\theta$ and $1/d$,
$$
 D_n(l/n^2,d)=D(\theta,d)+O(N^{-2}).                                  \tag{11}
$$
Here are details for the determinant error. In each discrete Fredholm coefficient use the kernel values $N H_{ij}/(a_i a_j)$ and weights $w_i$. For fixed $k$, replace the $k$ rows of each evaluation determinant successively with those of $K_\theta$; Hadamard's inequality gives an error at most $N^{-2} k C^k k^{k/2}$ uniformly in all nodes. Repeated nodes cause no problem in the sum; a determinant with two equal rows vanishes. The discrete coefficients can be summed over all $k\ge0$ since repeated nodes are unavoidable for $k>n$.

The remaining coefficient is quadrature for the $k$-fold integral of $\det[K_\theta(x_i,x_j)]$. The kernel and its partial derivatives of total order at most two are uniformly bounded by differentiating under (4), with only polynomial factors in $\sqrt X,\sqrt Y$. In one integration variable a derivative affects just its row and column. More explicitly, differentiate first with independent row and column variables and then restrict to the diagonal tuple. Each of the pure first or second derivatives differentiates one row or column. In the mixed derivative one differentiates a row and a column, using the mixed partial in their common entry. Each resulting determinant satisfies a bound $C^k k^{k/2}$, uniformly in $k$ and all nodes, by Hadamard. Telescoping the $k$ product integration operators against the corresponding quadrature operators of norm 1 now gives a total error at most $N^{-2} k C_1^k k^{k/2}$. Summation of these bounds after division by $k!|d|^k$ proves (11).

At a finite real crossing (11) implies $D(\theta,d)=O(N^{-2})$. Its limiting zero is simple by (7). Consequently $\theta=\tau_j(d)+O(N^{-2})$, which gives (9) after multiplication by $N^2$ and subtraction of $n-1$. If $l=\tau n^2+bn+o(n)$ and $D(\tau,d)=0$, a first-order Taylor expansion in (11) gives in fact
$$
 n D_n(l/n^2,d)\longrightarrow (1+\tau+b)\,\partial_\tau D(\tau,d).
$$
When the right side is nonzero this yields (8), using the two primitive limits and $Q_{n,l}(\alpha)=(-d)^nD_n$. At a nonresonant ratio (5) already supplies the nonzero determinant limit. This proves the theorem.

At the tuned linear correction $b=-(1+\tau_j)$, (9) leaves a bounded-width window on the real shift axis around the actual crossing. The obstruction (8) concerns the prospect of obtaining an exponentially small signed resultant from this pencil. It does not preclude a hypothetical quadratic minimal polynomial for $G$.
