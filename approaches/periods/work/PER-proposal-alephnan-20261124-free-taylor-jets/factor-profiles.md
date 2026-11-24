# A necessary singular factor inside every short form

Fix $s\ge1$, $h\ge0$ and $\lambda>0$. Let $P\ne0$ be an integer polynomial of bidegree at most $(n,s)$ in $(y,X)$, of maximum coefficient at most $\exp(hn)$, with
$$
 \operatorname{ord}_{u=0} P(u-1,f(u))\ge\lfloor\lambda n\rfloor .
$$
Here $f(u)=F(u/(2-u))$, $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$. The result only needs the zeroth Taylor condition, and in particular applies also when the first derivative is matched.

Factor $P$ over $\mathbb Z[y,X]$ as
$$
 P(y,X)=(1+y)^e S(y)\prod_i Q_i(y,X).
$$
Here $S(-1)$ is a nonzero integer, and each $Q_i$ is primitive, irreducible, and has positive $X$ degree. List factors with multiplicity. Define $t_i=\operatorname{ord}_{X=1}Q_i(-1,X)$ and $r_i=\operatorname{ord}_{u=0}Q_i(u-1,f(u))$. All initial polynomials $Q_i(-1,X)$ are nonzero by removal of $1+y$. All $r_i$ are finite by functional transcendence of $f$. For instance $\sqrt z F(z)=\int_0^{\sqrt z}\arctan(x)\,dx/x=(\pi/4)\log z+O(1)$ on the positive ray. A polynomial relation would have a unique leading power of $\sqrt z$ and then a unique highest logarithmic power after substitution and collection. In particular $r_i>0$ if and only if $t_i>0$.

**Theorem.** Fix an integer $D\ge1$. Assign the maximum of the empty set the value zero in the following statement. Uniformly over these $P$ as $n\to\infty$,
$$
 \max_{t_i>D}\frac{r_i}{n}\ \ge\
 \frac{D^2}{s}\left(\frac{4\lambda}{D}-h-\log(1+\exp(4/D))\right)-o(1). \tag{F1}
$$

In the two exact parameter families of [PR #50](https://github.com/alephnan/CatalanTranscendence/pull/50), take $D=2$. At $(s,\lambda,h)=(65,19/12,7/10)$ the lower limiting contact fraction is greater than $0.02090$. At $(76,3/2,627/1000)$ it is greater than $0.01295$. Thus for every sufficiently large index, some individual irreducible factor has a root of multiplicity at least three at $X=1$ on the fiber $y=-1$, and itself has at least the indicated positive fraction of $n$ Taylor zeros. Its $y$ degree grows at least linearly, as shown below. Every product of profiles of $X$ degree at most two over $\mathbb Q(y)$ is consequently excluded at those parameters, with no bounds on their individual heights or $y$ degrees. Gauss's lemma justifies passing from factors over $\mathbb Q(y)$ to the integer factorization.

This is a restriction on an actual integral form throughout its two-variable factorization. Its initial fiber $y=-1$ differs from the target fiber $y=0$. A single irreducible bivariate factor can specialize to several distinct simple endpoint roots, so this restriction does not decide endpoint squarefreeness.

### The prime dividend of one factor

For any integral profile $Q$ with $Q(-1,X)\ne0$ and finite positive contact $r$, write $t=\operatorname{ord}_{X=1}Q(-1,X)>0$ and $c=[(X-1)^t]Q(-1,X)$ in the expansion about $X=1$. Then for every odd prime $p$ with $p^2>2r+1$ and $t(p-1)/2<r$,
$$ p^2\mid c. \tag{F2}$$
Equivalently this is the weight $t(p-1)/2$ of the single matching equation in [the prime-jet argument](arithmetic.md). For a direct proof put $m=\deg_y Q$ and
$$\widetilde Q(z,X)=(1+z)^m Q((z-1)/(z+1),X)\in\mathbb Z[z,X].$$
The substitution $u=2z/(1+z)$ preserves order and $\widetilde Q(0,X)=Q(-1,X)$. Write $\ell=(p-1)/2$. Modulo $z^r$, $F=g+p^{-2}z^\ell v$ for integral $p$-adic series $g,v$, with $g(0)=1$ and $v(0)=(-1)^\ell$ a unit. Indeed the coefficients before $\ell$ are integral, the one at $\ell$ has valuation $-2$, and the square cutoff precludes a denominator with valuation less than $-2$ throughout this prefix. Write $\widetilde Q(z,g+vZ)=\sum B_j(z)Z^j$ with integral coefficients. Multiply its vanishing coefficient at $z^{t\ell}$ after $Z=p^{-2}z^\ell$ by $p^{2t}$. Modulo $p^2$ only $B_t(0)=v(0)^t c$ survives. This proves (F2).

Summing over these primes gives
$$\log |c|\ge 4r/t-o_s(r) \qquad(r\to\infty,\ t\le s) \tag{F3}$$
by the prime number theorem. Primes below $\sqrt{2r+1}$ cost $o(r)$ and the finitely many possible $t$ allow uniformity. For comparison, at a single prime the exponent two in (F2) can be attained even at large $t$. If $T_j$ truncates $F$ through $z^j$, consider
$$
 (X-T_{\ell-1}(z))^{t-1}\ p^2(X-T_\ell(z)).
$$
Its coefficients are $p$-integral, some coefficient is a unit, its contact is $t\ell+1$, and its initial leading coefficient at $X=1$ has valuation exactly two. The unit coefficient follows, for example, by reducing the product modulo $p$: the last factor reduces to $-(-1)^\ell z^\ell$ and the first is a monic nonzero polynomial. Clearing prime-to-$p$ denominators and dividing integer content leave this valuation unchanged. This example concerns (F2) for the zeroth matching equation without imposing irreducibility.

### Preserving products and heights

In $P(u-1,1+Z)$ the coefficient of $u^eZ^{\sum_i t_i}$ is exactly $S(-1)\prod_i c_i$, using also the nonzero constant initial coefficient $c_i$ when $t_i=0$. No factor-height estimate is needed. Direct expansion of the original coefficients of $P$ gives
$$
 \prod_{t_i>0}|c_i|\le |S(-1)\prod_i c_i|
 \le 2^{s+1}\binom{n+1}{e+1}\exp(hn).
$$
Indeed $\sum_{j=t}^s\binom jt=\binom{s+1}{t+1}\le2^{s+1}$ and $\sum_{a=e}^n\binom ae=\binom{n+1}{e+1}$. This controls repeated factors, pure $y$ factors and potentially large coefficients introduced by factoring. The bound and (F3) first imply $\sum r_i=O_s(n)$, with the fixed $h$ allowed in the constant. Hence the sum of all (F3) errors over at most $s$ factors is $o(n)$ uniformly, by splitting off a fixed bounded range of $r_i$. Consequently
$$
 \sum_{t_i>0}4r_i/t_i \le hn+\log\binom{n+1}{e+1}+o(n).
$$
Also $e+\sum r_i\ge\lfloor\lambda n\rfloor$. Write $a=4/D$. Thus
$$
 \sum_{t_i>D}(a-4/t_i)r_i
 \ge (a\lambda-h)n-a e-\log\binom{n+1}{e+1}-o(n)
 \ge (a\lambda-h-\log(1+e^a))n-o(n).
$$
In the last expression $e^a=\exp(a)$; the preceding $e$ is the stripped integer exponent. The inequality uses $\binom{n+1}{e+1}\exp(a(e+1))\le(1+\exp a)^{n+1}$. For $t>D$, $(a-4/t)/t\le1/D^2$ since $(t-2D)^2\ge0$. Because $\sum_i t_i\le s$, the left side is at most $(s/D^2)\max_{t_i>D}r_i$. This proves (F1).

### Projection improves the necessary multiplicity from three to six

Let $T=\sum_i t_i$ and $C(y)=[Z^T]P(y,1+Z)$. The coefficients of $C$ are bounded by $2^{s+1}\exp(hn)$ in the original $y$ basis. Since the entire form is divisible by $(1+y)^e$, the first $e$ coefficients of $C(u-1)$ vanish. Its coefficient of $u^e$ is the same nonzero integer $S(-1)\prod_i c_i$ used above. Thus [the scalar discrete Gram projection, (5)–(6)](profiles.md) applies to this one polynomial with $j=e$ and $i=0$. More explicitly, orthogonality to the rows $\binom{l}{k}$ for $k<e$ bounds the absolute coefficient by
$$
 2^{s+1} e^{hn}\sqrt{n+1}\sqrt{\binom{n+e+1}{2e+1}/\binom{2e}{e}}.
$$
Its log-bound divided by $n$ is $h+B(e/n)+o(1)$ uniformly in $0\le e\le n$, with $B$ as in that projection. The fixed factor $2^{s+1}$ has no effect on the rate. In the proof of (F1) use this estimate in place of the binomial upper bound. Maximizing $B(z)+cz$ on $[0,1]$ gives $\operatorname{arsinh}(e^c/4)$, with the unique maximizer $z=e^c/\sqrt{16+e^{2c}}$. Therefore
$$
 \max_{t_i>D}\frac{r_i}{n}\ \ge\
 \frac{D^2}{s}\left(\frac{4\lambda}{D}-h-
       \operatorname{arsinh}\left(\frac{\exp(4/D)}4\right)\right)-o(1).    \tag{F5}
$$
The conclusion holds under the single value-contact equation. For $D=5$ it forces an irreducible factor whose initial multiplicity at $X=1$ is at least six. The same factor has a positive lower limiting fraction of the total index in its contact order:

| Power bound $s$ | Taylor ratio $\lambda$ | Height exponent $h$ | Lower bound for $\liminf\max_{t_i>5} r_i/n$ |
|---:|---:|---:|---:|
| 31 | $19/12$ | $7/10$ | greater than $0.02870$ |
| 65 | $19/12$ | $7/10$ | greater than $0.01369$ |
| 76 | $3/2$ | $627/1000$ | greater than $0.01379$ |

For example, a construction built entirely from factors of $X$-degree at most five cannot meet these fixed height and contact bounds at unbounded indices. This is a restriction on the factors of the whole bivariate form. Its endpoint at $y=0$ can have a different factorization. At $D=1$ and $\lambda=19/12$, products of linear-in-$X$ factors require height exponent at least $19/3-\operatorname{arsinh}(e^4/4)>3.02514$. A sharper restriction holds throughout the class of products of linear-$X$ factors. For a linear pair of $y$-degree $m_i$, the scalar Stieltjes moment argument gives $r_i\le 2m_i+1$; it is the same order bound after the invertible Möbius change of parameter. Thus $e+\sum_i r_i\le e+2(n-e)+s$, since the number of positive-$X$ factors is at most $s$. Now $z=e/n\le 2-\lambda+o(1)$. For $D=1$, the maximum of $B(z)+4z$ on this restricted interval is at $2-\lambda$ for both ratios in the table. Consequently the necessary height exponents for this entire class are at least
$$
 \begin{array}{c|c}
  \lambda & 4(2\lambda-2)-B(2-\lambda)\\ \hline
  19/12 & 14/3-\tfrac1{24}\log(17^{17}/(7^7 20^{10}))>4.47558\\
  3/2 & 4-\tfrac14\log(27/16)>3.86918 .
 \end{array}
$$
The proof only uses the total product height. In particular it applies when individual factors have arbitrarily large coefficients relative to that height. [Scalar order bound and positive moment proof, PR #55](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/linear-height.md)

The [rational replay](factor_profiles.py) verifies the strict numerical inequalities by positive Taylor sums for the exponential.

### Linear growth of an individual profile's degree

Here is an explicit multiplicity estimate used only for the $y$-degree consequence. If $Q$ has bidegree at most $(m,d)$, $d\ge1$ and finite contact $r$, then for $N=(d+1)(d+2)/2$,
$$
 r\le N m+\tfrac12(N-1)(N+d). \tag{F4}
$$

Work on the positive real ray near $z=0$, with $\theta=z\,d/dz$ and $J(z)=\arctan(\sqrt z)/\sqrt z$. Termwise, $(2\theta+1)F=J$ and $(2\theta+1)J=1/(1+z)$. The system for $(1,J,F)^{\mathsf T}$ therefore has a fundamental matrix $\Phi$ with columns
$$
 (1,J,F)^{\mathsf T},\quad(0,z^{-1/2},\tfrac12 z^{-1/2}\log z)^{\mathsf T},\quad
 (0,0,z^{-1/2})^{\mathsf T}.
$$
In degree $d$, take the symmetric-power system on the $N$ degree-$d$ monomials of these three entries, with fundamental matrix $\Psi=\operatorname{Sym}^d\Phi$ using the usual monomial ordering and scaling. Its first column consists of the corresponding monomials in $1,J,F$. The system matrix $A$ in $\theta\Psi=A\Psi$ has entries with common denominator $1+z$ and numerator degree at most one. The entries of $\Psi$ are $O_d(z^{-d/2}(1+|\log z|)^d)$, whereas $\Psi^{-1}$ is bounded near zero: in the triangular inverse of $\Phi$, every logarithm is multiplied by $\sqrt z$.

Represent $\widetilde Q(z,F(z))$ by a polynomial row $U_0$ of degree at most $m$ applied to the first column of $\Psi$. Set $U_{j+1}=\theta U_j+U_j A$. Each $U_j$ has denominator $(1+z)^j$ and numerator degrees at most $m+j$. Let $b\le N$ be the rank of all iterates over $\mathbb Q(z)$. The first $b$ are independent, since any first dependence makes their preceding span stable under the row operation by the product rule. Put them in a matrix $B$. The rows of $B\Psi$ are successive logarithmic derivatives of its first row. The recurrence for the first dependent iterate gives $\theta(B\Psi)=C(B\Psi)$ for a rational $b$-square matrix $C$. Thus all nonzero maximal minors of $B\Psi$ are constant multiples on a sufficiently short positive interval, by the scalar equation $\theta W=\mathrm{tr}(C)W$.

The column of $B\Psi$ corresponding to the given profile has entries $O(z^r)$ and is nonzero as a germ. Include it in a nonzero maximal minor. All remaining columns satisfy the above growth bound for $\Psi$ since the rows of $B$ are regular at zero. The same bound $O(z^{r-(b-1)d/2}(1+|\log z|)^{d(b-1)})$ therefore holds for every maximal minor of $B\Psi$, and then for all maximal minors of $B=(B\Psi)\Psi^{-1}$ by Cauchy–Binet. At least one minor of $B$ is a nonzero rational function regular at zero, with numerator degree at most $bm+b(b-1)/2$ over the denominator $(1+z)^{b(b-1)/2}$. Comparing powers of $z$ gives the stated bound with $b$, hence with $N$. Applying (F4) to the selected factor in (F1), with $d\le s$ fixed, proves its linear $y$-degree growth.

[Exact local and numerical checks](factor-profiles-output.txt) · [Replay](factor_profiles.py)
