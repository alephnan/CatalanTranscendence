# A cubic recurrence and its rational projections

## Rate check

Write $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$ with the primitive character modulo four. Set $s=\sqrt3>0$, $g=G/2$ and $\gamma=\pi^2/32$. Over $K=\mathbb Q(s)$ take
$$
 \begin{aligned}
 n^2 c_n &= [10n(n-1)+3-(2n-1)s]c_{n-1}+2(n-1)^2 c_{n-2}
                    &&(n\ge2),\\
 a_0&=1,\qquad a_1=3-s,\qquad b_0=0,\qquad b_1=(1+s)/2 .
 \end{aligned}                                                    \tag{1}
$$
Both $a,b$ solve (1). They also give a generalized continued fraction. Put $C_j=10j(j-1)+3-(2j-1)s$. For $n\ge1$ set $D_{n,n}=C_n$ and work backwards by
$$
             D_{n,j}=C_j+2j^4/D_{n,j+1}\quad(1\le j<n).
$$
Then $b_n/a_n=b_1/D_{n,1}$ by the continuant recurrence, since multiplying both sequences by $(n!)^2$ gives recurrence coefficients $C_n,2(n-1)^4$.

Write $\bar u$ for the conjugate sending $s$ to $-s$. For fixed $r\in\mathbb Q$ put
$$
 L_r(u+vs)=u+rv\quad(u,v\in\mathbb Q),\qquad
 x_n=L_r(b_n/a_n)=p_n/q_n,\qquad \theta_r=g+r\gamma .
$$
Always reduce to coprime integers with $q_n>0$. Thus $2\theta_r=G+r\pi^2/16$ includes every rational slope. The same projection arises by eliminating one of the two periods. Write $a_n=u+vs$, $b_n=b_n^{(0)}+s b_n^{(1)}$. First treat $g,\gamma$ as formal variables. The two rational coefficient forms in $a_n(g+s\gamma)-b_n$ are
$$
             u g+3v\gamma-b_n^{(0)},\qquad
             v g+u\gamma-b_n^{(1)} .
$$
The multipliers $u-rv,ru-3v$ give $(u^2-3v^2)(\theta_r-x_n)$. Every rational combination eliminating the other direction is proportional to this one, since both conjugates of $a_n$ are nonzero. No Galois action on the real periods is assumed.

For a direct proof of irrationality one would need $0<|q_n\theta_r-p_n|\to0$ along an unbounded set. Put
$$
 \alpha=5+3s,\quad \beta=5-3s=-2/\alpha,\qquad
 T=\log|\alpha/\beta|=3.95087369\ldots,\quad
 H=\log\alpha+\tfrac12\log2=2.66858402\ldots .
$$

**Theorem 1 (proved here).** The two conjugate ratios tend in the reals to $g+s\gamma$ and $g-s\gamma$, respectively. At the dyadic place they tend to the **same** number, with the exact precision in [the local calculation](dyadic.md). For every fixed $r\in\mathbb Q$,
$$
 |\theta_r-x_n|=\exp(-Tn+o(n)).
$$

**Theorem 2 (obstructed).** For every fixed $r\in\mathbb Q$ and every $\epsilon>0$,
$$
 \begin{aligned}
 \log q_n &\le(2H+2+o(1))n &&\text{on all indices},\\
 \log q_n &\ge(H+3/2-\epsilon)n &&\text{with }O_{r,\epsilon}(X^{2/3})\text{ exceptions for }n\le X.
 \end{aligned}                                                       \tag{2}
$$
The gap $H+3/2-T=3/2+\tfrac32\log 2-\log\alpha=0.2177103\ldots$ is positive since $e^{3/2}>4$ and $\alpha<11<4\cdot2^{3/2}$. Thus for each fixed $\epsilon>0$ the primitive forms have absolute value at least $\exp((H+3/2-T-\epsilon)n)$ outside a set with the same exceptional count. The stronger lower bound with $3/2$ replaced by $2$ holds at $r=0$ and outside an explicit countable set of slopes in [the denominator proof](density.md).

The two components before eliminating the slope and clearing denominators have absolute sizes $\exp(-(\log\alpha-\log2+o(1))n)$. The unique positive rational factor making their four input coordinates primitive integers has logarithm $(2+\tfrac12\log2+o(1))n$ in natural density. The jointly primitive component forms therefore grow at rate $0.7177103\ldots$ in density. See [the joint bound](density.md#joint-height).

**Three sizes.** Natural logs divided by $n$. The joint columns are the primitive multiplier and the maximum absolute coordinate after scaling. The last three columns use the actual reduced denominators. The $3/2$ in (2) permits the exceptional first-band slope $r=-3/2$ and its opposite.

| $n$ | multiplier | joint height | $r=0$ | $r=1$ | $r=-1$ |
|---:|---:|---:|---:|---:|---:|
|40|1.921892|4.152038|6.380566|6.505530|6.485819|
|80|2.211886|4.482113|6.946305|6.871318|6.902599|
|120|2.189892|4.475105|6.983210|6.960206|6.983507|

For the same indices the next table gives the negative log of each absolute error divided by $n$. The last column is the log of the absolute primitive form at $\theta_0=g$, divided by $n$. The continued fraction quotients are taken before projection in the first two columns. All displayed finite rates are rounded.

| $n$ | positive root | negative root | $r=0$ | primitive form at $r=0$ |
|---:|---:|---:|---:|---:|
|40|3.851829|4.069481|3.869162|2.511404|
|80|3.895551|4.015827|3.904216|3.042089|
|120|3.911734|3.996400|3.917511|3.065699|

[Author replay](replay.py) · [Output](output.txt) · [Primitive witnesses for $G$](witnesses.json)

**Decision.** The cubic symmetry changes the logarithmic real convergence of the individual Calegari recurrence to exponential convergence in both embeddings. This makes it important to decide whether cancellations in *reduced* slope projections can reverse the height comparison. Equation (2) excludes a proof by these direct forms on any subsequence whose counting function exceeds every constant multiple of $X^{2/3}$. A sparse subsequence, combinations across moving indices and determinants have separate costs. No new irrationality or degree exclusion follows.

## The real limits

The [cubic descent](descent.md) proves that
$$
         \sum_{n\ge0}(a_n(g+s\gamma)-b_n)x^n
$$
extends holomorphically to $|x|<1/|\beta|$ and so does the version with $s$ replaced by $-s$ throughout. The proof uses two rational changes of the Legendre parameter in addition to the reflected pair.

For either sign $a_n$ stays positive by (1). Write $R_n=a_n/a_{n-1}$. In this paragraph $s$ can denote either signed root. Then
$$
 R_n=10-(10+2s)/n+(3+s)/n^2+2(1-1/n)^2/R_{n-1}.
$$
Positivity gives $R_n>8$ for large $n$ directly from the first three terms. Applying this bound to $R_{n-1}$ gives $R_n<12$ eventually. On this interval the right side has derivative in the previous ratio bounded in absolute value by $1/32$. Since $\alpha=5+3\sqrt3$ uses the positive root throughout, substituting
$$
 R_n=\alpha+d_s/n+O(n^{-2}),\qquad
 d_s=\frac{-10-2s-4/\alpha}{1+2/\alpha^2}
$$
gives a residual $O(n^{-2})$. Summing the geometric propagation of the residual proves the stated expansion. Hence $\log a_n=n\log\alpha+O(\log n)$ and, for positive $s$,
$$
 a_n/\bar a_n\sim C n^{-2/3}\quad(C>0)
$$
because $(d_s-d_{-s})/\alpha=-4s/(\alpha+2/\alpha)=-2/3$. The holomorphic series now gives the claimed limits.

Put $z_n=b_n/a_n$. The determinant of consecutive pairs in (1) gives
$$
 z_n-z_{n-1}=\frac{(-2)^{n-1}b_1}{n^2a_na_{n-1}} .                   \tag{3}
$$
The ratio of consecutive increments tends to $-2/\alpha^2$ in each real embedding. Thus the error is asymptotic to the next increment divided by $1+2/\alpha^2$, by geometric domination. The error in $\bar z_n$ is smaller than that in $z_n$ by a factor $O(n^{-4/3})$. As
$$
 x_n=\tfrac12(1+r/s)z_n+\tfrac12(1-r/s)\bar z_n,
$$
the dominant coefficient never vanishes for rational $r$. This proves the exact real exponent and, for any fixed integer $j\ge1$,
$$
                  |x_{n+j}-x_n|=\exp(-Tn+o(n)).                      \tag{4}
$$
Multiplying each embedding error by its $a_n$ shows that the second raw linear form in the two embeddings is smaller by a factor $O(n^{-2/3})$. Both rational components therefore have the raw rate claimed above.
