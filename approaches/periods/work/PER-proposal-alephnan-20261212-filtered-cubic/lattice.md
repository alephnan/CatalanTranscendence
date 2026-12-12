# Arithmetic of the filtered lattice

We use [the two rows](proof.md) indexed by $n=80m$. In particular $P,Q$ below denote the two outputs in (4). For each prime normalize valuations by $\nu(p)=1$. There is one place of $K$ above two, since $3$ is not a square modulo eight. Passing from either field coordinate $z=x+s y$ to $x,y$ costs at most one in dyadic valuation by conjugation and averaging.

## Volume upper bound

By [the dyadic estimates](inputs.md#dyadic-estimates),
$$
 \nu(a_j)=-j/2+O(\log(j+2)),\qquad
 \nu(b_j-\rho_s a_j)\ge 3j/2-O(\log(j+2))
$$
for a fixed local limit $\rho_s$. The second estimate follows from (2) by summing the successive differences of $b_j/a_j$. We do not need to identify the limit for this part of the argument.

Each term of (3) comes from a shift $70m+d+e+i$ with $d\le 8m$ and $e\le2m$ and includes the factor $6^e$. Thus
$$
 \begin{aligned}
 \nu(A_i)&\ge -39m-O(\log n),\\
 \nu(B_i-\rho_s A_i)&\ge105m-O(\log n).
 \end{aligned}                                                       \tag{10}
$$
For the first bound use $-(70m+d+e+i)/2+e\ge-39m-1/2$. For the second the least index is $70m$. At every odd prime the $A_i$ are integral and $\operatorname{lcm}(1,\ldots,n+1)^2$ clears the $B_i$ by [the equation for the quotient](inputs.md#differential-equation).

Begin with just $3[P]_1-r[P]_0=0$ on $\mathbb Z^4$. The rational normal is nonzero since $A_1\ne0$. Its length is at most $e^{(A+o(1))n}$ by [the real calculation](moments.md). Clearing its denominators costs at most $2^{39m+O(\log n)}$ times a fixed factor depending on $r$. The kernel has rank three with covolume the length of the primitive integer normal. Indeed adjoining an integer vector pairing to one with that normal gives a unimodular basis, and the new height above the hyperplane is the reciprocal length.

Next $t=[P]_0\in\mathbb Z$ costs at most another $2^{39m+O(\log n)}$ in index. Once this is imposed, $P=(1+sr/3)t$ and (10) give a lower bound independent of $n$ for $\nu(Q)$ at two. The cost for $k=[Q]_0\in\mathbb Z$ is therefore at most a fixed multiple of $\operatorname{lcm}(1,\ldots,n+1)^2$. Each of these index bounds follows by mapping the rational component to $\mathbb Q/\mathbb Z$ and bounding the denominator of its image. The [prime number theorem](https://dlmf.nist.gov/25.16.E3) and $78m/n=39/40$ give the asserted log covolume bound $(D+o(1))n$.

A rank-three lattice of covolume $V$ in its span has a nonzero vector of norm at most $2V^{1/3}$. Indeed the ball of radius $V^{1/3}$ has volume greater than $V$, so two points agree modulo the lattice by integrating the overlap on a fundamental cell. This gives the short input with exponent $H$. The bounds for $P,Q$ and both signed errors now follow from [the filtered estimates](moments.md#filtered-sizes-and-determinant). It remains to rule out $t=0$.

## The needed congruence

We recall the homogeneous calculation behind [#136](https://github.com/alephnan/CatalanTranscendence/pull/136). In this paragraph only, use the notation $x,u,P,Q,t,v,D_s,\lambda_s$ of [the cubic change of variable](inputs.md). For each prime $p>3$ put $h=(p-1)/2$, $\chi=(-1)^h$. We claim
$$
          a_{jp+k}(s)\equiv a_j(\chi s)a_k(s)\pmod p
                          \qquad (j\ge0,\ 0\le k<p).                 \tag{11}
$$
Computations take place in an algebraic closure of the residue field for either value of $s$. Let $H(t)=\sum_{k=0}^h\binom hk^2t^k$. Then $E(t)=H(t)E(t^p)$ in this field. Indeed the binomial expansion of $(1+X)^{jp+k}=(1+X^p)^j(1+X)^k$ gives the coefficient factorization, with a carry in doubling the last digit giving zero. The coefficients through $h$ reduce to $\binom hk^2$ by $h\equiv-1/2$. Thus $H$ satisfies the Legendre equation modulo $p$. It obeys $H(1-t)=\chi H(t)$ by symmetry of the equation and uniqueness of the polynomial solution of degree at most $h$ up to its constant term, comparing leading coefficients. Also $H(1/t)=t^{-h}H(t)$ directly.

Choose $s'\in\{s,-s\}$ with $(s')^p=\chi s$. Since $i^p=\chi i$, we have $\lambda_{s'}^p=\chi\lambda_s$. Consider the ratio
$$
 J=\frac{A_s(x)}{A_{\chi s}(x^p)}
      =\frac{D_s}{D_{s'}^p}H(t),
$$
where $A_s(x)=\sum a_k(s)x^k$. The cyclic map $S$ of [inputs.md](inputs.md#identifying-the-real-limits) sends $t$ to $1/(1-t)$ and $D_s$ to $D_s/(\lambda_s v)$. The two factors in the last formula for $J$ are multiplied by $\chi v^{p-1}$ and $\chi v^{1-p}$. Thus $J$ is invariant. Since $x=uQ/P$ has degree three and $S$ is an automorphism of order three, $J$ belongs to the rational function field of $x$. By the other homogeneous formula in [inputs.md](inputs.md),
$$
 J=\frac P{1-(1-s)u}\left(\frac{1-(1-s')u}{P}\right)^p H(-4u^4).
$$
The two zeros of $P$ and infinity lie over $x=\infty$ with multiplicity one. The pole order at each is at most $p-1$. The only other candidate is a simple pole at $u=1/(1-s)$, impossible at a point of ramification index three by the derivative of $x$. Hence $J$ is polynomial in $x$ of degree at most $p-1$. Its first $p$ coefficients are those of $A_s$, proving (11). No compression of the second solution modulo $p^2$ is assumed.

## Denominator of $Q$ when $P=0$

Return to the notation in [the theorem](proof.md). Suppose $P=0$ with integral input. We will show that the **odd** part of the denominator of each component of $Q$ has log at most
$$
         (\kappa+o(1))n,\qquad \kappa=\frac14\left(1+\sum_{j=1}^7\frac1j\right).
                                                                         \tag{12}
$$
This is smaller than the exponent $2$ permitted without $P=0$.

Call $p$ a crossing prime if a multiple of $p$ lies in $(70m,80m+1]$. For noncrossing primes all indices used in (3) lie in a common block $jp,\ldots,(j+1)p-1$. Fix an integer $M\ge8$ and take $p>(n+1)/(M+1)$. Here $0\le j\le M$. By (11), $a_{jp}$ is a unit at every place above these primes once $n$ is sufficiently large. Indeed only finitely many nonzero values $a_j(\pm s)$ occur on the right. Put $z=b_{jp}/a_{jp}$. The sequence $b_\ell-z a_\ell$ is integral throughout the block. It starts at zero, its next term is integral by (2), and the recurrence has unit leading coefficient until the next multiple of $p$. Thus $Q-zP$ is integral there. When $P=0$ this is just $Q$.

At crossing primes we use the ordinary squared lcm bound. To estimate their total weight, a prime with $d p\in(70m,80m+1]$ lies in the interval $(7n/(8d),(n+1)/d]$. For $1\le d\le7$ these intervals have lengths $n/(8d)+O(1)$, and all remaining $d$ put $p\le(n+1)/8$. The total log weight is at most $\kappa n/2+o(n)$ by the prime number theorem. The small primes $p\le(n+1)/(M+1)$ add at most $(2/(M+1)+o(1))n$ to the log denominator estimate. Higher powers in the lcm cost $O(\sqrt n\log^2 n)$ by direct counting. Letting $M$ increase proves (12).

For (4) with $t=0$, we now have $P=0$ and $Q=k+s h$. If $Q$ is nonzero then at least one of $k,h$ is nonzero. By (10) its dyadic valuation is at least $105m-O(\log n)$. With (12), its real absolute value is at least
$$
             \exp\big((\tfrac{21}{16}\log 2-\kappa-o(1))n\big).
$$
This gives the same lower bound up to a fixed factor for the maximum of $|Q|$ at the two real signs. But for norms at most $e^{\tau n}$ the signed error bound gives at most $e^{o(n)}$, since $P X_s-Q=-Q$. Inequality (6) rules out $Q\ne0$. Finally $P=Q=0$ implies $u=v=0$ by (9). This proves the assertion for all nonzero inputs in the indicated norm range and completes the theorem.

## The exact-zero plane

If $\theta_r$ were rational, for any fixed $c<\tau$ the signed bounds would force $k=\theta_r t$ for all sufficiently large indices and all inputs of norm at most $e^{cn}$. In $(P,Q)$ coordinates the pairs would then lie in the fixed rational plane
$$
          \big\{((1+sr/3)t,\theta_r t+s h):t,h\in\mathbb Q\big\}.
$$
Since the change of coordinates is invertible by (9), three independent short inputs at a single such index are impossible. This proves the first sufficient test.

Taking many filters or indices does not by itself supply this independence. For any two bases of the two-row input space giving the same $(P,Q)$ coordinates, the transition is a matrix over $K$ carrying the preimage of that plane exactly to the other preimage. One needs rank three **after** converting to common coordinates over $\mathbb Q$. In particular two independent vectors in the plane may produce nonzero mixed determinants in the two coordinates $t,h$. Such a determinant alone cannot certify the third direction.

## A lower-bound test using one minimum

Write $V_n=\operatorname{covol}(\Lambda_n(r))$ and let $\lambda_1(n)$ be its shortest nonzero input norm. A further sufficient test for irrationality is
$$
      \liminf_{80\mid n,\ n\to\infty}
              \frac{\log V_n-2\log\lambda_1(n)}{n}<\tau .             \tag{13}
$$
For example it would suffice to prove $\lambda_1(n)\ge e^{1.708n}$ at unbounded such indices, since $D-2(1.708)<\tau$. This is a **lower** bound on the first minimum, independent of the real values of $G$ and $\pi^2$ in the lattice calculation.

To verify it, assume $\theta_r$ rational with positive denominator $q$. The functional $\mathcal E=t\theta_r-k$ on the real span of the input lattice has norm at most $e^{(-\tau+o(1))n}$ by the signed estimates. By (9) it is nonzero on that span, since $(P,Q)=(0,1)$ is attainable over $K$ and an integer multiple of the input belongs to the lattice. Its values on the lattice form $d_n\mathbb Z$ for $d_n\ge1/q$. Adjoin any vector of value $d_n$ to a basis of the rank-two zero lattice. Its distance from the kernel is $d_n/\|\mathcal E\|$, so the area of the zero lattice is at most
$$
                       q V_n e^{(-\tau+o(1))n}.
$$
A planar lattice of area $W$ contains a nonzero vector of norm at most $2\sqrt W$ by the same ball argument as above. This contradicts (13).

The finite data use $g_n$, the least squared length among the Gram–Schmidt vectors of the exhibited integer basis. We have $\lambda_1(n)^2\ge g_n$ by projecting any integral combination perpendicular to the vectors preceding its last nonzero coefficient. Thus the column labelled $\mathrm{min\_test}$ in [the output](output.txt) gives the numerical value of $(\log V_n-\log g_n)/n$, an upper bound on the expression inside (13). The criterion requires unbounded indices.
