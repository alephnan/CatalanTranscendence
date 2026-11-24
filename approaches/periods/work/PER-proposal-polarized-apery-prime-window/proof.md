# A prime window for unequal-index Apéry polarizations

Let $G=L(2,\chi_{-4})$, where $\chi_{-4}$ vanishes on even integers and is $1,-1$ on $1,3\bmod 4$. Use Zudilin's rational solutions $u,v$ for this conductor-four value. For a fixed real $0<\theta<1$ put $m(n)=\lfloor\theta n\rfloor$. Given $P(X)=a+bX+cX^2\in\mathbb Q[X]$ with $c\ne0$, put $d=b/2$ and form the rational coefficients
$$
 B_n=a u_nu_{m(n)}+d(u_nv_{m(n)}+v_nu_{m(n)})+c v_nv_{m(n)}.
 \tag{1}
$$
These are the symmetric bilinear evaluations of $P$, not products of $P$ at two arguments. Below $\nu_p(p)=1$, $\nu_p(0)=+\infty$; $\mathcal O=\mathbb Z_{(p)}$ consists of rationals with denominator prime to $p$.

**Prime-window theorem.** Let $n_0=(p+1)/2$. For every sufficiently large prime $p$ there is an integer $j$, with $n_0+j<p$, for which
$$
 \nu_p(B_{n_0+j})=-2,\qquad
 0\le j\le
 \begin{cases}
    \lceil1/\theta\rceil & \text{if }\theta\in\mathbb Q,\\
    \lceil2/\theta\rceil & \text{for any real }\theta.
 \end{cases} \tag{2}
$$
For rational $\theta$ only two positions need testing: $n_0$ and the first position at which the short index rises from $m(n_0)$ to $m(n_0)+1$. For a real slope, three consecutive values of the short index suffice. The witnesses may depend on $p$ and $P$. The proof makes no assumption about $P(G)$.

## 1. Fixed offsets of the long solution

We include the arithmetic argument to specify exactly which facts from [the Apéry-square package](../PER-proposal-alephnan-20261123-apery-square/README.md) are needed. In [Zudilin, math/0201024v3, (2)–(4)](https://arxiv.org/pdf/math/0201024v3), $(u_0,u_1)=(1,7/4)$, $(v_0,v_1)=(0,13/8)$, and $w=u,v$ satisfies, for $k\ge1$,
$$
 w_{k+1}=\alpha(k)w_k+\beta(k)w_{k-1},\qquad
 \alpha(x)=q(x)/\Delta(x),\quad
 \beta(x)= (2x-1)^2(2x)^2 h(x+1)/\Delta(x),
$$
where $h(x)=20x^2-8x+1$, $\Delta(x)=(2x+1)^2(2x+2)^2h(x)$ and $q(x)=3520x^6+5632x^5+2064x^4-384x^3-156x^2+16x+7$.
Writing $D_l=\operatorname{lcm}(1,\ldots,l)$, with $D_l=1$ for $l\le0$, [Zudilin, math/0210423v1, §1, Theorem 1 (3)](https://arxiv.org/pdf/math/0210423v1) gives, at each odd prime, $u_k\in\mathcal O$ and $D_{2k-1}^2 v_k\in\mathcal O$. The powers of two in the source play no role.

The oriented determinant $W_k=u_kv_{k+1}-u_{k+1}v_k$ starts at $13/8$ and satisfies $W_k=-\beta(k)W_{k-1}$. Substitution gives
$$
 W_k=\frac{(-1)^kh(k+1)}{8(2k+1)^2(k+1)^2}.
 \tag{3}
$$
At $k=n_0-1$, $p^2W_k\equiv(-1)^k\pmod p$, because $k+1\equiv1/2$ and $h(1/2)=2$. At this $k$, $v_k$ is integral; $p^2 v_{n_0}$ is integral by the same source bound. The determinant identity proves that $u_k$ is a unit and
$\gamma_p=p^2 v_{n_0}\bmod p=(-1)^k/u_k\ne0$.

For any fixed integer $J\ge0$, put $t_{-1}=0$, $t_0=1$ and
$$
 t_{i+1}=\alpha(i+1/2)t_i+\beta(i+1/2)t_{i-1}\qquad(i\ge0).
$$
Every $t_i$ for $i\ge0$ is a positive rational: $h(x)=20(x-1/5)^2+1/5>0$ and $q(x)>0$ for $x\ge1/2$ (in particular $2064x^2-384x-156>0$ there); $\beta(x)\ge0$. Since $n_0+i\equiv i+1/2\pmod p$, reduction of the recurrence, starting at $p^2v_{n_0-1}\equiv0$, yields
$$
 p^2 v_{n_0+i}\equiv\gamma_p t_i\ne0\pmod p
 \qquad(0\le i\le J). \tag{4}
$$
Only finitely many primes are excluded: $2$ and those dividing numerators or denominators of the nonzero $\Delta(i+1/2)$ used in the transfer or the $t_i$ in the window. This proves exact valuation $-2$ at **each** allowed offset, not just a denominator bound. These are the $k=1$ cases of [the prime-power argument (6)](../PER-proposal-alephnan-20261123-apery-square/denominators.md) and [half-index transfer (8)](../PER-proposal-alephnan-20261123-apery-square/shifts.md).

## 2. Which short rows are independent?

Set $m_0=\lfloor\theta n_0\rfloor$. A step of $n$ changes $m(n)$ by zero or one. For $k=1,2$ define $j_k$ to be the first offset reaching $m_0+k$; set $j_0=0$. Since $\theta\lceil k/\theta\rceil\ge k$, one has $j_k\le\lceil k/\theta\rceil$. For fixed $\theta<1$ and large $p$, $2(m_0+2)-1<p$: all three short pairs lie in $\mathcal O^2$, and the denominators in (3) for $k=m_0,m_0+1$ are units. All the long indices used here are below $p$ as well.

**Rational slope: the first two rows suffice.** Write $\theta=s/t$ in lowest terms, $0<s<t$. Define $r$ as the least nonnegative residue of $s(p+1)$ modulo $2t$. The identity $2tm_0=s(p+1)-r$ gives
$$
 m_0\equiv\rho_r=(s-r)/(2t)\pmod p\qquad(p\nmid 2t).
$$
The finitely many rational numbers $h(\rho_r+1)$ are all positive, in particular nonzero. Outside a finite set of primes their reductions are nonzero. Thus (3) gives $W_{m_0}\in\mathcal O^\times$. This rules out a singular pair uniformly as $p$ varies despite the growing short index.

**Any real slope: one of the two adjacent pairs works.** No control over $m_0\bmod p$ is needed. For $p>13$, $h(y)$ and $h(y+1)$ cannot both vanish modulo $p$: their difference is $4(10y+3)$, and $h(-3/10)=26/5$. Apply this with $y=m_0+1$ in (3). At least one of $W_{m_0},W_{m_0+1}$ is a unit. The third row is genuinely useful at exceptional primes for the first pair: at $\theta=2/3$, $p=233$, $m_0=78$, the first determinant vanishes modulo $233$ while the next one does not.

## 3. The local two-row test, including first-index cancellation

Write $A_i=a u_i+d v_i$ and $L_i=d u_i+c v_i$. Then $B_n=u_n A_{m(n)}+v_n L_{m(n)}$. Take $p$ with $a,d,c\in\mathcal O$ and either of the unit-determinant pairs of §2; write it as $i,i+1$ and its long positions as $N,N'$. The first term $u_n A_{m(n)}$ is integral at these positions. By (4),
$$
 B_N\in\mathcal O\ \Longleftrightarrow\ L_i\in p^2\mathcal O,
 \qquad
 B_{N'}\in\mathcal O\ \Longleftrightarrow\ L_{i+1}\in p^2\mathcal O.
$$
But $(L_i,L_{i+1})^{\rm T}$ equals
$$
 \begin{pmatrix}u_i&v_i\\u_{i+1}&v_{i+1}\end{pmatrix}
 \binom{d}{c}.
$$
The determinant is $W_i$, a unit, so the matrix is invertible **over $\mathcal O$**, not just over $\mathbb Q$. Hence both polarized values can be integral exactly when $d,c\in p^2\mathcal O$. More sharply, if $e=\min(\nu_p(d),\nu_p(c))=0$ or $1$, at least one $L$ has valuation exactly $e$ and both have valuation at least $e$. Because $e-2<0$, addition of $u_nA_{m(n)}$ cannot cancel the term of valuation $e-2$ at that position. Thus
$$
 \min(\nu_p(B_N),\nu_p(B_{N'}))=e-2\qquad(e=0,1). \tag{5}
$$
For any fixed rational quadratic $c\ne0$, $e=0$ outside finitely many primes. This proves (2). In particular, for rational $\theta$, even if the first congruence $b u_{m_0}+2c v_{m_0}\equiv0\pmod{p^2}$ holds, the next specified position has valuation $-2$. We have **not** proved that the first congruence alone fails infinitely often for every fixed $b/c$.

## 4. The CDT obstruction and its denominator cost

[Calegari–Dimitrov–Tang, arXiv:2408.15403v2, Theorem 2.8.4](https://arxiv.org/pdf/2408.15403v2) assumes $D_n D_{\lfloor n/2\rfloor} f_n\in\mathbb Z$ at all indices, as well as slit-plane holomorphy and the stated meromorphic continuation. Both lcms are $p$-units at our witness $n<p$. The arithmetic hypothesis fails for (1), with or without a polynomial relation at $G$. It is not a conclusion about all arithmetic holonomy bounds.

The conclusion survives multiplication **coefficient by coefficient** by $q^nH(n)$, for any fixed $q\in\mathbb Q^\times$, $0\ne H\in\mathbb Q(x)$ (assign any fixed rational values at finitely many undefined indices). Choose a fixed $K\ge0$ beyond all nonnegative half-integer zeros and poles of $H$, so that $H(1/2+j)$ is finite and nonzero for $j\ge K$. Start the real-slope three-row argument at $n_0+K$, with $m_0$ replaced by $\lfloor\theta(n_0+K)\rfloor$. Equations (3) and (4) still apply up through $J=K+\lceil2/\theta\rceil$. For the finitely many $K\le j\le J$, $H(n_0+j)$ has the same nonzero reduction as $H(1/2+j)$ after excluding finitely many more primes (use a fixed numerator/denominator representation). Also $q$ is a unit. Thus some $n_0+j<p$ still has valuation $-2$.

In fact let $M_N$ be the least common **odd** denominator of $D_nD_{\lfloor n/2\rfloor} q^nH(n)B_n$ for $0\le n\le N$, assigning denominator $1$ to zero. For every sufficiently large prime $p\le 2(N-J)-1$, its witness occurs through $N$ and contributes $p^2\mid M_N$. With natural logarithms,
$$
 \liminf_{N\to\infty}\frac{\log M_N}{N}\ \ge\ 4 .
 \tag{6}
$$
Indeed, the prime number theorem gives $\sum_{p\le x}\log p=x+o(x)$ (equivalently, $\log D_{\lfloor x\rfloor}=x+o(x)$; prime powers of exponent at least two add $O(\sqrt{x}\log x)$). The lcm form is recalled in [Zudilin v3, introduction](https://arxiv.org/pdf/math/0201024v3). This lower bound does not claim an exact rate or an exact prefix denominator; it uses primes, not higher prime powers.

## 5. What the real growth says, separately

Put $r_k=Gu_k-v_k$ and $\lambda=((1+\sqrt5)/2)^5$. The limits $|r_k|^{1/k}\to\lambda^{-1}$ and $u_k^{1/k}\to\lambda$ for these same solutions are recorded in [Zudilin, math/0210423v1, §1, following (1)](https://arxiv.org/pdf/math/0210423v1). No leading constant or integral normalization is required. Direct substitution gives, with $m=m(n)$,
$$
 B_n=P(G)u_nu_m-\tfrac12P'(G)(u_n r_m+u_m r_n)+c r_n r_m.
$$
Since $m/n\to\theta$, the absolute $n$th-root limits of the four products in that order are $\lambda^{1+\theta},\lambda^{1-\theta},\lambda^{-1+\theta},\lambda^{-1-\theta}$. They are strictly decreasing for $0<\theta<1$. Terms of smaller exponential rate cannot cancel a nonzero leading coefficient: the ratio of each such term to the leading one tends to zero exponentially. By Cauchy–Hadamard the radius of $\sum B_n z^n$ is therefore
$$
 \begin{cases}
  \lambda^{-(1+\theta)},&P(G)\ne0,\\
  \lambda^{-(1-\theta)},&P(G)=0,\ P'(G)\ne0,\\
  \lambda^{1+\theta},&P(G)=P'(G)=0 .
 \end{cases} \tag{7}
$$
The last is the double-root case, impossible for an irreducible quadratic in characteristic zero. A hypothetical quadratic relation with a simple root would increase the radius, but it would still be **less than one**. Arithmetic obstruction (2) is unconditional. Formula (7) is a classification, not a determination of the radius for an unknown relation. The endpoints $\theta=0,1$ are excluded: among other things, the separation of exponential rates used above breaks there.

**Exact algebraic comparison, not a statement about $G$.** Set $\mu=-1/\lambda$, $T_k=\lambda^k+\mu^k\in\mathbb Z$, $U_k=T_k/(k+1)$ and $V_k=T_{k+1}/(k+1)$. For $P_*(X)=X^2-11X-1$, the limit $\lambda$ is a known simple root. For $n\ge m$ its polarized expression $B^*_{n,m}$ satisfies
$$
 2(n+1)(m+1)B^*_{n,m}=-125(-1)^m T_{n-m}.
$$
To see this, polarize $(X-\lambda)(X-\mu)$: $V_k-\lambda U_k=(\mu-\lambda)\mu^k/(k+1)$, and conversely for $\mu$. Now use $\lambda\mu=-1$ and $(\lambda-\mu)^2=125$. This realizes the simple-root growth rate in (7) with a genuinely quadratic limit and verifies which index controls the sign in this model.
