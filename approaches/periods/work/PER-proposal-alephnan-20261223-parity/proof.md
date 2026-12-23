# Mixed binary labels at the WZ cutoff

## 1. Rate check

Write $G=\sum_{j\ge0}(-1)^j/(2j+1)^2=L(2,\chi_{-4})$ with the primitive odd character modulo four. In the normalization of #177, write $c_j$ for its $b_j$ and put

$$
\begin{aligned}
W_j&=580j^2+976j+411,\qquad R_0=0,\quad c_0=1/450,\\
R_{j+1}&=R_j+W_jc_j,\qquad
\frac{c_{j+1}}{c_j}=\frac{32(j+1)^3(2j+1)}{9(6j+7)^2(6j+11)^2},
\qquad F_j=18(6j+5)^2c_j.
\end{aligned}
$$

Take $h=n,\ q=n+1,\ N=2n^2,\ Y=R_N=A/D$ in lowest terms with $D>0$. The original prescribed degree is $n$. Define

$$
\epsilon=q^3F_n,\qquad
T=2^{\left\lfloor\log_2(F_nq^4/(F_N(N+1)^4))\right\rfloor},\qquad
B=\lfloor T/q^2\rfloor,\qquad M=\left\lceil 2/(qF_n)\right\rceil,\qquad \delta=1/M .
$$

Here $B$ caps a scalar. The common denominator in #177 has a different meaning. With $\lambda=\log(729/4)$, the exact ratio
$e^\lambda F_j/F_{j-1}=(1-1/(2j))(1-1/(36j^2))^{-2}$ gives
$F_j\asymp e^{-\lambda j}/\sqrt{j+1}$ by summing logarithms. In natural logs this yields

$$
\log M=\lambda n-\tfrac12\log n+O(1),\quad
\log B=2\lambda n^2-\lambda n-\tfrac{11}2\log n+O(1),\quad
BF_N=O(\delta n^{-7}).
$$

The homogeneous supply is large. We need a difference of two short digit vectors with an **odd** pairing, at unbounded label index. Our dual polynomials of degree at most $n$ cost at most $\lambda n+C$ in log Euclidean norm with $C=\log176$ and gain at least $2\lambda n^2-\lambda n-O(\log n)$ in negative log value. The leading $2\lambda n^2$ cancels in the common-divisor estimate. Even at a gap of two indices we retain $2(\lambda-C)n>0$ before logarithmic errors. Proceed with the dichotomy. This margin does not eliminate the fixed factor.

| $n$ | $N$ | $\log D/N$ | $\log B/N$ | $\log(B/M^n)$ |
|---:|---:|---:|---:|---:|
| 8 | 128 | 12.090260 | 4.768962 | 276.979 |
| 17 | 578 | 12.241323 | 5.020712 | 1402.546 |
| 34 | 2312 | 12.293340 | 5.119378 | 5839.446 |

The [replay](replay.py) uses exact integers for all decisions. Logarithms here are for display.

### Diagonal identity

Here is a direct check of the input from Kh. Hessami Pilehrood and T. Hessami Pilehrood, [proof of Theorem 3 and Corollary 2](https://dmtcs.episciences.org/articles/504/download#page=10), at parameter zero with both steps divided by four. Take horizontal and vertical increments

$$
f(j,k)=\frac{(-1)^{j+k}16^j(j!)^2(2j)!}{\prod_{i=0}^{2j}(2k+2i+1)^2},\qquad
g(j,k)=f(j,k)\frac{40j^2+56j+19+24jk+16k+4k^2}{2(2k+4j+3)^2}.
$$

The ratios to $f(j,k)$ at $(j+1,k)$ and $(j,k+1)$ are
$-32(j+1)^3(2j+1)/[(2k+4j+3)^2(2k+4j+5)^2]$ and $-(2k+1)^2/(2k+4j+3)^2$. Substitution gives
$f(j+1,k)-f(j,k)=g(j,k+1)-g(j,k)$.
Thus path sums from $(0,0)$ agree. A horizontal then a vertical step on the diagonal sum to $W_jc_j$, with $f(j,j)=F_j$ by the ratios and first value. At fixed row the vertical boundary steps tend to zero as the column tends to infinity. The horizontal tail alternates with decreasing magnitude and first ratio $-1/9$. Hence

$$
\tfrac89 F_j\le G-R_j=\sum_{k\ge j}f(j,k)\le F_j .
$$

In particular $R_1=137/150$ gives $0.9<Y<G<23/25$. The bound $i(23/25)^{i-1}\le25/2$ follows by summing the first $i$ terms of a geometric series.

## 2. What a pair must do

Legendre's formula gives $\nu_2(c_j)=8j-3s_2(j)-1$, where $s_2$ is the sum of binary digits. These valuations increase strictly and every $W_j$ is odd. Thus $\nu_2(R_v-R_u)=\nu_2(c_u)$ for $0\le u<v$, and $2\parallel\operatorname{den}(R_v)$. Write $D_u=\operatorname{den}(R_u)$. Clearing denominators in $0<R_v-R_u<F_u$ gives
$\log(D_uD_v)\ge(\lambda+8\log2)u-O(\log(u+2))$.
For $u=2n^2,\ v=2(n+1)^2$ this exceeds $\log(4B_nB_{n+1})$ eventually because $8\log2>\lambda$. Consequently

$$
\mathcal J=\{n:D>2B\}
$$

has gaps at most two from some point on.

For integers $z_0=b,\ldots,z_L$, let $u_i=Dz_{i+1}-Az_i$ for $0\le i<L$, and $H=\lfloor(D-A)/M\rfloor$. Call this a short chain when $|b|\le B$ and all $|u_i|\le H$. For $v\in\{0,\ldots,H\}^L$ define

$$
\kappa(v)=-\sum_{i=0}^{L-1}v_iD^i A^{-1-i}\pmod{D^L}.
$$

A pair $v^+,v^-$ is short if its keys have cyclic distance at most $B$. When $D^L>2B$ their centered difference $b$ and $u=v^+-v^-$ determine an integral chain. Expand $D^L z_L$ to get precisely this congruence. Reduction modulo $D^j$ and cancellation of $A^{L-j}$ give integrality at $j$. Conversely split the digits of any short chain into positive and negative parts. For $n\in\mathcal J$, even the first signed digit determines at most one chain since $b\equiv-A^{-1}u_0\bmod D$ and $2H<D$ eventually. The split need not be unique if overlap is allowed. Geometric summation gives

$$
|z_i-bY^i|\le(1-Y^i)/M<\delta,\qquad 1\le i\le L. \tag{1}
$$

Over $\mathbb F_2$ put $Q_k(X)=\prod_{j=1}^k(X^{2^j}-X)$, $m_k=2^{k+1}-2$, and $K(L)=\max\{k\ge1:m_k+k\le L\}$ with empty maximum zero. Label $v$ by $\ell_k(v)=\sum_i [X^i]Q_k\,v_i\bmod2$ for $1\le k\le K(L)$. A pair **mixes** $k$ if its two labels differ. Since $A$ is odd and $D$ even, $u_i\equiv z_i\bmod2$ and mixing means precisely $\langle Q_k,z\rangle=1$.

Each irreducible of degree $a\le k$ occurs $\lfloor k/a\rfloor$ times in $Q_k$, by Frobenius orbits and separability. Thus every nonzero polynomial of degree at most $k$ divides $Q_k$. A row relation $f$ on $H_k(z)$ modulo two kills all shifts through $L-k$. Multiplying by $Q_k/f$ would kill $\langle Q_k,z\rangle$ since $m_k\le L-k$. This covers terminal zero coefficients. Mixing forces rank $k+1$.

### From a Hankel minor to an actual row

Write $H_d(z)=(z_{i+j})_{0\le i\le d,\ 0\le j\le L-d}$. Suppose $|z_0|\le B$ and $|z_i-z_0Y^i|<\delta$ for $1\le i\le L$. If $d\le n$, $2d\le L$ and $H_d$ has row rank $d+1$ over $\mathbb Q$, take independent columns as a square matrix $V$. Each column $v$ has $|v_0|\le B$ by integrality and $|v_i-v_0Y^i|<2\delta$. For any $w\in\mathbb Z^{d+1}$ take $x=V^{-1}w$ over $\mathbb Q$ and round $x/q$ coordinatewise to an integer vector $m$. Then $a=w-qVm=V(x-qm)$ satisfies

$$
a\equiv w\pmod q,\qquad |a_0|\le q(d+1)B/2\le T/2,\qquad
|a_i-a_0Y^i|\le q(d+1)/M\le\epsilon/2 .
$$

No inverse modulo $q$ is required. For $w=e_d$, the error at $G$ is at most $\epsilon/2+(25/2)TF_N=o(1)$. Thus unbounded $d$ along such hits meets all three quantifiers of #193's `UnboundedRows` simultaneously, with Lean scalar $a_0$ and integer coefficients $(a_i-[i=d])/q$. At $d=n$ this also supplies (22) of #177. The smaller degrees used below suffice only for the first implication. Pairing the last $t+1$ entries with a hypothetical fixed degree-$t$ relation at $G$ would give an integer congruent to its leading coefficient modulo $q$, of absolute value $o(1)$.

## 3. Theorem 1 · simultaneous mixing or a fixed recurrence

Exactly one alternative holds.

- **I.** Some primitive irreducible integer $F$ of positive degree $t$ vanishes at $G$. Every sufficiently late short chain satisfies this recurrence at every available shift. At $L=n$ on $\mathcal J$ exactly $2^t$ chain parity vectors occur eventually.
- **II.** At arbitrarily large $n\in\mathcal J$, with $L=n$, **one** short pair mixes all but at most two of $1,\ldots,K(n)$. Its chain has $\lfloor B/M^n\rfloor\le b\le B$ and the leading Hankel determinant of order $\lfloor n/2\rfloor+1$ is odd.

If $F(G)=0$, every shifted integral pairing has magnitude at most
$\|F\|_1(\delta+(25/2)BF_N)=o(1)$ and hence vanishes eventually. Primitivity leaves a nonzero reduction even if the degree drops. Therefore all eligible $k\ge t$ have matching labels. This proves exclusivity. We establish the exact count below. The [comparison argument](comparison.md) completes existence of the alternatives and gives a longer window separately.

## 4. Representing a subspace by actual chains

Let $s=L+1$ and define the real linear map

$$
Jz=\left(z_0/B,\ \left(M(z_{i+1}-Yz_i)/(1-Y)\right)_{0\le i<L}\right),\qquad
\Lambda=J\mathbb Z^s .
$$

Call $P\in\mathbb Z[X]$ of degree $\le L$ small when its coefficient column $p$, padded with zeros, satisfies $\|J^{-T}p\|_2\le2\sqrt s$. Let $U$ be their rational span and $E$ the binary span of their reductions.

**Cube lemma.** For every $w\in E^\perp$ there are at least
$\tfrac12(4/\pi^2)^s B((1-Y)/M)^L$
integer chains $z\equiv w\bmod 2$ with $\|Jz\|_\infty<1$.

On $[-1/2,1/2]^s$ take $f(x)=\prod_i\cos(\pi x_i)$, extended by zero, and periodize to $f_0$ over $2\Lambda$. With Lebesgue measure on a period cell,
$\int|\nabla f_0|^2\le\pi^2s\int f_0^2$. Indeed for each pair of translates integrate by parts on the first cube. Its interior contributes $\pi^2s$ times the overlap, and the outward derivative is nonpositive against the other nonnegative translate. The continuous zero extension has the indicated weak first derivatives. Unfolding and summing gives the inequality.

Parseval at frequencies $J^{-T}p/2$ shows that at most $1/4$ of the squared mass has frequency length $>\sqrt s$. Translation by $Jw$, for any integral lift, fixes every lower frequency by $(-1)^{p\cdot w}=1$. Its autocorrelation is at least
$\frac12\int f_0^2\ge(2/\pi)^{2s}/(2\operatorname{covol}(2\Lambda))$
by Cauchy–Schwarz. Unfolding gives a sum of overlaps of $f$ with translates by $Jz$ for $z\equiv w$. Each is at most $\int f^2=2^{-s}$ and vanishes outside the open difference cube. Since $|\det J|=B^{-1}(M/(1-Y))^L$, this proves the claim.

### Dual costs and the exact count in I

For $J^{-T}p=(v_0,\ldots,v_L)$,

$$
P(X)=v_0/B+(X-Y)\frac{M}{1-Y}\sum_{i=0}^{L-1}v_{i+1}X^i .
$$

Thus $|P(G)|\ll\sqrt s/B$ by $BMF_N=O(n^{-7})$ and $\sum G^{2i}<\infty$, and $\|P\|_2\le2\sqrt s(1/B+24M)$. The ratio in §1 gives
$\sqrt n M e^{-\lambda n}\to18/\pi^{3/2}<3.3$
using Wallis' formula and $\prod_{i\ge1}(1-1/(36i^2))=3/\pi$ by the sine product. At $L=n$ we may therefore use $C=\log176<\lambda$ and

$$
\log\|P\|_2\le\lambda n+C,\qquad -\log |P(G)|\ge2\lambda n^2-\lambda n-O(\log n) \tag{2}
$$

for nonzero small $P$ (infinite gain allowed).

If I holds, every small $P$ is divisible by $F$ eventually. Otherwise the nonzero integer resultant is at most $t|P(G)|\|P\|_2^{t-1}\|F\|_2^{\deg P}\le\exp(-2\lambda n^2+O_F(n))$, by expanding the Sylvester determinant in the column replaced by evaluation at $G$ and using Hadamard. Nonzero constants are already excluded by (2). By Gauss' lemma all small forms are integral multiples of $F$. The $n-t+1$ shifted binary equations from $F$ are independent by primitivity. All their solutions lie in $E^\perp$, so the cube lemma realizes every one. Conversely all actual patterns satisfy these equations. This proves the count for **chain** coordinates, including the last.

## 5. Producing one pair with many labels and odd determinant

Homogenize to degree $n$ in $X,Z$, including padded zeros. At $L=n$ set $U_n=U$, $V_n=XU_n+ZU_n$. Call $n\in\mathcal J$ good if $\dim V_n\le5$. Multiplying a nonzero space by both variables increases dimension by at least one by leading degrees after $Z=1$. At a good index $\dim U_n\le4$, hence $\dim E\le4$ by integral minors. Moreover

$$
\dim\big(E\cap\langle Q_1,\ldots,Q_{K(n)}\rangle_{\mathbb F_2}\big)\le2 .
$$

Otherwise row reduction gives three combinations with distinct top degrees $m_i$. Their $X,Z$ multiples have six distinct top powers of $X$ since consecutive $m_i$ differ by at least four. They lift to six independent integral combinations in $V_n$, impossible. The restrictions to $E^\perp$ therefore include at least $K(n)-2$ independent labels. Prescribe one on all of these, giving a nonempty affine space of codimension at most $4+K(n)=O(\log n)$.

Take $d=\lfloor n/2\rfloor$. Projection onto positions $0,\ldots,2d$ cannot increase the codimension, say $c$. There are $\gg2^{d+1}/(d+1)$ monic irreducibles of degree $d+1$ over $\mathbb F_2$, since at most $\sum_{j\le(d+1)/2}2^j$ elements of $\mathbb F_{2^{d+1}}$ have smaller degree. Each of the $2^c-1$ nonzero combinations of the linear left sides, viewed as polynomials of degree at most $2d$, is divisible by at most one such irreducible. Choose an irreducible avoiding them and a root $\alpha$. On the space of vectors $(\phi(\alpha^i))_{0\le i\le2d}$ with $\phi$ a binary linear functional on this field, the equations remain independent. Some nonzero $\phi$ realizes the target since $c<d+1$. The pairing $(x,y)\mapsto\phi(xy)$ is nondegenerate by invertibility of multiplication by nonzero $x$. Its matrix in the power basis is the desired leading Hankel square. Lift the projected vector back to a parity vector $w$.

### Lower scalar bound

Put $U_0=\lfloor B/M^n\rfloor$. The cube lemma gives $\gg(0.032)^nU_0$ chains of parity $w$ since $(4/\pi^2)(1-Y)>0.032$. This exceeds any fixed multiple of $U_0/M$ eventually. If all had $|b|\le U_0$, each would be determined by $b$ by (1). If one projection $(b,z_i)$ spans dimension two, take two independent projected points. Within each coset of their sublattice in $\mathbb Z^2$, translates of their half-open parallelogram fit disjointly in the strip $|b|\le U_0,\ |z_i-bY^i|\le1/M$ dilated by three. Summing and dividing by the sublattice index bounds the count by its area $36U_0/M$.

Otherwise the chains lie on one primitive integer line, since all nonzero chains have $b\ne0$. Its primitive generator $v$ satisfies (1) in the sense of the approximation bound and has Hankel rank at least two by the chosen determinant. Thus some $v_0v_{i+1}-v_1v_i$ is a nonzero integer of size $O(|v_0|/M)$, by expanding (1). Hence $|v_0|\gg M$ and the count is again $O(U_0/M)$. This contradiction and an overall sign choice prove II at every sufficiently large good index.

## 6. A lower bound independent of the choice of branch

**Conditional on (IM).** Suppose $|G-a/v|>v^{-270}$ for all integers $a$ and sufficiently large positive integers $v$ ([Litsey v7, Theorem 1.1](https://hexagonmath.org/pdf/2610.00187v7#page=2)). For all sufficiently large $n$ and each $n\le L\le2n$, short chains realize a binary subspace of dimension at least two, with some $H_1$ of rank two modulo two. No lower scalar bound is imposed here.

Indeed (IM) gives irrationality by taking multiples of a denominator. In particular $D\to\infty$ and $D^{-270}<F_N$, so $D^L>2B$ eventually. Partition the fractional parts of $j(Y,\ldots,Y^{L+1})$, $0\le j\le\lfloor B/2\rfloor$, into $(100M)^{L+1}$ equal boxes. The log population surplus is at least $n\log n-O(n)$. Subtract two indices in one box and their floors to obtain $x_0=b'>0$, $|x_i-b'Y^i|<\delta/100$. If its two consecutive windows of $L+1$ entries were dependent, they would force a geometric progression of reduced slope $a/v=x_1/x_0$, with $v^{L+1}\mid b'$ and $|G-a/v|<2\delta/b'$. This contradicts (IM) since $v\to\infty$ and eventually $L+1\ge270$.

Each window has scalar of absolute value at most $B/2$ and adjacent errors $|z_{i+1}-Yz_i|<2\delta/100$. When dependent modulo two, replace a window in a nonempty even sum by half the sum. Both bounds persist. A fixed nonzero two-column minor halves in absolute value, so this terminates in binary independence. The four subset sums obey the original caps since $4/100<1-Y$. For $L\ge2$ the only nonzero rank-one $H_1$ patterns are the two endpoint unit vectors and the all-ones vector, by considering which row vanishes or whether they agree. No two of these add to the third.

The endpoint vectors alone span a two-dimensional subspace on which every eligible label vanishes. Projection from chain to digit parities can also lose the last coordinate. Unboundedly many distinct chain patterns at $L=n$ along $\mathcal J$, at **any** rate, would rule out I. This last step remains open.
