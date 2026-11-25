# Recognizing the central germ from one dyadic Taylor value

Fix embeddings of a number field $K$ into $\mathbb C$ and $\mathbb C_2$. Let $g(u)\in K[[u]]$ and define
$$
 z g\!\left(\frac{-2z^2}{1-z^2}\right)=\sum_{n\ {\rm odd},\,n\ge1}a_nz^n,
 \qquad b_n=n^2a_n,\qquad A(k)=a_{2k+1}.
$$
No differential equation is assumed. Write $c_j=[u^j]g(u)$ and $\Delta A(k)=A(k+1)-A(k)$. Substitution of $w=z^2=-u/(2-u)$ gives $g(u)=\sum_{k\ge0}A(k)w^k$. The binomial expansion gives $c_0=A(0)$ and
$$
  c_j=(-1)^j2^{-j}\Delta^{j-1}A(1),\qquad j\ge1.                            \tag{1}
$$

**One dyadic value.** The Taylor series of $g$ converges at $u=2$ if and only if $\Delta^jA(1)\to0$ dyadically. In that case the continuous function on $\mathbb Z_2$
$$
 B(k)=(2k+1)^2\sum_{j\ge0}\Delta^j A(1)\binom{k-1}{j}                       \tag{2}
$$
interpolates $b_{2k+1}$ for all integers $k\ge1$. The binomial polynomials have dyadic norm at most one on $\mathbb Z_2$ by continuity and their integral values at nonnegative integers. The sum therefore converges uniformly. Finite Newton interpolation at each positive integer proves the agreement. At $k=0$ the discrepancy is determined exactly:
$$
 b_1-B(0)=c_0-\sum_{j\ge0}(-1)^j\Delta^jA(1)=g_2(2).                       \tag{3}
$$

**Sparse distribution.** Fix any odd integer $m>1$. Suppose $g_2(2)$ exists and the normalized coefficient differences $b_{m\ell}-b_\ell$ tend to zero dyadically as the odd rational primes $\ell$ tend to infinity. Then the periodic representation (2) of [the central calculation](central.md) holds with $C=g_2(2)$ and period dividing $2^{v_2(m^2-1)}$, enlarged to accommodate the parity if necessary. In particular all the tangent recognition results there apply. These hypotheses only sample prime indices. Exact equality at all sufficiently large odd indices implies the sparse condition.

Indeed $\widehat b(n)=B((n-1)/2)$ is continuous on $\mathbb Z_2^\times$. Odd primes of arbitrarily large ordinary size occur in every odd class modulo every power of two by Dirichlet's theorem. Thus $\widehat b(mn)=\widehat b(n)$ on all odd dyadic units. The powers of $m^2$ are dense in $1+2^s\mathbb Z_2$ with $s=v_2(m^2-1)\ge3$. To see this, $v_2((m^2)^{2^j}-1)=s+j$ by repeated squaring. Their images therefore fill this subgroup modulo every $2^k$. Continuity forces $\widehat b$ to be constant on its cosets. Each periodic coefficient agrees with an actual $b_n\in K$ at some integer $n\ge3$. Equations (2)–(3) now yield exactly the asserted representation. [Dirichlet's theorem, Sutherland, Theorem 18.1](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_full_lec.pdf)

For $m=5$ this implies a characterization of the actual Catalan value. If the real weighted tangent is finite, then
$$
       g=g_2(2)+\big(g(0)-g_2(2)\big)f .
$$
Indeed [the quintic calculation](central.md) eliminates the other residue character by its divergent harmonic derivative. The assumptions $g(0)=1$, $g_2(2)=0$ consequently force $g(1)=G$ and equality of all coefficients. The actual germ has $f_2(2)=0$ by its binomial expansion. The examples [at radius one half](central.md) have a zero center and all the prescribed real data but cannot converge dyadically at $2$. Choose their exceptional prime different from $5$ to retain exact quintic distribution.

## Infinite exact comparisons at radius greater than one

If the dyadic radius of $g$ at zero exceeds one, an arbitrary infinite set of distinct odd indices suffices, provided the comparison is exact. More precisely, if
$$
                b_{mn}=b_n
$$
holds at infinitely many odd positive integers $n$ for one fixed odd integer $m>1$, then $g=C+Lf$ with $C,L\in K$, $C=g_2(2)$ and $L=g(0)-C$. Conversely every such germ has equality at all odd $n\ge3$. The assertion has no complex continuation hypothesis.

Take $1<R<\min(\rho_2(g),2)$. The Gauss norm of $\binom{k-1}{j}$ on the closed disk of radius $R$ is at most $R^j2^j$, by $v_2(j!)\le j$ and the factorization into $j$ linear terms. From (1), $|\Delta^j A(1)|_2=2^{-j-1}|c_{j+1}|_2$; hence the terms in (2) tend to zero in Gauss norm. This gives a single convergent power series $B(k)$ on the closed dyadic unit disk, not just a continuous function on its integral points. Consider
$$
          E_m(k)=B(mk+(m-1)/2)-B(k).
$$
This is also a single convergent power series on the closed unit disk. Its infinitely many zeros make it identically zero by Strassmann's theorem. Then $B((m^j-1)/2)=B(0)$ for all $j\ge0$. These arguments are distinct integral points. A second application of the theorem forces $B$ to be constant. Equations (2)–(3) identify the germ. For completeness, Strassmann's bound says a nonzero restricted power series has at most $N$ distinct integral zeros, where $N$ is the largest index attaining its largest coefficient norm. Dividing by $k-\alpha$ at a zero $|\alpha|_2\le1$ yields restricted quotient coefficients $d_j=\sum_{t\ge0}c_{j+1+t}\alpha^t$. Their last norm maximum is at $N-1$ by the ultrametric inequality. Iteration proves the bound, with the $N=0$ case having no zero.

## Consequence for the ordinary polynomial lift of every degree

For any $P\in K[X]$ of exact degree $d\ge2$, apply the preceding proof to $g=P(f)$. Its dyadic Taylor radius is at least two and it cannot equal $C+Lf$, since the nonconstant formal series $f$ has infinite image as an analytic germ. Thus **only finitely many odd $n$** satisfy $b_{mn}=b_n$ for each fixed odd $m>1$. The real evaluation of this lift is $P(G)$, including if it were zero. The result applies to arbitrary coefficient sizes.

For $g=f^d$ and $m=3$, the number of such indices is at most
$$
                        3(d-1)+2v_2(d-1).                                     \tag{4}
$$
Here $C=0$, $b_1=1$ and $b_3=d$ by the first two coefficients of $D(z)/z$. Thus $|E_3(0)|_2=2^{-v_2(d-1)}$. At $R=\sqrt2$ the true binomial expansion [in PR 55, (2)](https://github.com/alephnan/CatalanTranscendence/blob/c522c75a030044e72f0db776f30f9023692465c7/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/dyadic-endpoint.md) has $\|f\|_R\le2R$. Indeed $\|u(2-u)\|_R=2$, and its $j$th binomial coefficient after the outer factor $(2-u)/2$ has absolute value $2^{-2j+s_2(j)}$, with $s_2(j)\le j$. Hence $\|g\|_R\le(2R)^d$. The proof of (2) gives $\|B\|_R\le\|g\|_R/(2R)$, since $\|(2k+1)^2\|_R=1$. Composition with $3k+1$ preserves the bound and $\|E_3\|_R\le(2R)^{d-1}$. A coefficient of index $j$ with norm at least $|E_3(0)|_2$ must have $R^j\le(2R)^{d-1}2^{v_2(d-1)}$. Strassmann now gives (4). This counts indices and imposes no upper bound on their individual integer sizes.

For a quadratic $P=aX^2+bX+c$, $a\ne0$, over $\mathbb Q$, one can say more. For every odd $n\ge3$ and odd $m\equiv3\bmod4$,
$$
                v_2(b_{mn}-b_n)=v_2(a).                                       \tag{5}
$$
Indeed $[z^{2k+1}]z(D(z)/z)^2$ is a sum of $k+1$ reciprocals of odd squares. Its parity is $k+1\bmod2$, and multiplication by $(2k+1)^2$ preserves that parity. Multiplying an odd index by $m$ interchanges the two odd classes modulo $4$, so its quadratic coefficient difference is an odd dyadic integer. The affine terms contribute zero at these indices. At $n=1$ the discrepancy from $c$ must be kept separately.
