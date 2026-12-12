# Rank, resultants and primitive size

Use the notation of the [local root theorem](proof.md#3-every-taylor-valuation).
In particular $H(X)=H_0+XH_1$ and $P_n=\epsilon_n d_n\Delta_n$
is the primitive integer polynomial with positive leading
coefficient $a_n$.

## 1. Scalar polynomials and orbits

Use the rational matrix
$$
                 M=-H_1^{-1}H_0 .
$$
It is defined for every general grid by (5), and
$H(X)=H_1(XI_n-M)$ where $I_n$ is the identity. The equation
$H_0 v+H_1 u=0$ therefore has graph $u=Mv$.

**Rank theorem.** Take $T=M$ or its transpose.

* At every size, over any field of characteristic zero and
  for any nonzero scalar polynomial $F$ of degree $h$, even one
  varying with the size, $\dim\ker F(T)\le h$.
* On either subsequence of [§4](proof.md#4-avoiding-every-fixed-polynomial),
  $F(T)$ is invertible for all sufficiently large indices for
  each fixed nonzero polynomial over any number field.
* For $C\ge1$ let $e$ denote the last standard basis vector.
  At every size $H_1^{-1}e$ is cyclic for $M$, and $e$ is
  cyclic for $M^t$. A cyclic vector and its successive images
  through power $n-1$ form a basis.
* Given an $m$-dimensional subspace $V$ and positive lengths
  $h_1,\ldots,h_k$ with sum at most $m$, there are $v_i\in V$
  such that the vectors $T^\ell v_i$, $0\le\ell<h_i$, are jointly
  independent. In any prescribed basis of $V$, one can take
  each coefficient of $v_i$ in $\{0,1,\ldots,h_i\}$.

Indeed the characteristic polynomial is $\Delta_n/\det H_1$
with distinct roots. Diagonalization over a splitting field
proves the first assertion. The second follows from the
fixed-factor theorem, without a bound on the degree of $F$
or the field.

For cyclicity, delete the last row and column, the common
positive-side label $C-1$. If $n>1$, the shortened determinant
has parameters $B,C-1$. For $0\le r<n-1$, its valuation
$\lambda'_r$ from (6) satisfies
$$
 \lambda_r-\lambda'_r=
    2\nu(L-1-r)+5+3\nu(n-1-r)>0,\qquad
 \lambda'_r-\lambda_{r+1}=w_{r+1}-w_r>0.
$$
Thus the two polynomials have no shared root. The same conclusion
holds for $n=1$ with shortened determinant one. The last diagonal
entry of $H(X)^{-1}$, which is
$$
            e^t(XI_n-M)^{-1}H_1^{-1}e,
$$
is the ratio of the shortened to the full determinant and has
all $n$ simple poles. In an eigenbasis each residue is the
product of the corresponding coordinates of this row and
column. Every coordinate is nonzero, so Vandermonde
invertibility proves both cyclicity claims.

For the last assertion, extend scalars to a splitting field
and use an eigenbasis for $T$. Projection onto some $m$
coordinates is an isomorphism on the extended $V$. Choose
disjoint blocks of $h_i$ coordinates there and prescribe
the projection of $v_i$ to be the indicator of block $i$.
On the union of the blocks, the resulting matrix of powers
has invertible Vandermonde blocks. Some minor in the original
basis is consequently a nonzero polynomial in the coefficients
of the $v_i$. Its degree in each individual coefficient of
$v_i$ is at most $h_i$ by multilinearity. Repeated univariate
interpolation shows it cannot vanish on the entire indicated
grid. This proves the assertion over the original field.

These conclusions settle the scalar-polynomial question for
this rational graph. The [weighted version](operators.md)
bounds nullities for polynomial weights in the diagonal
node matrix and gives three tests against the opposite space.
Size control for iterated vectors remains separate. Neither
argument replaces
the [differential-operator theorem of #152](https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/rank.md)
on its different graph.

## 2. The exact resultant at two

For any general grid define
$$
 b(x)=
 \begin{cases}
   1,&x>-1,\\
   0,&x=-1,\\
   -x,&x<-1 .
 \end{cases}
$$
Then
$$
 \nu(a_n)=\sum_{r=0}^{n-1} b(\lambda_r),\qquad
 \nu(d_n)=\nu(a_n)-v_n,\qquad
 \nu(P_n(\eta))=v_0+\nu(d_n).                                      \tag{12}
$$
To see this, the minimum valuation of the coefficients of
a product of polynomials over $\mathbb Q_2$ is the sum of
the minima. Scale each to minimum zero and reduce modulo
two. The product of the reductions is nonzero.
Since $P_n$ is primitive and
$P_n(X)=a_n\prod_r(X-\rho_r)$,
$$
                 \nu(a_n)=-\sum_r\min(0,\nu(\rho_r)).
$$
Use $\nu(\eta)=-1$. When $\lambda_r=-1$ the units
$2\eta$ and $2(\rho_r-\eta)$ add to an even element of
$\mathbb Z_2$, giving $\nu(\rho_r)\ge0$. This includes a
possible root zero. The other cases have unequal valuations,
so (12) follows, using the invariance of the leading
coefficient under translation.

Take the signed grid and $n=12\cdot2^j$, $q=11\cdot2^j$.
Let $0\ne F\in\mathbb Z[X]$ be fixed, of degree $h$, with
leading coefficient $c$. Write
$F(X)=(X-\eta)^e A(X)$ in $\mathbb Q_2[X]$, $A(\eta)\ne0$.
Then for all sufficiently large $j$ the resultant is nonzero and
$$
 \nu(\operatorname{Res}(P_n,F))
  =q\big(h+\nu(A(\eta))\big)+(n-q)\nu(c)
      + e\sum_{r<q}\lambda_r .                                     \tag{13}
$$
In fact, for $r<q$ the distance valuation is at least $j-2$,
so $\nu(F(\rho_r))=e\lambda_r+\nu(A(\eta))$ eventually by
continuity. For $r\ge q$ we have $\nu(\rho_r)=\lambda_r\le-12-5j$.
The leading term of $F$ strictly dominates at those roots once
$j$ is large. The product
$a_n^h\prod_r F(\rho_r)$ has valuation (13), since
$\nu(a_n)=q-\sum_{r\ge q}\lambda_r$ then. This also proves
(13) for a constant $F$.

Formula (10) yields
$\lambda_r=11n-12r+O(\log(n+2))$ uniformly. Hence the sum in
(13), divided by $n^2$, tends to
$$
         \int_0^{11/12}(11-12x)\,dx=\frac{121}{24}.
$$
In particular if $F(\eta)\ne0$, two contributes only a linear
term in $n$, even when $F$ has a real root at $G$.
This distinction is essential when using a dyadic determinant
value to estimate a resultant.

## 3. Primitive size from the discriminant

For the signed grid throughout $4\mid n$ we have
$$
 \begin{aligned}
   v_0&=5n^2+O(n\log(n+2)),&v_n&=O(n\log(n+2)),\\
   \nu(a_n)&=\tfrac1{24}n^2+O(n\log(n+2)),&
   \nu(d_n)&=\tfrac1{24}n^2+O(n\log(n+2)),\\
   \nu(\operatorname{disc}P_n)&=\tfrac{37}{12}n^3
                                      +O(n^2\log(n+2)).              \tag{14}
 \end{aligned}
$$
For the first line, $\nu V(I)$ and $\nu V(J)$ both equal
$n^2/2+O(n\log(n+2))$. At modulus $2^\ell$ each occupied
residue of each list has size $n/2^\ell+O(1)$ by the interval
description. Counting congruent pairs by summing the number
of peers over all labels and halving gives
$n^2/2^{\ell+1}+O(n)$ pairs until $2^\ell$ exceeds the diameter.
Summing over $\ell\ge1$ proves the assertion.
Now (5) gives $v_0$ using $f(k)=k+O(\log(n+2))$ and
$w_k=2k+O(\log(n+2))$. Also
$v_0-v_n=\sum_r\lambda_r=5n^2+O(n\log(n+2))$.
For the second line use (12), since $b(x)=\max(0,-x)+O(1)$
on integers and $\int_{11/12}^1(12x-11)\,dx=1/24$.

The roots are simple and have distinct distance valuations.
Thus for $r<s$, $\nu(\rho_r-\rho_s)=\lambda_s$, and
$$
  \nu(\operatorname{disc}P_n)=(2n-2)\nu(a_n)
                         +2\sum_{s=0}^{n-1}s\lambda_s .            \tag{15}
$$
The sum with its factor two contributes
$2\int_0^1 x(11-12x)\,dx=3$ at scale $n^3$.
Including the leading coefficient gives $3+1/12=37/12$.
This computation uses neither a denominator upper bound
nor an estimate on cancellation at odd primes.

**Unconditional height bounds.** Write $\|P\|_1$ for the sum
of the absolute values of the coefficients. We obtain
$$
 \begin{aligned}
 \liminf\frac{\log\|P_n\|_1}{n^2}&\ge\frac{37}{24}\log2,\\
 \liminf\frac{\log d_n}{n^2}&\ge\frac{37}{24}\log2,\\
 \liminf\frac{\sum_{p>2}\nu_p(d_n)\log p}{n^2}
                                      &\ge\frac32\log2.             \tag{16}
 \end{aligned}
$$
The first bound holds for the maximum coefficient height as
well. Indeed the nonzero discriminant is an integer. Its
absolute value is at least $2^{\nu(\operatorname{disc}P_n)}$.
Hadamard on the Sylvester matrix of $P_n,P'_n$ gives
$$
 |\operatorname{disc}P_n| =
    |\operatorname{Res}(P_n,P'_n)|/a_n
   \le n^n \|P_n\|_1^{2n-1}
$$
since $a_n\ge1$. This proves the first line by (14).
Height and length differ by at most a factor $n+1$.

For the second line, the coefficients of every entry of
$H(X)$ grow at most polynomially in $n$. Indeed at $G$ in
(4), for $k\le4n$ the two denominators have absolute value
at least $1/2$, and the remaining tail is $O(n^{-1/2})$.
Equation (3) bounds the linear coefficients by $O(n+1)$.
Expanding the determinant gives $\log\|\Delta_n\|_1\le
O(n\log(n+2))$. Since $\|P_n\|_1=d_n\|\Delta_n\|_1$, the
second line follows. Finally subtract $\nu(d_n)\log2$ from
$\log d_n$ to get the third line. The odd cost here is net of
all common factors, including any negative valuations of
the rational multiplier.

## 4. What this does to the quadratic test

**Conditional comparison.** Suppose
$$
 \log|\Delta_n(G)|\ \ge\ -(1.401+o(1))n^2                           \tag{17}
$$
on the signed grid, either on all multiples of four or on the
specific indices being tested. On these indices,
$$
 \liminf\frac{\log\big(|P_n(G)|\,\|P_n\|_1\big)}{n^2}
       \ \ge\ \frac{37}{12}\log2-1.401 >0.7362.                    \tag{18}
$$
This follows by adding the first two inequalities of (16)
and (17). For example $\log2>0.693147$ by summing
$2\sum_{i=0}^6 3^{-2i-1}/(2i+1)$. No upper bound on
$|\Delta_n(G)|$ can serve as the hypothesis (17).

To locate the limitation, suppose $F$ were a fixed primitive
quadratic for $G$, with leading coefficient $c$ and other
root $G^*$. At $n=12\cdot2^j$ the nonzero integer resultant
has, up to sign, the form $c^n P_n(G)P_n(G^*)$. Its absolute
value times its dyadic absolute value is at least one. Bounding
the other real evaluation by
$\|P_n\|_1\max(1,|G^*|)^n$ incurs only $e^{O_F(n)}$ beyond
the length term, including the leading coefficient of $F$.
If $F(\eta)\ne0$ the dyadic absolute value of the resultant
is $e^{-O_F(n)}$ by (13). Under (17), the resulting absolute
quadratic score therefore retains the positive lower rate
in (18) on this sequence. This is a limitation of that
estimate. It gives no lower bound on the signed value at
$G^*$ and leaves the algebraic degree of $G$ open.
