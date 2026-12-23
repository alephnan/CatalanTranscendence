# When can the rank stay small?

## Theorem B · good intervals or a fixed recurrence

Use the [normalization, rate check and definition (1)](proof.md). Call an index good for $(L,d)$ if **some** admissible $z$ has $\operatorname{rank}_{\mathbb Q} H_d(z)=d+1$. Put $d_*(n)=\lfloor\sqrt{n\log n}/4\rfloor$. Exactly one of these alternatives holds.

1. A primitive irreducible $F\in\mathbb Z[X]$ of positive degree with positive leading coefficient vanishes at $G$. For all sufficiently large $n$, every admissible vector in each of the three regimes below has $F$ as its shortest recurrence, up to scaling.
2. **For each row** there are arbitrarily large integers $s$ such that every integer $n$ in the indicated interval is good. Starting points and vectors may depend on the row.

| $L$ | $d$ | Interval |
|---|---|---|
| $n$ | $\lfloor n/3\rfloor$ | $s<n\le29s/20$ |
| $\lfloor29n/20\rfloor$ | $\lfloor12n/25\rfloor$ | $s<n\le101s/100$ |
| $2n$ | $d_*(n)$ | $s<n\le s+\lfloor d_*(s)/2\rfloor$ |

The proof does not use (IM). If $G$ is rational the fixed branch applies by §6. In looking for a fixed relation we can therefore suppose $G$ irrational and use the anchor constructed before the grid argument in Theorem A. Every statement below is uniform within a specified row. The second alternative would give unbounded residue rows by the transfer in [the main note](proof.md). Choosing between the alternatives is open.

## 1. A linear family at a bad index

Put $C_0=10^5$. Take positive differences from the smallest index of a fullest box with cap $\lfloor B/C_0\rfloor$ and $C_0 M$ bins per coordinate as in the anchor construction. The resulting vectors $S_0$ have distinct first entries and
$\log|S_0|\ge\log B-L\log M-O(n)$.
Every $a^*+v$ with $v\in S_0$ is admissible and deficient at $d$. We need a set $S$ with distinct first entries satisfying

$$
0<v_0\le B/[C_0(d+1)],\qquad |v_i-v_0Y^i|<\delta/[C_0(d+1)]. \tag{3}
$$

For the two shorter lengths use boxes directly with $C_0$ replaced by $C_0(d+1)$, giving
$\log |S|\ge\log B-L\log M-O(n\log n)$. For full length use §2 below.

Let $v_1,\ldots,v_j$ be a basis chosen from $S$. For nonnegative integer $c_i$ of sum at most $d+1$, the vectors $a^*+\sum c_i v_i$ are admissible. Every maximal minor of their $H_d$ is a polynomial of degree at most $d+1$ vanishing on this simplex. It vanishes identically by expanding in products $\prod_i\binom{c_i}{e_i}$ and evaluating by increasing total degree. Homogenizing in the coefficient of $a^*$ gives deficiency on the whole rational span $V$ of $\{a^*\}\cup S$.

## 2. Full-length count

At $L=2n$ each $w=a^*+v$, $v\in S_0$, satisfies $\sum_{i=0}^{\ell} p_i w_{i+j}=0$ for $0\le j\le L-d$, with $\ell\le d$ and $p_\ell=1$. Use the $\ell$ lower coefficients, $\ell$ initial entries and $d-\ell$ free terminal entries as parameters. Successive solution gives coordinates polynomial of degree at most $L+2$ in at most $2d$ real parameters. This includes a forced zero prefix at $\ell=0$.

Bin $v_0/B$ and $M(v_i-v_0Y^i)$ with side $1/[C_0(d+1)]$. Translate boundaries slightly to avoid the finite sample. For fixed $\ell$, the bins are determined by strict signs of $m=O(n(d+1))$ polynomials $f_i$ of degree at most $D_0=L+2$.

In $p$ parameters take one sample per realized strict sign pattern inside a ball of radius $R$. For small $\tau>0$ the polynomial

$$
(R^2-\|x\|_2^2)\prod_{i=1}^m f_i(x)^2-\tau\sum_{j=1}^p x_j^{2mD_0+4}
$$

is positive at each sample and nonpositive at the boundary of its sign region in the closed ball. Distinct patterns yield distinct interior critical points. The leading term of derivative $j$ is a nonzero scalar times $x_j^{2mD_0+3}$. Reduction by total degree modulo the derivatives spans the quotient by monomials with each exponent below $2mD_0+3$. Evaluation onto any finite set of distinct critical points is surjective by polynomial interpolation. This bounds the number of patterns by $(2mD_0+3)^p$, also valid for zero parameters.

Including all $\ell$, at most $\exp(O(d\log n))$ bins occur. In a fullest bin subtract the member of smallest first entry from the others. This yields (3) with

$$
\log|S|\ge n\log n-O(n)-O(d\log n)=n\log n-O(n). \tag{4}
$$

## 3. A common recurrence

Write $R_t=\mathbb Q[X,Z]_t$ in this section only, zero for negative $t$. Identify $x$ with the functional sending $X^iZ^{L-i}$ to $x_i$, and put $I_t(x)=\{P\in R_t:x(PR_{L-t})=0\}$, the left kernel of $H_t(x)$. If $x\ne0$ has first relation $P_x$ of order $\ell$, then

$$
I_t(x)=P_xR_{t-\ell}\qquad(\ell\le t,\ t+\ell\le L+1). \tag{5}
$$

Indeed if $Q\in I_t(x)$ is not a multiple, write $D_1=\gcd(P_x,Q)$, $e=\deg D_1<\ell$. The sum $P_xR_{L-\ell}+QR_{L-t}$ equals $D_1R_{L-e}$. The intersection consists of multiples of $P_xQ/D_1$ of dimension $L-\ell-t+e+1\ge0$, so the sum has dimension $L-e+1$. This puts $D_1$ in $I_e(x)$, a contradiction.

Take $x\in V$ of maximal first order $k\le d$ among nonzero vectors and normalize $P=P_x$ to primitive integer coefficients with positive leading sign after $Z=1$. Then $H_k(x)$ has rank $k$, left kernel generated by $P$, and right kernel $PR_{L-2k}$ by (5). For $y\in V$ the maximal minors of $H_k(x+sy)$ vanish identically, since lower-order relations can be multiplied up to degree $k$. By constant row and column changes reduce $H_k(x)$ to an identity block of size $k$ and zeros. The linear coefficients of minors adjoining the last row and any remaining column say $P^\top H_k(y)w=0$ for every right-kernel vector $w$. Thus $P^2\in I_{2k}(y)$.

Here $3k\le L+1$. Equation (5) gives $P_y\mid P^2$ for every nonzero $y\in V$. Finitely many such divisors up to scaling give annihilator subspaces covering $V$. Over $\mathbb Q$ a finite union of proper subspaces cannot cover $V$, by multiplying their nonzero defining linear forms. Some divisor of degree at most $k$ annihilates all of $V$. Since it annihilates $x$, it is proportional to $P$. This includes relations with terminal zeros. The common relation need not be shortest for every generator.

## 4. Counting the integer rows

Use $P(X,1)$ for evaluation and let $h(P)=\log\mathcal M(P(X,1))$ with $\mathcal M$ the multiplicative Mahler measure. For homogeneous degree $k$,
$\mathcal M(P)\le\|P\|_2\le\|P\|_1\le2^k\mathcal M(P)$.
The first inequality follows by reflecting roots across the unit circle to put them inside, adjusting the leading coefficient to preserve boundary modulus, then applying Parseval. The last follows by multiplying the norms of linear factors. Dehomogenization cannot be constant here since the recurrence would force $a_0^*=0$.

Let $W$ be spanned by the rows of $H_{k-1}$ of all generators $a^*,S$, of row length $m=L-k+2$. The coefficient vectors of $X^jP(X,1)$, $0\le j\le L-2k+1$, padded to $m$, are orthogonal to them. The $k$ independent rows for $x$ show $\dim W=k$.

The lattice $\Lambda=W\cap\mathbb Z^m$ has covolume at least $\mathcal M(P)^{L-2k+2}$. Indeed these shifts are independent modulo every prime by primitivity, so their exterior product is primitive. The complementary minors of a lattice basis of $\Lambda$ are proportional over $\mathbb Q$ to these minors, hence an integral multiple up to signs by primitivity. Orthogonalizing the shifts in order gives $P$ times monic polynomials, each of norm at least $\mathcal M(P)$ by multiplicativity.

Set $b_{\max}=\max\{v_0:v\in S\cup\{a^*\}\}$. The generating rows lie in the symmetric convex body

$$
K=\{u\in W:|u_0|\le b_{\max}+1,\quad |u_i-u_0Y^i|\le2/M\}.
$$

Project $(1,Y,\ldots,Y^{m-1})$ to $W$ and use that direction as first axis when nonzero. Perpendicular components are bounded by $2\sqrt m/M$, giving $\operatorname{vol}_k K\le b_{\max}M^{1-k}\exp(O(k\log n))$. At least $|S|$ distinct lattice points lie in $K$. Take $k$ independent generating rows in $K$. Within each coset of their sublattice the translates of their half-open parallelepiped from these points are disjoint in $(k+1)K$. Sum over cosets and divide by the sublattice index to obtain $|S|\operatorname{covol}\Lambda\le(k+1)^k\operatorname{vol}_k K$. Hence

$$
(L-2k+2)h(P)\le\log b_{\max}-(k-1)\log M-\log|S|+O(k\log n). \tag{6}
$$

Use shift zero on the generator attaining $b_{\max}$ and $BF_N=o(\delta)$. Unless there is already an exact zero,

$$
-\log|P(G)|\ge\log b_{\max}+\log M-h(P)-O(k+1). \tag{7}
$$

## 5. Comparing nearby bad indices

For coprime integer polynomials $A,C$ of positive degrees $a,c$, replace the constant column of the Sylvester matrix by evaluation at $G$. Expand on that column and apply Hadamard, using $0<G<1$, to get

$$
1\le c|A(G)|\|A\|_2^{c-1}\|C\|_2^a+
a|C(G)|\|A\|_2^c\|C\|_2^{a-1}. \tag{8}
$$

For an additive size $S_n$ positive on nonconstant factors, weighted averaging gives some irreducible $A\mid P(X,1)$ with
$-\log|A(G)|/S_n(A)\ge-\log|P(G)|/S_n(P)$.
Count multiplicities and use primitive factors with positive leading coefficient. Use ordinary degrees in $S_n$ and upper bound the ordinary degree of $P$ by $k$.

### Proportional windows

Put $\rho=\lim L/n$, $u=\lim d/n$, $x=k/n$, $y=\log b_{\max}/(\lambda n^2)$. By (6),

$$
2-\rho+x-o(1)\le y\le 2+o(1),\qquad
\frac{h(P)}{\lambda n}\le\frac{y-2+\rho-x}{\rho-2x}+o(1)\le\alpha+o(1),\qquad
\alpha=\frac{\rho-u}{\rho-2u}.
$$

Take $\beta=\alpha+4u/15$ and $S_n(A)=u h(A)+\beta\lambda\deg A$. The bound for $S_n(P)/(\lambda n y)$ is affine in $1/y$ at fixed $x$. At the endpoints it is bounded up to $o(1)$ by $\beta x/(2-\rho+x)$ and $[u(\rho-x)/(\rho-2x)+\beta x]/2$. Both increase in $x$. Thus

$$
S_n(P)/(\lambda n y)\le\Gamma+o(1),\qquad
\Gamma=\max\{\beta u/(2-\rho+u),\ u(\alpha+2u/15)\}.
$$

Equation (7) gives a factor with $-\log|A(G)|\ge(1/\Gamma-o(1))n S_n(A)$. At bad indices $n<m\le rn$, choose these factors $A,C$. Since $2^{15}<(729/4)^2$, the common log norm cost in (8) is at most $c h(A)+a h(C)+2ac\log2\le m S_n(A)$ eventually, and likewise at most $n S_m(C)$. For $r=29/20,101/100$ respectively the [exact products](output.txt) $r\Gamma$ are $667/675,15645708/15771875$. Both are below one. The factors must coincide, since otherwise both terms of (8) tend to zero even with their prefactors.

### Full length

Here $d=d_*(n)$. Equations (4), (6), (7) with the cap on $b_{\max}$ give
$h(P)\le\lambda n+(\lambda+o(1))d$ and

$$
-\log|P(G)|\ge(2n-2k+1)h(P)+\lambda nk+n\log n-O(n).
$$

Put $S_n(A)=2d h(A)+(\lambda n+11d)\deg A$. The last bound exceeds $S_n(P)$ by at least $(5/16-o(1))n\log n$ because $11d^2\le(11/16)n\log n$. As $S_n(P)=O(nd)$, the proportional gain is at least $1+1/d$ eventually. Choose a factor with at least that ratio.

For bad $n<m\le n+d/2$, $d_*(m)=d+o(d)$. The common log norm cost in (8) is at most
$d_*(m)h(A)+a[\lambda n+(1.5\lambda+2\log2+o(1))d]$,
below $S_n(A)$ since $1.5\lambda+2\log2<11$. In reverse use $a\le d$ and $h(A)\le\lambda n+(\lambda+o(1))d$ to bound it by $S_m(C)$. The gain of at least $\lambda n/d$ dominates the logarithms of the prefactors. Again the two factors coincide.

If bad indices end, the desired intervals exist. If consecutive bad indices eventually always lie within comparison range, a single factor persists and its values at $G$ tend to zero. Thus it vanishes. Otherwise arbitrarily late gaps after a bad $s$ give the stated intervals. Apply this separately to each row.

## 6. Stabilization

If $F(G)=0$ with primitive irreducible $F$ of degree $t$, each shifted integral pairing with every admissible $z$ has absolute value bounded by
$\|F\|_1(\delta+(25/2)BF_N)=o(1)$.
Thus the first order $k$ is at most $t$. The one-vector version of §4 uses only its own $k$ independent rows, with $b_{\max}=b$ and count one. It gives $h(P)\le(\log b+O_t(\log n))/(L-2t+2)$. If $P$ and $F$ are coprime, (7) and (8) bound one by
$\exp(-\log b-\log M+O_F(h(P)+1))=o(1)$.
This is uniform even at full length. Thus $F\mid P(X,1)$ and $k\le t$ forces equality up to normalization. The fixed recurrence excludes the second alternative.
