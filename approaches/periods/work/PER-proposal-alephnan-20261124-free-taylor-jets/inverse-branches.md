# The adelic bounds at the inverse images of a quadratic value

Fix a quadratic number $\alpha$, its two conjugates, an integer $s\ge1$, and a real $\lambda>1$. Write $M=\lfloor\lambda n\rfloor$, $y=u-1$, $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$ and $f(u)=F(u/(2-u))$. The point $u=1$ is the real Catalan specialization. At odd primes the analytic inverse images of each conjugate $\beta$ inside $|u|_p<1$ give necessary inequalities on a form $P\in\mathbb Z[y,X]$ of bidegree at most $(n,s)$ with $P(u-1,f(u))=O(u^M)$. They are
$$
 |P(\xi-1,\beta)|_p\le (|\xi|_p/R)^M\,\|f\|_R^s
 \qquad(f(\xi)=\beta,\ |\xi|_p<R<1).                                      \tag{1}
$$
Here $\|\sum a_i u^i\|_R=\max_i |a_i|_pR^i$. On the outer disk $\|u-1\|_R=1$ and $\|f\|_R\ge1$. Removing $u^M$ from the matched series and restricting the disk gives (1).

**Theorem.** For every $\epsilon>0$ and every sufficiently large $n$, there is a nonzero $Q\in\mathbb Z[y]$ of degree at most $n$, with $Q(0)\ne0$ and
$$
 \log H(Q)\le \left[\left(\frac4s+\frac2{s^2}\right)\lambda^2+\epsilon\right]n,
$$
such that $|Q(\xi-1)|_p$ satisfies (1) simultaneously for both conjugates, every odd prime, every inverse image in the open unit disk, and every indicated $R$. The height uses the coefficients in $y$. At $(s,\lambda)=(65,19/12)$ its exponential rate is at most $47291/304200<0.155461$, below the quadratic height allowance $0.7$. Thus these disk bounds and the centered height alone permit a nonzero endpoint. The univariate witness has Taylor order at most $n<M$. The original exact matching condition contains information beyond (1).

## 1. Local inverse images and the outer radius

The coefficients of $F$ have $p$-adic valuations bounded below by $-2\log_p(2j+1)$, so $F$ is analytic on the open unit disk. At odd $p$, the mutually inverse maps $z=u/(2-u)$ and $u=2z/(1+z)$ carry each disk of radius $R<1$ to itself and preserve absolute values. Their power series have integral coefficients and unit linear terms, giving $\|f\|_R=\|F\|_R$ by substitution both ways.

First take a good prime, meaning $|1-\beta|_p=1$ for both conjugates. For $a\ge1$ put
$$
 h_0=0,\qquad h_a=(p^a-1)/2,\qquad N_a=h_a-h_{a-1}=p^{a-1}(p-1)/2 .
$$
The lower Newton polygon of $F-\beta$ has vertices $(h_a,-2a)$ for $a\ge0$. At $h_a$ the denominator is $p^{2a}$, and between $h_{a-1}$ and $h_a$ the valuation is at least $-2(a-1)$. The slopes $-2/N_a$ increase strictly. On the circle $|u|_p=r_a=p^{-2/N_a}$ there are exactly $N_a$ zeros counted with multiplicity. These circles exhaust the inverse images in the open disk. On the first circle, writing $u=\pi t$ for $\pi^{N_1}=p^2$, reduction of $f(\pi t)-\beta$ gives $1-\overline\beta+(-1/2)^{N_1}t^{N_1}$ in the residue field. Its roots are simple since $p\nmid N_1$. Higher circles only need the count with multiplicities. [W. Cherry, *Lectures on Non-Archimedean Function Theory*, Theorems 2.4.3–2.4.4](https://arxiv.org/pdf/0909.4509)

For each circle let $E_{p,a}(U)$ be the product of $U-\xi$ over all its inverse images for **both** conjugates, with multiplicity. On any slightly larger closed disk still inside the next circle, Weierstrass preparation over a finite local extension containing a radius parameter makes all these zeros algebraic over $\mathbb Q_p$. The multiset is stable under the absolute Galois group, including at split primes, since the two targets form a conjugacy-stable pair and the radius is fixed. Every root has $|\xi|_p<1$. Hence $E_{p,a}$ is monic in $\mathbb Z_p[U]$, has degree $2N_a$, and reduces to $U^{2N_a}$ modulo $p$. In particular $E_{p,a}(1)$ is a unit. For the first circle the valuation $2/N_1$ requires a ramification index divisible by $N_1/\gcd(2,N_1)$. These inverse points cannot be one global point of bounded degree as $p$ varies. The construction uses only the local inverse equations. [K. Kedlaya, *Tate algebras*, Theorem 3(b)](https://kskedlaya.org/18.727/tate-algebras.pdf)

Write $R=p^{-w}$ with $0<w<2/N_a$. The $h_a$ coefficient of $F$ gives $\|f\|_R\ge p^{2a}R^{h_a}$. Consequently the negative base-$p$ logarithm of the right-hand side in (1) is at most
$$
 2M/N_a-2as+w(sh_a-M)
 \ \le\ \max(0,2M/N_a-2as).                                               \tag{2}
$$
To check the second inequality evaluate the affine expression at its two endpoints. At $w=2/N_a$ its value is $2s(h_a/N_a-a)\le0$, since $h_a/N_a=1+1/p+\cdots+1/p^{a-1}\le a$. Thus an integral $Q$ already satisfies (1) on an inactive circle with $aN_a\ge M/s$.

## 2. Simultaneous local conditions and centered height

On each active circle impose the stronger congruence that the remainder of $Q(U-1)$ modulo $E_{p,a}(U)$ vanish coefficientwise modulo $p^{k_a}$, where $k_a=\lceil 2M/N_a-2as\rceil$. Monicity defines the remainder over $\mathbb Z_p$, and the congruence makes $|Q(\xi-1)|_p\le p^{-k_a}$ at every root. The map from integral coefficient vectors to these residues has image of size at most $p^{2N_a k_a}$. This counts all the conjugate branches together and requires no independence across circles.

For $a=1$ write $\ell=(p-1)/2$ and $A=M/s$. Since $\lceil x\rceil\le x+1$, the logarithm of the joint image size from the first circles is at most
$$
 \sum_{\ell<A}\bigl(4M-(4s-2)\ell\bigr)\log p
 \le (4/s+2/s^2)M^2+o(n^2).
$$
Indeed $\sum_{\ell<A}\log p=2A+o(A)$ and $\sum_{\ell<A}\ell\log p=A^2+o(A^2)$ by the prime number theorem and partial summation. For $a\ge2$, activity gives $p^a\le3N_a<3M/(as)$ since $p\ge3$. Each active pair costs at most $(4M+2N_a)\log p$. Here $p=O(\sqrt n)$ and each $p$ has $O(\log n/\log p)$ possible exponents. The total is $O_{s,\lambda}(n^{3/2}\log n)=o(n^2)$. [NIST DLMF, §27.12, prime number theorem](https://dlmf.nist.gov/27.12)

Only finitely many odd primes are exceptional, since $1-\alpha$ is a fixed nonzero algebraic number. At each, the constant Newton ordinate changes by a fixed amount for either target. All the old tangent lines to segments with sufficiently large $a$ still lie below this ordinate at the origin, since their intercepts are $-2a+2h_a/N_a\to-\infty$. Hence only finitely many initial circles change. On each such circle of radius $p^{-v}$, (1) imposes at most $Mv$ digits since $\|f\|_R\ge1$. Take the product of both targets' factors that exist at that radius, possibly of different degrees, and use $\lceil Mv\rceil$ digits. Each fixed modified circle has bounded degree and costs $O(n)$. The unchanged remaining circles contribute $O(n\log n)$ per exceptional prime by the preceding bound per active pair. All these exceptions can therefore be included.

Finally take the coefficient box $\{0,\ldots,H\}^{n+1}$ in the original $y$ basis with $H=\lfloor\exp(((4/s+2/s^2)\lambda^2+\epsilon)n)\rfloor$. For large $n$ it contains more vectors than the joint image size. Their nonzero difference $Q$ satisfies every imposed congruence and has $H(Q)\le H$. Divide $Q$ by its entire power of $y$. This preserves all inequalities because $|\xi-1|_p=1$ on every inverse circle, and shifts the coefficient list without increasing height. Its constant coefficient is now nonzero. The [exact arithmetic check](inverse_branches_check.py) replays the finite Newton, radius and entropy calculations with integer and rational arithmetic.
