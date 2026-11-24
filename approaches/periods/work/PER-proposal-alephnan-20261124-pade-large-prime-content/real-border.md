# The real remainder is an adjacent mixed determinant, not the arithmetic border

The upper bound for the arithmetic border alone cannot predict the sign or size of the evaluation. Here is a second determinant whose ratio to **that same border** is the monic real remainder. In fact the identity holds as a polynomial in $X$.

Use the unsigned sequences $u_k=(2k+1)^{-2}$, $v_k=\sum_{i=0}^k u_i u_{k-i}$ of the [bound](border-bound.md). Define polynomial tails
$$ M_0(X)=X,\quad N_0(X)=X^2,\qquad M_{k+1}=u_k-M_k,\quad N_{k+1}=v_k-N_k. $$
Form a $(2n+2)$-square matrix, in two successive blocks of $n+1$ columns, with entries
$$ \mathcal B_n(X)=\big[M_{1+k+j}(X)\ \big|\ N_{1+k+j}(X)\big]_
 {\,0\le k\le2n+1,\;0\le j\le n}. $$

**Matched-border identity (proved here).** For $n\ge1$ with $\det H\ne0$, there is a sign $\varepsilon_n\in\{-1,1\}$ independent of $X$ such that
$$ \det\mathcal B_n(X)=\varepsilon_n\,\det H\,P_n(X)/c_n. \tag{1} $$
In particular the determinant has degree exactly two, not growing degree. No nonvanishing at $G$ is implied.

For proof, use the two output rows $T_A,T_B$ in the [local test](local-test.md). The Schur complement gives
$$
 \det\begin{pmatrix}H&h\\ T_A+XT_B&X^2-\sum_{i=0}^n s_i\end{pmatrix}
  =\det H\, (X^2+\beta X+\alpha).
$$
Here $s_i=(-1)^i v_i$; $\alpha,\beta$ are the constant and linear monic outputs, so the parenthesis is $P_n(X)/c_n$. As in (6) of the bound, multiply ordinary row $r$ by $(-1)^r$, each $B_j,Q_j$ column by $(-1)^j$, and reverse the order in each of those two blocks; multiply the final row by $(-1)^{n+1}$. The ordinary rows now read
$$\big(u_{1+k+j}\mid v_{1+k+j}+v_{2+k+j}\mid v_{n+1+k}\big),$$
with the middle $j$ ranging from 0 to $n-1$. The final row reads
$$\big(M_{1+j}(X)\mid v_{1+j}\mid N_{n+1}(X)\big).$$
For example the original final $B_j$ entry is $X-\sum_{i=0}^{n-j}(-1)^iu_i$; its sign-corrected reversal is exactly $M_{1+j}(X)$.

Starting instead from $\mathcal B_n(X)$, make the new ordinary row $k$ the sum of old rows $k,k+1$ for $0\le k\le2n$, and retain old row 0 as the final row. This map is unimodular: old row 0 is supplied and the others are recovered recursively. In the second block make its first $n$ columns the sums of successive old columns and keep its last column. This too is unimodular. The two resulting displays are precisely those above, proving (1).

## A real determinant bound and its limitation

Retain $\mu,\nu,\Lambda$ from the [proof of the arithmetic bound](border-bound.md). For $X=G$ the tails are
$$ M_t(G)=\int\frac{x^t}{1+x}\,d\mu,\qquad N_t(G)=\Lambda\!\left(\frac{x^t}{1+x}\right). $$
For the base case of the second formula, $F(z)^2=\int(1+zx)^{-2}\,d\nu$ for $0\le z<1$ by the convolution moments. Absolute convergence of $F$ at 1 and dominated convergence give $G^2=\int(1+x)^{-2}\,d\nu=\Lambda((1+x)^{-1})$. Both recurrences now follow by multiplying the integrand by $1+x$.

Use the same monic Chebyshev row and column bases. The two transformed entries are $\int w T_k^*T_j^*\,d\mu$ and $\Lambda(wT_k^*T_j^*)$ with $w=x/(1+x)$, $|w|,|w'|\le1$. They are bounded by $(8+8(k^2+j^2))4^{-(k+j)}\le K4^{-(k+j)}$, since $k\le2n+1,j\le n$ and $K=20+80n^2$. Thus, with $m'=2n+2$ and $W'=\sum_{k=0}^{2n+1}k+2\sum_{j=0}^n j=3n^2+4n+1$,
$$|\det\mathcal B_n(G)|\le(\sqrt {m'}K)^{m'}4^{-W'}.$$
Let $\rho_n=P_n(G)/c_n$. From (1) and $2^E R_n\le V_n|\det H|$ in the [bound](border-bound.md) we obtain the actual coupled estimate
$$ R_n|\rho_n|\le V_n(\sqrt {m'}K)^{m'}\,2^{-E}4^{-W'}. \tag{2} $$
All inputs refer to precisely the same rational kernel and specialization. One **cannot** divide the two Archimedean *upper* bounds for the determinants to assert $\rho_n=O(4^{-(3n+1)})$. Nor does (2) tend to zero on the established scale.

The target score is $S_n=\|P_n\|_1 c_n|\rho_n|\ge R_n^2|\rho_n|$. A nonzero successful subsequence must have $|\rho_n|=o(R_n^{-2})$. A feasible next step is a lower estimate for the adjacent determinant ratio $|\det\mathcal B_n(G)/\det H|$ together with a lower bound on the good part, or a genuinely sharp upper estimate for the ratio **and** the full height on a common subsequence. For example, uniform bounds $R_n\ge\exp(\gamma n^2)$ and $|\rho_n|\ge\exp(-(2\gamma-\epsilon)n^2)$ with $\gamma,\epsilon>0$ on all sufficiently large eligible indices would obstruct their score. Neither lower estimate is proved here. [Exact finite comparison](README.md)
