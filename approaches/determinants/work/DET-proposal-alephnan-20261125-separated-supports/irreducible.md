# Irreducible polynomials with an exponential primitive-height bound

Use the positive measures $\mu,\nu$ from [the moment construction](roots.md);
their masses are $1,G$, respectively. On $\mathbb Q[t]$ put
\[
 L_X(H)=H(-1)X+\int_0^1\frac{H(t)-H(-1)}{1+t}\,d\mu(t),
 \qquad L_G(H)=\int H\,d\nu.
\]
Fix $r\ge1$. Choose positive integers $n_1\le\cdots\le n_r$, allowing
repetitions. Write $H_i(t)=T_{n_i}(2t-1)$,
$a_i=H_i(-1)=T_{n_i}(-3)$, and $b=2\log(3+\sqrt8)$.
Let $B$ be a positive definite integer symmetric $r\times r$ matrix
whose characteristic polynomial modulo 2 is irreducible of degree $r$.
Such a fixed $B$ exists in every rank, as shown below. Define
\[
 J(X)=\det\big(\operatorname{diag}(L_X(H_i^2))+B\big),\qquad
 F(X)=J(X)/\prod_i a_i^2,\qquad P(X)=qF(X),
\]
where $q$ is the least positive denominator making the monic $F$ integral
after multiplication. Then $P$ is primitive with positive leading
coefficient.

**Theorem 3 (proved here).** For every such profile, $P$ is irreducible in
$\mathbb Q[X]$ of exact degree $r$, squarefree, and has all roots real and
strictly less than $G=L(2,\chi_{-4})$. If
$\delta_1\ge\cdots\ge\delta_r$ are the positive distances of these roots to
$G$, then
\[
 c_B |a_i|^{-2}\le\delta_i\le C_B |a_i|^{-2},\qquad
 -\log\delta_i=b n_i+O_B(1) \quad (1\le i\le r).
 \tag{8}
\]
Put $D_m=\operatorname{lcm}(1,3,\ldots,4m-1)$ and $N=\sum_i n_i$. The
actual primitive leading coefficient satisfies
\[
 q\ \bigm|\ \prod_i \big[a_i^2\,\operatorname{den}\big(L_0(H_i^2)\big)\big],
 \qquad q\le\prod_i a_i^2 D_{n_i}^2,\qquad
 \log q\le (b+8)N+o_r(N)
 \tag{9}
\]
as $N\to\infty$ with fixed $r$. In particular, every conjugate of a single degree-$r$ algebraic number
can approach $G$ at an individually chosen rate (8), while its primitive
polynomial has height $\exp(O_r(N))$. The irreducibility, height and
root estimates apply to the same primitive integer polynomial.

**Proof.** First, $H_i$ is an integer polynomial and is identically one
modulo 2. Indeed $2t-1\equiv1$ and $T_n(1)=1$. Hence $a_i$ is odd,
and monic division shows $(H_i(t)^2-a_i^2)/(1+t)$ has all coefficients
even. Every moment $\mu_k=(2k+1)^{-2}$ is 2-integral. Thus
$L_X(H_i^2)\equiv X$ in $\mathbb F_2[X]$. The coefficients of $J$ are
2-integral with odd leading coefficient $\prod_i a_i^2$. The same is
true of its monic normalization $F$. Its denominator $q$ is odd, so the
reduction of $P$ is exactly $\det(XI+B\bmod 2)$. This has degree $r$
and is irreducible. A rational factorization of the primitive $P$ would
give two integer factors of odd leading coefficients by Gauss's lemma, in
contradiction to this reduction. The characteristic-zero polynomial is
also separable.

Let $A=\operatorname{diag}(a_i)$. At $X=G$ the real matrix inside $J$
is $B+\operatorname{diag}(\int H_i^2\,d\nu)$. It lies, in the order of
real symmetric matrices, between $\lambda_{\min}(B)I$ and
$(\lambda_{\max}(B)+G)I$ since $|H_i|\le1$ on the support. The monic
pencil is $XI-GI+E$ with
\[
 E=A^{-1}\big(B+\operatorname{diag}(\int H_i^2\,d\nu)\big)A^{-1}.
\]
Thus $E$ is positive definite. Its ordered eigenvalues $\delta_i$ are
between the corresponding ordered eigenvalues of
$\lambda_{\min}(B) A^{-2}$ and $(\lambda_{\max}(B)+G) A^{-2}$ by
Courant–Fischer. Since $|a_i|$ are nondecreasing and
$2|a_i|=(3+\sqrt8)^{n_i}+(3+\sqrt8)^{-n_i}$, this gives (8).

The quotient defining $L_0(H_i^2)$ has degree $2n_i-1$, so its
denominator divides $D_{n_i}^2$. Multiplying row $i$ by the actual
denominator $d_i=\operatorname{den}(L_0(H_i^2))$ makes that row
integral in $\mathbb Z[X]$. The resulting determinant has leading
coefficient $\prod_i d_i a_i^2$; division by its content proves (9).
For the asymptotic constant use
$\log\operatorname{lcm}(1,\dots,k)=k+o(k)$, the usual Chebyshev-function
form of the prime number theorem. Removing powers of 2 changes this
logarithm by $O(\log(k+2))$. Fixed $r$ makes the error $o_r(N)$ also
when some indices remain bounded. $\square$

## Choosing the matrix in every rank

Take the field $\mathbb F_{2^r}$ and an element $\alpha$ of degree $r$.
The trace pairing $\langle x,y\rangle=\operatorname{Tr}(xy)$ is
nondegenerate by separability. It is nonalternating since
$\operatorname{Tr}(x^2)=\operatorname{Tr}(x)$ and trace is surjective.
Every nondegenerate, nonalternating symmetric form over $\mathbb F_2$
has an orthonormal basis. Here is an induction. The function
$v\mapsto\langle v,v\rangle$ is a nonzero linear functional,
represented by a unique vector $w$ under the form. In dimension at least
two, at least two vectors have norm one. Choose one, $v$, different
from $w$. Its orthogonal complement is nondegenerate. If it were
alternating, its hyperplane would equal $w^\perp$, forcing $v=w$.
It therefore contains a norm-one vector and induction applies. The
one-dimensional case is immediate.

Multiplication by $\alpha$ is self-adjoint for this form, hence symmetric
in an orthonormal basis. Its characteristic polynomial is the degree-$r$
minimal polynomial of $\alpha$. Lift the entries symmetrically to
integers, using positive off-diagonal representatives $1$ or $2$.
Adding sufficiently large even integers to the diagonal makes the
lift strictly diagonally dominant with positive diagonal entries,
hence positive definite. This constructs the required $B$.

## A test for surviving prime factors of the leading coefficient

Write $L_0(H_i^2)=u_i/d_i$ in lowest terms with $d_i>0$. At a rational
prime $p$, set $S=\{i:p\mid d_i\}$ and $T=[r]\setminus S$. Modulo $p$,
row $i\in S$ of the integer polynomial matrix after row clearing has
only the nonzero constant entry $u_i$ in column $i$. Its determinant
is therefore $\prod_{i\in S}u_i$ times the determinant of the principal
submatrix on $T$. If $p\nmid a_j$ for every $j\in T$, that submatrix
has nonzero leading coefficient $\prod_{j\in T}d_j a_j^2$ modulo $p$.
The determinant consequently has content prime to $p$, and
\[
 v_p(q)=\sum_i (v_p(d_i)+2v_p(a_i)).
 \tag{10}
\]
This remains valid for empty $S$ or $T$. Thus removing a small-prime
denominator factor from the primitive leading coefficient requires a
prime divisor of an exterior Chebyshev value in a complementary row.
The converse need not hold. The replay gives the exact row multipliers,
raw leading coefficient and content in its finite cases.


## Bounded rational diagonal corrections

A bounded, index-dependent correction changes the primitive cost. Write
$u_i=L_0(H_i^2)$ and choose the smallest **even** integer $z_i\ge u_i$.
Replace $B$ in $J$ by $B+\operatorname{diag}(z_i-u_i)$. The added
diagonal lies in $[0,2)$ entrywise. Thus (8) still holds with the
upper constant increased by two. The resulting integral pencil is
$\operatorname{diag}(a_i^2X+z_i)+B$ and still reduces to $XI+B$ modulo
two. It has the same irreducibility and one-sided root conclusions.
Its actual primitive leading coefficient divides $\prod a_i^2$, and
its primitive value satisfies $0<P(G)\le(\lambda_{\max}(B)+G+2)^r$
on every profile. In fact the real raw determinant has this upper
bound and primitive normalization only divides an integral content.
The prime-window lower bound concerns the fixed integral $B$ in
Theorems 3–4. To use (15) or (16) after rational rounding requires a
further strict improvement in the primitive height. The construction
makes all rounding decisions from rational moments.
