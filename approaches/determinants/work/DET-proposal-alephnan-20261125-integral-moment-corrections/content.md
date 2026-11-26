# Prescribing primitive content without losing the positive moment model

**Theorem 5.** Fix an integer $r\ge2$ and reals $2\le\tau_1\le\cdots\le\tau_r$. There are unbounded positive integers $S$, positive integer polynomials in the sense of nonnegative values $h_1,\dots,h_r\in\mathbb Z[t]$, and a single fixed positive definite integer matrix $B$, for which the following hold. Each $h_i$ has degree $O_{r,\tau}(\log S)$, uniformly bounded supremum on $[0,1]$, and positive odd exterior value $A_i=h_i(-1)\asymp_{r} S^{\tau_i}$. Its moment form $L_X(h_i)=A_iX+b_i$ is integral. Put
$$
 J=\det(\operatorname{diag}(A_iX+b_i)+B),\quad c=\operatorname{content}(J)>0,
 \quad P=J/c,\quad q=\operatorname{lc}(P).
$$
Then $S^{r-1}\mid c$. The primitive $P$ is irreducible of degree $r$, with $r$ simple real roots strictly below the real Catalan constant. Their distances in decreasing order satisfy $\delta_i\asymp_r S^{-\tau_i}$, and, with $T=\sum_i\tau_i$,
$$
  q\ll_r S^{T-r+1},\qquad 0<P(G)\ll_r S^{-(r-1)}
  \ll_{r,\tau} H(P)^{-(r-1)/(T-r+1)}.                                  \tag{2}
$$
The coefficient height $H(P)$ is the largest absolute coefficient of the primitive polynomial. Since all roots stay in a bounded interval, $q\le H(P)\ll_r q$. The correction allows every specified exponent and the strict saving in (2) on the same polynomials. The bound is compatible with a quadratic value of the target. The choice of slopes below uses only the irrationality of $G$.

**A rotation estimate.** For a convergent $p/N$ of an irrational $x$, take any real phase $y$. Each of the $N$ equally spaced grid points modulo one occurs among the $kp/N$, $0\le k<N$. Their circular distances to $kx$ are $<1/N$, since $|x-p/N|<N^{-2}$. Consequently every arc of length $4/N$ contains some $y+kx\bmod1$. This applies after any integer starting index by changing $y$. Only the denominator, error bound and coprimality of a continued-fraction convergent are used. [Waldschmidt, *Continued fractions*, §§1–2](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ContinuedFractionsOujda2015.pdf)

**Choosing the arithmetic conditions.** Take the smallest prime $\ell>\max(r,3)$, choose distinct $a_i\in\mathbb F_\ell$, and a monic irreducible $I\in\mathbb F_\ell[X]$ of degree $r$. Such a polynomial is obtained, for example, from an element of degree $r$ in the finite field $\mathbb F_{\ell^r}$. Set
$$
 w_i=\frac{I(a_i)}{\prod_{k\ne i}(a_i-a_k)}\ne0.
$$
Take $K=1$ and $B=K I_r+\boldsymbol1\boldsymbol1^{\mathsf T}$. For arbitrarily large convergent denominators $N$ of $G$, choose $S\equiv1\bmod 2\ell$ with $N\le S<N+2\ell$. We require integers $u_i,v_i$ such that
$$
 A_i=S u_i,\qquad b_i=-K-Sv_i,\qquad
 u_i\equiv w_i^{-1},\quad v_i\equiv a_i w_i^{-1}\pmod\ell,
 \qquad u_i\equiv1,\ v_i\equiv K\pmod2.                                \tag{3}
$$
These conditions leave one residue apiece for $u_i,v_i$ modulo $M=2\ell$. For each $i$ choose $u_i$ in its class in the interval $[S^{\tau_i-1},S^{\tau_i-1}+M(N+1)]$. Its first $N$ possibilities have the form $u_i=u_0+Mk$. Taking $v_i$ in its fixed class, the attainable residues of $(u_iG-v_i)/M$ modulo one are a translate of the $N$ rotations of $G$. The rotation estimate therefore gives choices satisfying
$$
       C_0+1 < S(u_iG-v_i)-K < C_0+1+10M,                             \tag{4}
$$
for all sufficiently large $N$. Indeed after division by $SM$ the desired interval has length $10/S>4/N$, and lifting from the circle chooses the required integer $v_i$. Here $C_0$ is from [Lemma 3](correction.md). Consequently $A_i\asymp_r S^{\tau_i}$, and that lemma produces a positive bounded $h_i$ of degree $O(\log A_i)$ realizing (3) exactly. It retains the coefficientwise integrality of every divided moment. The unbounded convergents use the irrationality of the actual real $G$, established by OpenAI for its defining series. [Pinned irrationality theorem](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/Catalan/Results/Conclusions.lean)

**Content, irreducibility and size.** Because $A_iX+b_i+K=S(u_iX-v_i)$, expansion of a diagonal matrix plus the all-ones matrix gives
$$
 J=S^{r-1}\left(S\prod_i(u_iX-v_i)+\sum_i\prod_{k\ne i}(u_kX-v_k)\right).       \tag{5}
$$
It proves the asserted content divisibility in $\mathbb Z[X]$. The leading coefficient $\prod_i A_i$ is a unit modulo $\ell$, so its content is a unit there too. By (3), the monic reduction of $J$ at $\ell$ is
$$
 \prod_i(X-a_i)+\sum_i w_i\prod_{k\ne i}(X-a_k)=I(X).
$$
The difference has degree at most $r-1$ and vanishes at all $r$ distinct $a_i$. This yields irreducibility over $\mathbb Q$ and separability. The real matrix at $G$ is bounded above and below by fixed positive multiples of the identity by (4). After conjugating by $\operatorname{diag}(A_i^{-1/2})$, min–max bounds the positive root distances between the corresponding multiples of the ordered reciprocals of the $A_i$. Equal exponents may permute without changing their stated bounds. Finally $J(G)\asymp_r1$, $q=\prod A_i/c$, and (5) gives (2). The heights are unbounded since all the roots converge to $G$ and the nonzero values $P(G)\to0$. ∎

**What this saves.** In any bounded positive pencil with $A_i\asymp S^{\tau_i}$ and eigenvalues of its value at $G$ in a fixed positive compact interval, the exact-degree-$d$ resultant score is comparable to $(\prod_i A_i)^{d-1}/c^d$. Thus strict decay for degree two requires $c/(\prod_i A_i)^{1/2}\to\infty$. The guaranteed $S^{r-1}$ falls short even for $\tau_i=2$. The construction realizes a growing certified part of the content for an actual irreducible family and leaves any further unbounded improvement to its remaining gcd.

**Proposition 6 (the extra content on balanced schedules).** For the actual integers in (3) put $\Delta_{ij}=u_jv_i-v_ju_i$, $i\ne j$. Their reductions at the auxiliary prime $\ell$ are nonzero since the $a_i$ are distinct and every $u_i$ is a unit. If $g=c/S^{r-1}$, then
$$
 g\mid\gcd(u_1,\ldots,u_r)\prod_{j<k}|\Delta_{jk}|,
 \qquad \gcd(u_1,\ldots,u_r)\mid|\Delta_{12}|.                        \tag{6}
$$
Indeed homogenize the polynomial in parentheses in (5) to binary degree $r$. Its value on $(v_i,u_i)$ is $u_i\prod_{j\ne i}\Delta_{ij}$. All these integers are divisible by $g$. Multiplying the complement factors shows $g$ divides each $u_i\prod_{j<k}|\Delta_{jk}|$, giving (6). The other divisibility is immediate. In general $|\Delta_{ij}|\ll_r S^{\max(\tau_i,\tau_j)-2}$ by (4). If every $\tau_i=2$, all nonzero cross determinants are bounded. Thus
$$
 c\asymp_r S^{r-1},\qquad q\asymp_r S^{r+1},\qquad
 P(G)\asymp_r S^{-(r-1)}\asymp_r H(P)^{-(r-1)/(r+1)} .               \tag{7}
$$
This gives the sharp achieved exponent at these balanced indices and shows $qP(G)\asymp_r S^2$ there. A more widely spaced profile changes the cross-determinant bounds in (6).
