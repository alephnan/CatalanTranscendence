# Quantitative residue coverage

Use the [integer digits (11) and rational rows (9)](lattice.md).
Fix integers $d\ge1$, $N\ge h\ge1$, $q\ge2$ and put $r=d+1$.
The following set is defined by finite rational arithmetic,
$$
     \mathcal P(d,h,N,q)
        = \{a\bmod q:\ a\in\mathcal S_{d,h,N}\cap\mathbb Z^r\}
        \ \subseteq\ (\mathbb Z/q\mathbb Z)^r .                     \tag{13}
$$
We take the actual residues, without closing under addition.
At fixed $d,h,q$ the sets increase with $N$ by zero padding.
Write $T=W_N$, $\epsilon=(h+1)^3 F_h$ as in (8). In particular
$T\ge1$, $0<\epsilon<1$, and $T\to\infty$ at fixed $h$.

## 1. The two directions at finite size

For $P(X)=\sum_{i=0}^d p_i X^i\in\mathbb Z[X]$ set
$H(P)=\max_i |p_i|$, $\|P\|_1=\sum_i|p_i|$, and
$p\cdot u=\sum_i p_i u_i$ for any residue vector $u$.

**Proposition.** If $u\in\mathcal P(d,h,N,q)$, every $P$ with
$p\cdot u\not\equiv0\bmod q$ satisfies
$$
      512T |P(G)|+8192\epsilon \sum_{i=1}^d|p_i|\ \ge\ 1.             \tag{14}
$$
If $u\notin\mathcal P(d,h,N,q)$, there is a primitive integer
$P$ of degree at most $d$, with positive leading coefficient,
such that $p\cdot u\not\equiv0\bmod q$ and
$$
             H(P)\le 4rq/\epsilon,\qquad |P(G)|\le rq/T.             \tag{15}
$$
The second inequality permits zero.

The first assertion follows from (12) since
$\sum_i p_i a_i$ is a nonzero integer. For the second we
include a transference argument to track which congruence fails.
The distinction matters even for $q=2$.

### A lattice lemma

Let $L$ be a full lattice in $\mathbb R^r$, and let $y$ be a
real vector. Use the Euclidean norm. If $L+y$ misses the
closed unit ball, there exists a vector $v$ of the dual lattice
$L^*=\{v:v\cdot L\subseteq\mathbb Z\}$ with
$$
                    |v|\le r,\qquad v\cdot y\notin\mathbb Z .
$$

For $s>0$ periodize the Gaussian,
$$
  \Theta_s(y)=\sum_{z\in L} e^{-\pi s^2 |z+y|^2}
    =\frac{1}{s^r\det L}
       \sum_{v\in L^*} e^{-\pi |v|^2/s^2}\cos(2\pi v\cdot y).        \tag{16}
$$
Here $\det L$ is positive covolume. To verify the equality,
integrate the left side against each character of a fundamental
parallelepiped, then unfold over its translates. The resulting
integral separates into one-dimensional Gaussian transforms.
At scale one the transform has value one at zero by squaring
the integral and using polar coordinates. Differentiation under
the integral and integration by parts give $g'(t)=-2\pi t g(t)$.
Scaling and pairing opposite frequencies gives (16). All Gaussian
sums converge absolutely, locally uniformly in the shift.
For uniqueness, the difference of the two continuous periodic
functions has all Fourier coefficients zero. In lattice basis
coordinates convolve it with the product of the kernels
$k^{-1}|\sum_{j=0}^{k-1}e^{2\pi i jx}|^2$ in the $r$ coordinates.
The convolutions vanish. The kernels have mass one and their mass
outside each fixed neighborhood of zero tends to zero by the
geometric series, so uniform continuity gives the assertion.

Consequently $\Theta_s(y)\le\Theta_s(0)$ and
$\Theta_{s/\sqrt2}(0)\le2^{r/2}\Theta_s(0)$. Take $s=\sqrt r$.
If $L+y$ misses the ball, the original sum yields
$$
    \Theta_s(y)\le e^{-\pi r/2}\Theta_{s/\sqrt2}(0)
       \le \alpha^r\Theta_s(0),\qquad
          \alpha=\sqrt2\,e^{-\pi/2}<1/3 .
$$
On the dual side of (16), the fraction of the mass at zero
shift carried by $|v|>r$ is also at most $\alpha^r$, by the
same estimate on $L^*$ at scale $1/s$ and threshold $r$.
If all the shorter vectors paired integrally with $y$, the
ratio $\Theta_s(y)/\Theta_s(0)$ would be at least
$1-2\alpha^r>\alpha^r$. This proves the lemma.

### Application

Use the invertible linear map
$$
   A(a)=\left(a_0/T,\ (a_1-a_0G)/\epsilon,\ldots,
                       (a_d-a_0G^d)/\epsilon\right).
$$
Set $L=A(q\mathbb Z^r)$ and $y=A(u)$ using any integer lift
of $u$. A point of $L+y$ in the unit ball would give an
integer vector in the inner set of (12), hence a representation
in (13). If $u$ is absent, the lemma supplies
$v=A^{-\mathsf T}p/q$ with $p\in\mathbb Z^r$,
$p\cdot u\not\equiv0\bmod q$ and
$$
     qv=(T P(G),\epsilon p_1,\ldots,\epsilon p_d),\qquad |qv|\le rq.
$$
We have $(\sum_{i=1}^d G^{2i})^{1/2}<3$ by $G<23/25$, so
$|p_0|\le rq/T+3rq/\epsilon$. Dividing by the coefficient
gcd and normalizing sign can only improve the estimates and
preserves nonvanishing of the pairing modulo $q$. This proves
(15).

## 2. Exact eventual counts

Let $\mathcal P_\infty(d,h,q)=\bigcup_{N\ge h}\mathcal P(d,h,N,q)$.
If $G$ is transcendental, this is the entire residue space
for every $d,h,q$. If $G$ is algebraic of degree $t$ with
primitive minimal polynomial $F(X)=\sum_{i=0}^t f_iX^i$, $f_t>0$,
then for every $h$ with $8192\epsilon\|F\|_1<1$ and **all**
$d,q$ one has
$$
 \boxed{\begin{aligned}
   \mathcal P_\infty(d,h,q)
     &=\{u:\ \sum_{i=0}^t f_i u_{i+j}\equiv0\bmod q
                             \quad(0\le j\le d-t)\},\\
   |\mathcal P_\infty(d,h,q)|&=q^{\min(t,d+1)} .
 \end{aligned}}                                                     \tag{17}
$$
There are no equations if $d<t$.

Indeed, absence at every cutoff supplies a bounded-height
polynomial by (15) at every $N$. A single such nonzero polynomial
recurs infinitely often at fixed $d,h,q$, so it vanishes at
$G$. This is impossible for transcendental $G$. In the algebraic
case every such polynomial is an integer polynomial multiple of
$F$. To see integrality, clear the least positive denominator of
the rational quotient. Reduction at any prime dividing it would
make a product of two nonzero polynomials vanish in a polynomial
ring over a field. Hence any residue satisfying all the displayed
equations is attained, even without the bound on $\epsilon$.
The reverse inclusion follows by applying (14) to $X^j F$.
That argument also shows that the integer sums before reduction
vanish exactly.

For each prime dividing $q$ the consecutive monomial multiples
of $F$ are linearly independent over the residue field, by
primitivity. If $d\ge t$, some square minor of the full row
size $d-t+1$ is therefore a unit modulo the corresponding
prime power. The map of equations is surjective there.
Chinese remaindering proves surjectivity modulo $q$ and gives
the stated cardinality. This covers composite moduli without
a leading-unit assumption. In particular parity alone gives
$2^{\min(t,d+1)}$ eventually for an algebraic $G$.


## 3. One integer in place of the rows

For $h\ge2$ define a second finite set $\mathcal C(d,h,N,q)$.
Take $u$ modulo $q$. Require just one integer $b$ with
$$
 \begin{gathered}
   |b|\le T,\qquad b\equiv u_0\bmod q,\\
   \operatorname{dist}(b R_N^i-u_i,q\mathbb Z)\le\epsilon/2
                            \quad(1\le i\le d).                     \tag{18}
 \end{gathered}
$$
Here distance is the absolute distance to a nearest multiple.
If $R_N=A/D$ in lowest terms with $D>0$, these are centered
remainders of $b A^i-u_i D^i$ modulo $qD^i$ of magnitude at
most $\epsilon D^i/2$.

The set $\mathcal C$ contains all residues from the integer
points of $\mathcal B_d(T,\epsilon/32)$ and is contained in
$\mathcal P$. In fact
$$
   T|R_N^i-G^i|\le (25/2)T F_N\le (25/2) F_h
            \le (25/54)\epsilon
$$
by (1), (8) and $h\ge2$. Since $25/54+1/32<1/2$, both
inclusions follow by the triangle inequality and (12).
Thus (14) also holds for $\mathcal C$. Absence from either set
gives the following common form of (15), by applying the
lattice lemma with inner width $\epsilon/32$,
$$
       p\cdot u\not\equiv0\bmod q,\qquad
       \|P\|_2\le 160rq/\epsilon,\qquad |P(G)|\le rq/T .              \tag{19}
$$
Here $\|\cdot\|_2$ is the Euclidean coefficient norm. Indeed
the nonconstant coefficients together have norm at most
$32rq/\epsilon$ and the constant coefficient has magnitude
at most $rq/T+96rq/\epsilon$. This proof also applies to
absence from the residues of the inner strip itself.
The Euclidean bound matters when $d$ grows.
