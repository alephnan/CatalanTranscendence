# A dual test for the shortest endpoint residue lift

The [local surjectivity theorem](local.md) provides a quotient at each selected index. This section gives its quantitative cost in the actual centered monomial coefficients. Large unrestricted successive minima can arise in directions irrelevant to that quotient. The criterion here uses only the dual vectors carrying nontrivial endpoint characters.

## 1. Relative lattice transference

Let $L$ be a lattice of rank $m$ in its real Euclidean span, let $L'\subset L$ be the kernel of a surjection $L\to (\mathbb F_p)^r$ with $r\ge1$, and put $N=p^r$. Both duals are taken inside the same span. Define
$$
 \delta=\min\{\|v\|_2:v\in(L')^*\setminus L^*\},\qquad
 R=\max_{x\in L/L'}\min_{w\in x}\|w\|_2 .
$$
Then
$$
 \frac{\lfloor p/2\rfloor}{p\delta}\ \le R\ \le
 \frac{m\log 2+2\log(4N)}{\pi\delta}.                                     \tag{1}
$$
For a minimizing $v$, the character $x\mapsto\langle v,x\rangle\bmod1$ has order $p$. Choose a coset where its distance from an integer is $\lfloor p/2\rfloor/p$ and apply Cauchy–Schwarz for the lower bound.

For the upper bound write $\rho_s(S)=\sum_{x\in S}e^{-\pi\|x\|^2/s^2}$ and $\theta_s(S)=\rho_{1/s}(S)$. Shifted Gaussian Poisson summation gives $\theta_s(L^*+a)\le\theta_s(L^*)$ for every shift (Fourier phases have modulus one). It also gives $\theta_{s/\sqrt2}(L^*)\le2^{m/2}\theta_s(L^*)$: apply the scaling factor in Poisson summation and bound the narrower Gaussian on $L$ by the wider one. The same argument yields $\rho_{\sqrt2s}(L)\le2^{m/2}\rho_s(L)$. [Rothvoss, *Lattices*, Corollary 4.17, shifted Poisson summation](https://sites.math.washington.edu/~rothvoss/599-winter-2023/lattices.pdf)

For a nontrivial dual coset $L^*+a$ we obtain
$$
 \frac{\theta_s(L^*+a)}{\theta_s(L^*)}
 \le e^{-\pi s^2\delta^2/2}\frac{\theta_{s/\sqrt2}(L^*+a)}{\theta_s(L^*)}
 \le 2^{m/2}e^{-\pi s^2\delta^2/2}.
$$
The normalized Fourier coefficient of the Gaussian on $L$ for this character is exactly the ratio on the left, by the Fourier transform of the Gaussian. Orthogonality of the $N$ characters then shows that each coset of $L'$ has at least $1/(2N)$ of the total mass at
$$
 s=\frac{\sqrt{m\log 2+2\log(2N)}}{\sqrt\pi\,\delta}.
$$
Indeed the sum of the absolute nontrivial Fourier coefficients is at most $(N-1)/(2N)$. The fraction of the mass on vectors longer than $R_0$ is bounded by $2^{m/2}e^{-\pi R_0^2/(2s^2)}$, by applying the inequality for $\rho_{\sqrt2s}$ to the tail. With $R_0=s\sqrt{(m\log 2+2\log(4N))/\pi}$ this is at most $1/(4N)$. Every residue therefore has a representative at radius $R_0$, which implies (1).

## 2. The explicit transposed jet matrix

Let $U=66(n+1)$ and $m=U-2M$. Use $A$ from the local theorem in **centered** coordinates $q_{ia}=[y^i Z^a]Q$. Put $D=\operatorname{diag}(d^a)_{i,a}$ with $d=p^{2k}$, so that the true coefficient vector of $P$ is $Dq$. Let $E$ denote either the matrix selecting all 66 coordinates $q_{0a}$ or the row selecting just $q_{00}$, and let $r=66$ or 1 accordingly. Define
$$
 \delta_E=\min_{0\ne c\in\mathbb F_p^r}\,
 \min_{z\in\mathbb Z^U,\ t\in\mathbb R^{2M}}
 \big\|D^{-1}(E^{\mathsf T}c/p+z-A^{\mathsf T}t)\big\|_2 .               \tag{2}
$$
Use arbitrary integer representatives of $c$. This is a distance from a shifted integer lattice to a specific real row space. It is positive and attained.

Indeed $L=D\Lambda_Q$ is primitive in $D\mathbb Z^U$: $\Lambda_Q$ is the integer kernel of rational equations. Thus every integral functional on $L$ extends to $D\mathbb Z^U$ by extending an integral basis. Its dual is the projection of $D^{-1}\mathbb Z^U$ onto $\operatorname{span}L$. The orthogonal complement of this span is $D^{-1}\operatorname{im}A^{\mathsf T}$. Adding the residue condition $Eq=0\bmod p$ enlarges $L^*$ by exactly the projected cosets $D^{-1}E^{\mathsf T}c/p$; all distinctness and completeness follow from surjectivity in the local theorem and the perfect duality of finite abelian groups. This proves (2) equals the $\delta$ in (1). It also gives a finite-dimensional exact computation: for an integral basis matrix $B$ with columns spanning $\Lambda_Q$, set $G_B=B^{\mathsf T}D^2B$. Minimize
$$
 (z+(EB)^{\mathsf T}c/p)^{\mathsf T} G_B^{-1}(z+(EB)^{\mathsf T}c/p)
$$
over $z\in\mathbb Z^m$ and the nonzero $c$. Its minimum is $\delta_E^2$. The positive definite rational form permits finite enumeration inside any initial bound. No complexity or uniform exponential estimate is implicit in this description.

For the full endpoint quotient, let $H_{\rm all}$ be the largest, over the $p^{66}$ residues, of the least admissible centered *coefficient maximum* $H(P)$ among their scaled lifts; here admissible means exact matching with the prescribed bidegree, before imposing a height cap. Since $H(P)\le\|Dq\|_2\le\sqrt U\,H(P)$,
$$
 \frac{\lfloor p/2\rfloor}{p\sqrt U\,\delta_E}
 \le H_{\rm all}\le\frac{m\log2+2\log(4p^{66})}{\pi\delta_E}.               \tag{3}
$$
For $E=q_{00}$ let $H_{\rm unit}$ be the minimum over all lifts with nonzero constant residue. A minimizing nontrivial character pairs nonintegrally with *every* such lift, at distance at least $1/p$ from $\mathbb Z$. Since lifting every residue includes lifting a unit, (1) yields
$$
 \frac{1}{p\sqrt U\,\delta_E}\le H_{\rm unit}\le
 \frac{m\log2+2\log(4p)}{\pi\delta_E}.                                     \tag{4}
$$
In particular the logarithmic rates of each height and of $1/\delta_E$ differ by $O(\log(n+2))/n$ after division by $n$ on the indicated sequences (also for the moving-prime option $p=O(n)$). The upper bound in (3) divided by $e^{7n/10}$ is sufficient to lift the squarefree residue when that ratio is at most one. The analogue in (4) suffices for the constant-coordinate criterion with its stated restrictions on the quadratic. A dual character with $\delta_E<e^{-7n/10}/(p\sqrt U)$ in (4) rules out every such unit lift at that index. These are *quantitative*, two-sided tests in the original centered norm. None estimates $\delta_E$ at unbounded indices.

## 3. A denominator loss in direct rounding

For the constant-coordinate character, translating dual residuals from $y^i$ columns to $u^i=(1+y)^i$ costs at most $2^i$ times the largest residual at each fixed $X$-degree. Passing between $D$-weighted and unweighted coordinates at bounded degree costs a polynomial in $n$. Thus errors of order $e^{-(0.7-\epsilon)n}$ remain exponentially small under the basis change if $\epsilon<0.7-\log2$. The endpoint character on $u^i Z^0$ is always the same $c/p$. These columns constrain the first $n+1$ value-row multipliers. The $u^i Z$ columns still involve multipliers at positions $r>n$ with coefficients $g_{r-i}=[u^{r-i}]g$. Even at $i=n$ the coefficient list goes through $J=M-1-n$.

The least common *odd* denominator of $g_0,\ldots,g_J$, omitting the prime $p$, is exactly the part of $\mathrm{lcm}_{\rm odd}(1,\ldots,2J+1)^2$ away from $p$. For each odd prime other than $p$, multiplying by $d$ is a unit. The mutually inverse changes $z=u/(2-u)$ and $u=2z/(1+z)$ are integral triangular automorphisms of the truncated local series lattice. They preserve the least power clearing the entire prefix. In the original $F$ prefix that power is read off from the denominators $(2j+1)^2$. The assertion follows prime by prime. The omission of the constant coefficient does not change this denominator. By the prime number theorem its logarithm is $(7/3+o(1))n$ on the selected indices. The factor from removing a single prime costs only $O(\log n)$. Consequently, clearing this full common tail denominator consumes more than the available $0.7-\log2$ exponential margin. This calculation concerns the straightforward common-denominator rounding argument; a shorter simultaneous recurrence could have different costs. [NIST DLMF, §27.2, prime number theorem](https://dlmf.nist.gov/27.2)

## 4. The dual vector a quadratic value would supply

Let $w_a=G^a$, $0\le a\le65$, and view $E_{\rm all}^{\mathsf T}w$ as a vector in the raw $P$ coefficient coordinates. On a matched form it evaluates $P(0,G)$. The conformal estimate in PR #50 is homogeneous in the coefficient bound and holds for complex coefficients. Thus its orthogonal projection onto $\operatorname{span}L$ has norm at most $\exp(-Ln+o(n))$, with $L=(19/12)\log(3+\sqrt8)-\log4$. To see the uniformity, apply the disk proof to every unit vector in that subspace; the implicit polynomial factor is independent of this vector. The derivative functional for $P_X(0,G)$ satisfies the same bound.

Suppose $G$ is quadratic. Fix $T>0$ integral and integer pairs $u_a,v_a$ with $T G^a=u_a+v_a G$ for all the indicated powers, using the basis $1,G$ of $\mathbb Q(G)$. Fix $p\nmid T$. Choose a continued-fraction convergent $b/q$ of $G$ with $p\nmid q$ and $q\asymp\exp(Ln/2)$. This is possible because a real quadratic irrational has eventually periodic continued fraction and bounded consecutive denominator ratios, and two consecutive denominators are coprime. Take the pair bracketing $\exp(Ln/2)$. Its convergent error satisfies $|qG-b|<1/q$. [Lagrange’s theorem and convergents, Theorem 7.19](https://www.math.uwaterloo.ca/~snew/PMATH340/Chap7ContinuedFractions.pdf)

Form an ambient representative of the constant-coordinate character as follows. In degree $a=0$ use $Tq/p$, whose numerator is nonzero modulo $p$. In each endpoint coordinate $a\ge1$ use the integer $d^a(q u_a+b v_a)/p$; all other coordinates are zero. Apply $D^{-1}$ as in (2). The resulting vector differs from $(Tq/p) E_{\rm all}^{\mathsf T}w$ only in coordinates $a\ge1$, by $v_a(b-qG)/p$. Orthogonal projection to the matched space and the triangle inequality now give
$$
 \delta_{q_{00}}\le \frac{Tq}{p}\exp(-Ln+o(n))
      +\frac{\sqrt{\sum_{a\ge1}v_a^2}}{p q}
      \le \frac1p\exp(-Ln/2+o(n)).                                        \tag{5}
$$
The argument also works along the moving-prime choice for all sufficiently large $n$. Equation (5) explicitly constructs the nontrivial dual character expected in the quadratic case, with $L/2>0.702360$. Its distance is exponentially smaller than the sufficient threshold for height exponent $0.7$. It does not prove a converse height estimate for the actual $G$.

There is an unconditional lower bound on the cost of covering *all* endpoint residues. Choose $66$ lifts of the standard residue basis with coefficient maximum at most $H_{\rm all}$. The matrix of their raw endpoint coefficient rows has nonzero integer determinant: scaling its columns back by $D$ gives determinant $1\bmod p$. In the raw matrix replace the first two columns by the values and first derivatives of the rows at $G$, respectively. This column operation has determinant 1, as the first two monomials are $1,X$ and the other columns stay fixed. Each of the two new columns has norm $\ll H_{\rm all}\exp(-Ln+o(n))$, by the uniform conformal estimate. All other columns have norm at most $\sqrt{66}H_{\rm all}$. Hadamard's inequality therefore gives
$$
 \liminf_{n\to\infty}\frac{\log H_{\rm all}}{n}\ge\frac{2L}{66}>0.0425
$$
along the selected indices. This estimate is below the target $0.7$ and says nothing about the shortest lift of a particular squarefree residue.
