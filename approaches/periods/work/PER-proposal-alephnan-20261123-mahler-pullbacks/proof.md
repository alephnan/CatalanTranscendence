# Algebraic independence of the powered inverse tangent integrals

Let

$$
T(w)=\sum_{n\ge0}\frac{(-1)^n w^{2n+1}}{(2n+1)^2}.
$$

The series converges absolutely at $w=1$, where $T(1)=G=L(2,\chi_{-4})$.
In particular the rational substitution $R(z)=z/(1-z)$ gives a function with
rational Taylor coefficients whose value at $1/2$ is $G$. A direct use of
Mahler's method would require a functional equation relating this function to
its values at powers of the variable.

## 1. The obstruction

**Proposition (proved here).** Fix a nonconstant $R\in\mathbb C(z)$ regular at
zero with $R(0)=0$. For every $s\ge1$ and distinct positive integers
$m_1,\ldots,m_s$, the germs $F_j(z)=T(R(z^{m_j}))$ are algebraically
independent over

$$
K=\mathbb C(z)(\log h_1(z),\ldots,\log h_\ell(z))
$$

for every finite list of nonzero rational functions $h_\nu\in\mathbb C(z)$,
including the empty list. Choose branches at a common ordinary point in a
punctured neighborhood of zero. Equivalently, for every nonzero polynomial
$P\in K[X_1,\ldots,X_s]$, the germ $P(F_1,\ldots,F_s)$ is nonzero.

Taking $m_j=k^{j-1}$ rules out every such polynomial functional equation for
each integer $k\ge2$. This includes the usual linear Mahler equation over
$\mathbb C(z)$. The proposition concerns functions before evaluation.

**Proof.** Write $d=\operatorname{ord}_0 R>0$, $R_j(z)=R(z^{m_j})$ and

$$
S(z)=\frac{1+iR(z)}{1-iR(z)},\qquad S_j(z)=S(z^{m_j}).
$$

Here $\operatorname{ord}_a$ counts a zero positively and a pole negatively.
Choose $\log S_j(0)=0$. Differentiation of the convergent series gives
$wT'(w)=\arctan w$, so on this branch

$$
dF_j=\frac{1}{2i}\log S_j\,d\log R_j. \tag{1}
$$

Remove from the complex plane zero and the finitely many zeros and poles of
the $R_j,S_j,h_\nu$. On its universal cover the logarithms have branches and
(1) continues each $F_j$ by integration. Coefficient denominators in a
putative polynomial relation can first be cleared, so the relation continues
along these paths as a meromorphic identity.

**The divisor matrix has full column rank.** Use a row for every finite
$a\ne0$ where some $S_j$ has a zero or pole. Its entries are
$e_{aj}=\operatorname{ord}_a S_j$. A rank defect would give a nonzero
integer kernel vector $(b_j)$, since all the entries are integers.
The rational function $\prod_j S_j^{b_j}$ would have no finite zeros or
poles and value one at zero, hence would be identically one. Thus
$\sum_j b_j\log S_j=0$ near zero with the chosen branches. If
$R(z)=c z^d+O(z^{d+1})$, $c\ne0$, then $\log S(z)$ has first term
$2ic z^d$. The smallest $m_j$ with $b_j\ne0$ contributes the unique term
of degree $d m_j$ in the sum at its lowest order, a contradiction.
This argument allows distinct columns to have zeros and poles at the same
points.

**Two loops give constant translations.** For continuation $M_\gamma$ around
a based loop, let $u_j,v_j$ be the winding numbers of $R_j,S_j$ about zero
along the loop. Put $H_j=\log R_j$ at the base point. Equation (1) gives

$$
M_\gamma H_j=H_j+2\pi i u_j,\qquad
M_\gamma F_j=F_j+\pi v_j H_j+c_{\gamma j}
$$

with $c_{\gamma j}$ constant in $z$. Indeed the differential of the second
increment is $\pi v_j\,d\log R_j$. Take positively oriented based loops
around zero and around $a$, with continuation operators $M_0,M_a$.
For the first loop $u_j=d m_j$, $v_j=0$. For the second $v_j=e_{aj}$.
Comparing $M_0M_a$ and $M_aM_0$, acting on germs with the rightmost
operator first, shows their commutator acts by

$$
M_0M_aM_0^{-1}M_a^{-1}F_j
  =F_j+2\pi^2 i\,d m_j e_{aj}. \tag{2}
$$

The constants $c_{\gamma j}$ cancel. Every $\log h_\nu$ changes by an
additive constant along a loop, so each commutator fixes $K$.

Choose $s$ independent rows. Their translation vectors in (2) are still
independent, since each column was multiplied by a nonzero scalar. Let $B$
be the invertible matrix with these vectors as columns. If $P(F)=0$, then
$P(F+B n)=0$ as germs for all $n\in\mathbb Z^s$ by repeating or inverting
the loops. Over the field of meromorphic germs, $P(F+B X)$ is a nonzero
polynomial because the affine change of variables is invertible. A polynomial
vanishing on the entire integer grid is zero by the univariate root bound,
applied to one variable at a time. This contradiction proves the proposition.

**Literature comparison (source statement checked).** Bell, Coons and
Rowland, arXiv:1210.2070v2, equation (2) and Theorem 1 (Bézivin), give an
independent check of the ordinary linear case. Their hypotheses are a formal
complex power series satisfying a linear $k$-Mahler equation with polynomial
coefficients, $k\ge2$, and a homogeneous linear differential equation with
polynomial coefficients. The conclusion is rationality. Here the
$\mathbb C(z)$-span of $1,\log S,T(R)$ is stable under differentiation by
(1), so $T(R)$ is D-finite. Equation (2) above with $s=1$ gives a nonzero
translation, precluding rationality. The proof by loops covers arbitrary
polynomial degree and the logarithmic coefficient field directly. [Bell, Coons and Rowland, v2](https://arxiv.org/pdf/1210.2070v2)

For the classical dilogarithm, Hain gives the two generator matrices for
continuation on the plane punctured at $0,1$ in Proposition 2.2. Here the
additional ingredient is the full rank of the divisors of the powered
rational functions. [Hain, *Classical Polylogarithms*, v2, §2](https://arxiv.org/pdf/alg-geom/9202022v2)

## 2. A check at the Catalan value

For $F(z)=T(z/(1-z))$, the zeros and poles of $S$ are $(1+i)/2$ and
$(1-i)/2$, respectively. Write $b_j=\operatorname{Im}(1+i)^j$.
The logarithm in (1) divided by $2i$ is $\sum_{j\ge1} b_j z^j/j$ and
$d\log R=dz/[z(1-z)]$. Thus $F$ is holomorphic for $|z|<1/\sqrt 2$
and its coefficients have two exact formulas, for $n\ge1$,

$$
a_n=[z^n]F(z)=\frac1n\sum_{j=1}^n\frac{b_j}{j}
   =\sum_{0\le 2r\le n-1}
      \frac{(-1)^r}{(2r+1)^2}\binom{n-1}{2r}.
$$

The last formula follows by expanding $(z/(1-z))^{2r+1}$ in the original
series. The series branch at $1/2$ agrees with $T(1)$ by continuity along
the real interval from zero. The bound $|b_j|\le2^{j/2}$ gives
$|a_n|\le2^{n/2}$. For every even $N\ge0$,

$$
\left|G-\sum_{n=1}^N a_n2^{-n}\right|
\le(1+\sqrt2)\,2^{-N/2}<3\,2^{-N/2}.
$$

For a check with coincident divisors, take
$R(z)=iz^2(3+z^4)/(1+3z^4)$. It has $d=2$ and
$S(z)=((1-z^2)/(1+z^2))^3$. At a primitive $4h$-th root of unity,
$\operatorname{ord}_a S(z^m)$ is zero unless $h\mid m$. If $m/h$ is odd
it is $-3$, and if $m/h$ is even it is $+3$. For example the same point
is a pole for $m=1$ and a zero for $m=2$ when $h=1$. The replay extracts
the orders by exact cyclotomic polynomial division and checks the signed
matrix in (2). [Replay](replay.py) · [Exact output](certificate.txt)

## 3. What survives in the paperfolding representation

There is a related function with an actual Mahler equation. For $n=2^j b$
with $b$ positive and odd put $u_n=\chi_{-4}(b)$ and define

$$
U(z)=\sum_{n\ge1}u_n z^n,\qquad
V(z)=\sum_{n\ge1}\frac{u_n}{n^2}z^n.
$$

**Source statement checked.** Sebbar's Lemma 7.2 and Theorem 7.3 identify
these signs and give $U(z)-U(z^2)=z/(1+z^2)$ for $|z|<1$. Separating odd
and even $n$ also proves this identity directly. The same calculation with
the weight $1/n^2$ gives

$$
V(z)-\tfrac14 V(z^2)=T(z),\qquad
V(1)=\frac43 G=\int_0^1 U(x)\frac{-\log x}{x}\,dx .
$$

The endpoint follows either by absolute summation over $j,b$, or by taking
$z\uparrow1$ in the identity for $V$. The moment follows by termwise
integration, justified by $\sum_{n\ge1}|u_n|/n^2<\infty$.
Consequently $\mathbb Q(V(1))=\mathbb Q(G)$, so a proof of algebraicity
or transcendence for this moment transfers to $G$.
[Sebbar, *Paperfolding and modular functions*, B52 (2014), §7](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B52/pdf/B52_006.pdf)

**Corollary (proved here).** For every finite set of distinct positive
integers $m$, the functions $V(z^m)$ are algebraically independent over
the same logarithmic fields as in section 1. In particular the weighted
paperfolding function has no polynomial Mahler equation in any integer
base $k\ge2$.

Suppose there is a relation. Write its exponents as $m=b2^j$ with $b$ odd,
let $D$ be the set of their odd parts, $t=|D|$, and choose $L$ with
$0\le j<L$ for all of them. Set $B=t+1$, $N=BL$. Form $B$ copies of the
relation by substituting $z\mapsto z^{2^{qL}}$ for $0\le q<B$. Each
substitution preserves a nonzero coefficient. Adjoin to $\mathbb C(z)$ all
the finitely many logarithms of rational functions used in these copies,
with their induced branches, and call the resulting field $K'$.

The $q$-th copy imposes a dependence within its block of $tL$ functions
$V(z^{b2^j})$, $b\in D$, $qL\le j<(q+1)L$. The $B$ blocks use disjoint
exponents. Together their functions generate a field over $K'$ of
transcendence degree at most $B(tL-1)=tN-B$, by subadditivity. But this
field contains $T(z^{b2^j})$ for every $b\in D$ and $0\le j<N-1$,
by taking differences of successive weighted functions. Section 1 with
$R(z)=z$ gives $t(N-1)$ algebraically independent elements over $K'$.
This exceeds $tN-B$ because $B=t+1$, a contradiction.

**Source statement checked.** Mendès France and van der Poorten's Theorem 2
applies to any paperfolding sign sequence indexed from $n=1$ and algebraic
$\alpha$ with $0<|\alpha|<1$. It gives transcendence of
$\sum_{n\ge1}u_n\alpha^n$, in particular $U(1/2)$. The moment involves the
different weights $1/n^2$. [Mendès France and van der Poorten, *Bulletin of the Australian Mathematical Society* 24 (1981), Theorem 2](https://doi.org/10.1017/S0004972700007486)

**Open.** An exact identity $V(1)=A+B U(1/2)$ with $A,B\in\mathbb Q$ and
$B\ne0$ would imply that $G$ is transcendental. This target also covers
finite rational affine formulas in the values $U(2^{-2^j})$, $j\ge0$,
whenever the sum of their coefficients is nonzero. Each value differs from
$U(1/2)$ by an explicit rational number by (7.4) of Sebbar, starting with
$U(1/2)-U(1/4)=2/5$. A proposed formula can first be tested with ENC-0001
and the exact error bound $2^{-N}$ after $N$ terms of $U(1/2)$. The dyadic
equation itself gives the factor $4/3$ on integration and supplies no such
moment evaluation.
