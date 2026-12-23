# The first occurrence of a common factor

Continue with [the rate check, notation and cube lemma](proof.md). This proves that if all late $n\in\mathcal J$ have $\dim V_n\ge6$, then a fixed relation at $G$ exists. The proof works with homogeneous forms so that terminal zero coefficients are accounted for, including at the two-index comparison. No irrationality estimate is assumed here.

## 1. A bound for the common divisor

Let $S_j=\mathbb Q[X,Z]_j$. For nonzero integral homogeneous $P$ write

$$
h(P)=\log\mathcal M(P(X,1)),\qquad v(P)=-\log|P(G,1)|.
$$

Here $\mathcal M$ is multiplicative Mahler measure. Both quantities add on products and $v=+\infty$ at a zero. For degree $a$,
$\mathcal M(P)\le\|P\|_2\le\|P\|_1\le2^a\mathcal M(P)$.
For the first bound, move roots outside the unit circle to reciprocal conjugates, preserving boundary modulus with the new leading coefficient of magnitude $\mathcal M(P)$, and apply Parseval. For the last, multiply coefficient norms of linear factors. A factor $Z$ has $h=v=0$.

Suppose integral forms of degree $l$ span a space of dimension $r\ge2$, with primitive homogeneous gcd $D_*$ of degree $g$. Write $W\subseteq S_{l-g}$ for the space after division. It has gcd one. If proper, it gains at least two dimensions on multiplication by both variables. Indeed, growth by just one for any nonzero $r$-space forces the shape $J_0S_{r-1}$ with a single common factor $J_0$. To see this, dehomogenize and take $W'=\{f\in W:Xf\in W\}$. Equality gives $\dim W'=r-1$ by the dimension formula, and $W'+XW'=W$ by growth of at least one for nonzero spaces. Induct from dimension one, homogenizing $W'$ one degree lower. The claimed shape in a proper subspace contradicts gcd one. Multiplication by both variables preserves gcd one.

Consequently the codimension decreases by at least one per step until zero. Shifts by all monomials of degree $l-g-r+1$ span $D_*S_{R-1}$ for $R=2(l-g)-r+2$. Select $R$ independent such shifts of the original forms. If their original log Euclidean norms are at most $H_0$ and their $v$ at least $V_0$, then

$$
v(D_*)\ge V_0-(R-1)(H_0-h(D_*))-g\log2-\log R. \tag{3}
$$

Indeed shifting preserves norm and can only increase $v$. By Gauss' lemma the selected rows are integral combinations of the standard shifts of $D_*$. Their volume is therefore at least $\mathcal M(D_*)^R$, since the change of basis has absolute determinant at least one and orthogonalizing the standard shifts in increasing order gives $D_*$ times monic polynomials. Each has norm at least $\mathcal M(D_*)$.

Project the evaluation vector $(1,G,\ldots)$ at the common degree to this span. Its length is at least $|D_*(G,1)|/\|D_*\|_2$ by testing the shift with no $X$ factor. If this is zero at the numerator there is already a fixed relation. Otherwise take an orthonormal basis starting along the projection, expand the volume along its first column and use Hadamard on the others. The upper bound
$R e^{-V_0+(R-1)H_0}\|D_*\|_2/|D_*(G,1)|$
gives (3).

## 2. A large factor and its scale

Assume every sufficiently large $n\in\mathcal J$ is bad. Write $D_n^*$ for the primitive gcd of $V_n=XU_n+ZU_n$, also that of $U_n$. Use the generators obtained from small forms, not arbitrary linear combinations for the norm bounds. Set $g=\deg D_n^*$, $h=h(D_n^*)$ and $S(P)=\lambda\deg P+h(P)$. By divisibility $h\le\lambda n+C$ with $C=\log176$. Since $l=n+1$ and $r\ge6$, $g\le n-4$ and $R-1\le2n-2g-3$. Substituting (2) into (3) gives

$$
S(D_n^*)<2\lambda n,\qquad
v(D_n^*)\ge nS(D_n^*)+(2\lambda-2C)n-O(\log n). \tag{4}
$$

In fact the remaining expression is bounded below, up to $O(\log n)$, by
$\lambda ng+(n-2g-3)h+(2g+3)C-g\log2$.
It is nonnegative at $h=0$ and $h=\lambda n+C$ for large $n$ since $g\le n-4$, and affine in between.

Discard the case of an exact zero, which already yields I by taking a primitive irreducible factor. By averaging with weights $S$ and multiplicities, choose a primitive irreducible $A_0\mid D_n^*$ with positive leading coefficient after $Z=1$, degree $a\ge1$, and

$$
s=S(A_0),\qquad v(A_0)\ge ns .
$$

The gain in (4) excludes a constant gcd or a power of $Z$, and $Z$ itself cannot be selected. If $s$ stays bounded on a subsequence, bounded degree and height leave finitely many choices, so a repeated factor vanishes at $G$. Hence it suffices to treat $s\to\infty$.

### Finding a nearby occurrence

Take the first $m\in\mathcal J$ at or above $\lceil s/(2\lambda)+(\log s)/5\rceil$. If $n\ge m+(\log s)/5$, then $A_0\mid D_m^*$ for large $s$. Otherwise take a small polynomial $P$ at $m$ coprime to $A_0$ after setting $Z=1$. For $L_P=\|P\|_1/(1-G)$ and $u=|P(G)|/L_P\le1$,

$$
1\le|\operatorname{Res}(A_0,P)|\le
\mathcal M(A_0)^m L_P^a
\left(\frac{|A_0(G)|}{\mathcal M(A_0)}+3^a u\right). \tag{5}
$$

For each root $\xi$ write $r_\xi=\max(1,|\xi|)$ and $x_\xi=|\xi-G|/r_\xi\le2$. Factoring differences of powers gives
$|P(\xi)|\le L_P r_\xi^m(u+x_\xi)$.
The product of $x_\xi$ is $|A_0(G)|/\mathcal M(A_0)$, and terms containing $u$ sum to at most $3^a u$. The leading coefficient is included by the definition of $\mathcal M$ and $\deg P\le m$.

Now $\log L_P\le\lambda m+\tfrac12\log m+O(1)$. The respective log costs are at most

$$
(m-n)s+\tfrac a2\log m+O(a),\qquad
ms-2\lambda m^2+\tfrac a2\log m+O(m+a).
$$

Both tend to $-\infty$. For the first use $a\le s/\lambda$, $1/(2\lambda)<1/5$, and $m=s/(2\lambda)+O(\log s)$ by the gap bound. For the second, $ms-2\lambda m^2\le-(2/5)\lambda m\log s$ and $a\le2m$. This contradicts (5). If $n<m+(\log s)/5$ we can use the occurrence at $n$ itself.

## 3. The transition

Let $t$ be the first index in $\mathcal J$ strictly above $s/(2\lambda)$ where $A_0\mid D_t^*$. We have $t=s/(2\lambda)+O(\log s)$. Let $j$ be the preceding index in $\mathcal J$ and $\Delta=t-j\in\{1,2\}$. Then $A_0\nmid D_j^*$ by minimality or the strict bound in (4). Since $s=\lambda a+h(A_0)=2\lambda t-O(\log t)$ and $n>s/(2\lambda)$,

$$
a=t-O(\log t),\qquad h(A_0)\le\lambda t+C,\qquad
v(A_0)\ge(2\lambda-o(1))t^2 .
$$

We produce a competing gcd $E_0$ with degree $e=O(\log t)$.

- If $\deg\operatorname{lcm}(D_j^*,D_t^*)\le t+1$, take $E_0=D_j^*$. Since $A_0$ is absent at $j$, $e\le t+1-a$. Use (3) at $j$ with $l=j+1$ and $r\ge6$.
- Otherwise use $V_t+S_\Delta V_j$ at degree $t+1$. Here $S_\Delta V_j$ means the span of all products. The summands intersect trivially by the lcm bound. Thus $r\ge12+\Delta$ by growth of at least one per shift. The gcd $E_0=\gcd(D_t^*,D_j^*)$ divides $D_t^*/A_0$, so again $e=O(\log t)$. In (3) take $R-1\le2t-2e+3-(12+\Delta)$, $H_0=\lambda t+C$ and $V_0=2\lambda t^2-(4\Delta+1)\lambda t-O(\log t)$.

In the second case the coefficient of $t$ left after the main terms is at least $(8-3\Delta)\lambda-2C\ge2\lambda-2C$. In the first case expand (3) with $R-1\le2j-2e-3$ before replacing $j$ by $t-\Delta$. Thus in both cases, with $h_0=h(E_0)$,

$$
v(E_0)\ge2t(\lambda e+h_0)+(2\lambda-2C)t-O((1+h_0)\log t).
$$

The positive surplus excludes constants and powers of $Z$. By averaging some primitive irreducible $F_0\ne A_0$ of positive degree $b=O(\log t)$ has $v(F_0)\ge(2-o(1))tS(F_0)$ and $h(F_0)\le\lambda t+C$. The error divided by $tS(E_0)$ tends to zero since $e\ge1$.

Replace the constant column of the Sylvester matrix by evaluation at $G$, expand and apply Hadamard. After dehomogenization,

$$
1\le b|A_0(G)|\|A_0\|_2^{b-1}\|F_0\|_2^a+
a|F_0(G)|\|A_0\|_2^b\|F_0\|_2^{a-1}.
$$

The common log norm cost is at most $b h(A_0)+a h(F_0)+2ab\log2$. This is both at most $(\lambda+o(1))t^2$ and at most $(1+2\log2/\lambda+o(1))tS(F_0)$. The first value gain absorbs the first bound. The second absorbs the second bound as $1+2\log2/\lambda<2$. Prefactors cost only $O(\log t)$. Both terms tend to zero, a contradiction. This completes Theorem 1.

## 4. Theorem 2 · a longer window

Either I holds or for arbitrarily large $n\in\mathcal J$, $L=\lfloor4n/3\rfloor-20$ and $d=\lfloor L/2\rfloor$, some short chain has $\lfloor B/M^L\rfloor\le b\le B$ and odd leading Hankel determinant of order $d+1$. This gives $d=2n/3-O(1)$ in the second alternative. The indices may differ from Theorem 1 and this claim does not prescribe labels.

Use the cube lemma with scalar cap $B/2$ and adjacent real error cap $(1-Y)/(49M)$. Now $H_0=\lambda n+10$ bounds the log norm as $2\sqrt{4/3}\cdot49\cdot24\cdot3.3<e^{10}$. The value bound of (2) persists. Use the original degree-$L$ space of small polynomials without initial shifts, and put $\rho=4/3$, $S_\rho(P)=\lambda\deg P+\rho h(P)$.

**If rank is at least $d+1$ at all late indices in $\mathcal J$**, call the gcd of that space $D_n^*$ for this section. Then $g\le L-d\le2n/3-9$, $R-1\le2n-29-2g$ (indeed $2L-\lfloor L/2\rfloor\le2n-30$), and $S_\rho(D_n^*)<2\lambda n$. By (3), $v(D_n^*)\ge nS_\rho(D_n^*)+\Omega(n)$. Indeed the excess at $h=0$ is at least $\lambda ng+(28\lambda-20)n-g\log2-O(\log n)$, and at $h=H_0$ at least $(8\lambda-40/3)n-g\log2-O(\log n)$. Interpolate.

Apply §2 with $s=S_\rho(A_0)$ and $\mathcal M(A_0)^{\rho m}$ in (5). The same costs apply since $\deg P\le\rho m$. At the first appearance $t$, the degree and height bounds force $a=2t/3+O(\log t)$ and $h(A_0)=\lambda t+O(\log t)$. Combine the rows of degree $L_t$ with all monomial shifts of the preceding rows to that degree. Their gcd $E_0\mid D_t^*/A_0$ has degree and height $O(\log t)$. Rank is at least $d_t+1$ already. Hence $R-1\le2t-29-2e$, and (3) gives $v(E_0)\ge2t S(E_0)+(20\lambda-20)t-O(\log^2 t)$ using the original $S$ and $\Delta\le2$. The contradiction of §3 applies since $a\le t$ and $v(A_0)\ge(2\lambda-o(1))t^2$.

**At an index with rank at most $d$**, the represented binary subspace has codimension at most $d$. Project it to the first $2d+1$ entries. It meets the $(d+1)$-dimensional field space of [§5](proof.md) nontrivially for any irreducible of degree $d+1$. The resulting vector has the desired determinant.

To impose the lower cap, partition $(\{jY^i\})_{1\le i\le L}$ for $0\le j\le\lfloor B/8\rfloor$ into $(49M)^L$ boxes. A gap $0<b'\le M/10$ inside a box would give approximants of error $<\delta/49$, with each adjacent two-by-two determinant bounded by $4b'\delta/49+2(\delta/49)^2<1$ in absolute value. Thus all vanish. The first two entries are positive so the sequence is geometric, with reduced slope denominator $v$ satisfying $v^L\mid b'$. This bounds $v$ while the slope tends to $G$. Infinitely many such gaps imply rationality, already case I.

Otherwise double the extreme difference in a fullest box and the corresponding floor differences. This gives an even vector with error $<2\delta/49$ and scalar between $\lfloor B/M^L\rfloor$ and $B/4$, since the number of gaps is at least $\lfloor\lfloor B/8\rfloor/(49M)^L\rfloor$ and $M/49^L\to\infty$ by $49^4<(729/4)^3$. Add the short vector with scalar made nonnegative by a sign choice. Adjacent errors total at most $[2(1+Y)+(1-Y)]\delta/49\le(1-Y)\delta$ since $Y<23/25$. Both the digit cap and parity survive.
