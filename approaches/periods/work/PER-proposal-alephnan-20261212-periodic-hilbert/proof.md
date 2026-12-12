# Determinants of periodic Hilbert matrices

## Rate check

Fix a rational $b$ and put $Y_b=G+b\pi^2$, where
$G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$.
The M2 target would follow from irrationality of every $Y_b$.
For the degree $n$ primitive polynomial $Q_n$ below the rational
test seeks $0<|Q_n(Y_b)|<D^{-n}$ for each fixed positive
denominator $D$ at sufficiently large sizes. This would exclude
$Y_b$ rational of denominator $D$ by clearing $D^n$. For an algebraic value of degree $d$ the usual
coefficient norm test would also pay $(d-1)\log\|Q_n\|_1$ and
$O_{Y_b}(n)$ by the resultant with its minimal polynomial. Indeed, for a
nonzero value that resultant has absolute value at least one.
Each other conjugate contributes at most the length times
a fixed exponential in $n$, and the leading coefficient of the
minimal polynomial contributes another fixed exponential.

Here the real determinant has log decay $(\log 3+o(1))n^2$.
Primitive normalization already costs at least $(5/4-o(1))n^2$
except at $b=\pm1/8$, where the lower bound is
$(81/70-o(1))n^2$. Thus even the **absolute value grows** with
log at least $(0.15138-o(1))n^2$ or $(0.05853-o(1))n^2$,
respectively. The log height and log length agree with the log
normalization cost up to $o(n^2)$. All logs are natural.

Here are full-index controls. Each entry is a triple consisting of
$-\log P_n(S_h)$, $\log C_n$ and $\log|Q_n(Y_b)|$, all divided
by $n^2$ and rounded. At $b=1/8$ the sign of the third quantity
changes within this short range.

| $q$ | $h$ | $b$ | $n=8$ | $n=16$ | $n=24$ |
|---|---|---|---|---|---|
| $-1$ | 0 | 0 | .871, 1.384, .512 | .977, 1.747, .771 | 1.015, 1.875, .860 |
| 0 | 0 | $1/8$ | .945, .780, −.165 | 1.016, 1.006, −.010 | 1.042, 1.156, .113 |
| $-1/2$ | 1 | $-1/24$ | 1.039, 1.782, .743 | 1.062, 2.012, .951 | 1.072, 2.070, .997 |

The [full output](output.txt) includes height, length,
both orders of a pair of positive weights, and odd size with
omitted indices. Section 5 describes the rational enclosures.

Decision **obstructed** for the entire class in Theorem 1.
This is a family with a new rate comparison. The oscillating
weights enter separately on the two axes of a matrix product,
changing both the energy and the pole multiplicities. The
obstruction concerns individual primitive polynomials. Linear
combinations, extraction of factors, changes of positive density
in the indices and weights varying with $n$ are outside it.

## 1. Precise family and result

Choose rational $q\ge-1$, $q\ne1$, set $t=\sqrt q$ with the positive
imaginary choice for negative $q$, and put
$a_{2j}=1$, $a_{2j+1}=t$, $w_j=a_j^2$. Write
$\delta=(1-q)/2$ and $\bar w=(1+q)/2$. For an integer $h\ge0$
put $d_j=2(j+h)+1$ and
$$
 S_h=\sum_{k\ge0}\frac{w_k}{d_k^2},\qquad
 R_h=-\sum_{0\le j<h}\frac{\bar w+(-1)^{h+j}\delta}{(2j+1)^2}.
$$
Separating the constant and alternating weights gives
$$
 S_h=A_hY_b+R_h,\qquad
 A_h=(-1)^h\delta,\qquad
 b=\frac{(-1)^h(1+q)}{8(1-q)}.                         \tag{1}
$$
Indeed the positive odd squares have reciprocal sum $\pi^2/8$
by Parseval applied to the sine series of $1$ on $(0,\pi)$.
Every rational $b$ occurs with $h=0$ or $1$ and
$q=(8|b|-1)/(8|b|+1)$.

Use increasing nonnegative integer indices $I=(r_0,\ldots,r_{n-1})$
with $r_j\equiv j\bmod 2$. Define the symmetric matrix with
entries
$$
 M_{ii}(X)=X-\sum_{k<i}\frac{w_k}{d_k^2},\qquad
 M_{ij}(X)=\frac1{2(j-i)}
       \sum_{i\le k<j}\frac{a_k a_{k+j-i}}{d_k}
       \quad (i<j).                                      \tag{2}
$$
All sums start at nonnegative indices. Set
$P_n(X)=\det M_{I,I}(X)$. If $q\ne0$, conjugation to
$T^{-1}MT$ with $T_{jj}=1$ for even $j$ and $t$ for odd $j$
replaces the factor $t$ in a cross entry by $q$ or $1$.
At $q=0$ the cross entries vanish. In particular $P_n$ is
monic rational of degree $n$ in all cases. At the point of
interest,
$$
 M_{ij}(S_h)=\sum_{k\ge0}\frac{a_{k+i}a_{k+j}}{d_{k+i}d_{k+j}}.
                                                               \tag{3}
$$
For $i<j$ use partial fractions and telescope, since
$a_k a_{k+j-i}$ has period dividing $j-i$ (it is constant
for odd difference). This uses ordinary transpose, including
for negative $q$.

Let $c_n$ be the least positive integer such that $c_nP_n$ has
integer coefficients. The latter polynomial is primitive since
$P_n$ is monic.
Take the unique positive rational $C_n$ making
$$
 Q_n(Y)=\operatorname{sgn}(A_h)^n C_n P_n(A_hY+R_h)
                                                               \tag{4}
$$
integral and primitive with positive leading coefficient.

**Theorem 1 (proved here).** Fix $q$ as above. At every size
$n\ge1$ and every admissible $h,I$, $P_n(S_h)>0$. For any
sequence with $h=o(n)$ and $r_{n-1}=n-1+o(n)$,
$$
 \lim_{n\to\infty}\frac{-\log P_n(S_h)}{n^2}=\log3,\qquad
 \liminf_{n\to\infty}\frac{\log c_n}{n^2}\ge
 \begin{cases}5/4&q\ne0,\\81/70&q=0.\end{cases}             \tag{5}
$$
Also $\log c_n=O(n^2)$, and
$\log C_n,\log\|Q_n\|_1,\log H(Q_n)$ all equal
$\log c_n+o(n^2)$, where $H$ is the largest absolute coefficient.
The real limit and the size bounds allow either parity of $h$.
To test one fixed nonzero $b$, keep its required parity.

By (4) and (5), $|Q_n(Y_b)|\to\infty$, proving the obstruction
in the rate check. The [arithmetic proof](arithmetic.md) establishes
all normalization estimates. We prove positivity and the limit
next, using the [energy lemma](energy.md).

## 2. An integral of one sign for $-1\le q<1$

For §§2–3 take $-1\le q<1$. Section 4 treats $q>1$.

Put $d\lambda_h(x)=|x|^{h-1/2}\,dx/2$ on $(-1,1)$, and
$A=(1+\sqrt{|q|})/2$, $B=(1-\sqrt{|q|})/2$.
For $q\ge0$ take $f_j(x)=x^j$ times $A$ on $x>0$ and
$B$ on $x<0$. For $q<0$ use the same prescription at even
$j$, reversing $A,B$ at odd $j$. Take $\eta=1$ for $q\ge0$
and $\eta=-1$ otherwise. Let $\epsilon_j=1$ except for odd
$j$ when $q<0$, in which case $\epsilon_j=\mathrm i$.
Then direct integration gives
$$
 \int f_j(x)x^k\,d\lambda_h(x)=
 \epsilon_j\epsilon_k^{-1}\frac{a_{j+k}}{d_{j+k}} .
$$
Since $\epsilon_k^2=\eta^k$, integrating $f_i(x)f_j(y)$
against the kernel $1/(1-\eta xy)$ gives
$\epsilon_i\epsilon_j M_{ij}(S_h)$. The geometric expansion
converges absolutely after integration since the series of
absolute integrals is bounded by a constant times
$\sum_{k\ge0}(k+1)^{-2}$.

Write $\Delta(x)=\prod_{i<j}(x_j-x_i)$ and
$F(x)=\det[f_{r_i}(x_j)]$. Expanding determinants on both
axes and using the Cauchy determinant formula gives
$$
 P_n(S_h)=\frac1{(n!)^2}
 \int\frac{\Delta(x) F(x)\Delta(y) F(y)}
               {\prod_{i,j}(1-\eta x_i y_j)}
       \prod_i d\lambda_h(x_i)d\lambda_h(y_i).              \tag{6}
$$
Indeed the kernel determinant has sign factor
$\eta^{\binom n2}=\prod_i\epsilon_{r_i}^2$ by index parity,
which cancels the factor on the matrix side. Absolute
integrability follows termwise before applying the Cauchy
formula, by pairing the variables in each permutation term.

For sorted distinct nonzero $x$, expand $F$ along its $s$
negative columns. In the term using the row positions $J$ on
those columns, the sign from Laplace expansion is
$(-1)^{\sum_{i\in J}i+\binom{s}{2}}$ with zero-based positions.
Factoring the signs of powers and reversing the order of the
negative magnitudes contributes
$(-1)^{\sum_{i\in J} r_i+\binom{s}{2}}$. Their product is $+1$.
The remaining row weights are nonnegative and each determinant
of powers on positive nodes is positive, as shown just below. Thus
$$
 0\le F(x)\le\det[x_j^{r_i}]\le e^{o(n^2)}\Delta(x)          \tag{7}
$$
in the asymptotic regime. For the middle bound replace all
weights by $1$. For the last bound divide by $\Delta$ using
successive divided difference columns. The entry in column $j$
has absolute value at most $\binom{r_i}j$ by the derivative
bound on $[-1,1]$. In any nonzero permutation product the
lower binomial indices can be replaced by the nonnegative
differences $r_i-j$, with sum $L=\sum_i(r_i-i)=o(n^2)$.
Hence each product is at most $\binom{\sum r_i}L$ by binomial
convolution. Its log plus $\log n!$ is $o(n^2)$.

For increasing nonnegative integer exponents $u_0,\ldots,u_{m-1}$
with $u_i-i\le R$ and $0<y_0<\cdots<y_{m-1}<1$, we use
$$
 \det[y_j^{u_i}]\ge\Delta(y)\prod_j y_j^R .
$$
For $m=1$ this is immediate. Factor out $\prod y_j^{u_0}$,
subtract adjacent columns from right to left and expand along
the first row. The result after factoring is
$\prod_{i>0}(u_i-u_0)$ times the integral of the smaller
determinant with exponents $u_i-u_0-1$, $i>0$, on the adjacent
intervals $[y_{j-1},y_j]$, $j>0$. Use induction with bound
$R-u_0$. The product of the integration variables to that power
is at least $\prod_j y_j^{R-u_0}$ by the left endpoints and
$y_{m-1}<1$. The row factors give at least $(m-1)!$ and the
integral of the smaller Vandermonde is $\Delta(y)/(m-1)!$
by the same identity with $u_i=i$. This proves the bound.

In particular for exactly $\lfloor n/2\rfloor$ negative
coordinates, select the odd row positions for them and the
even positions for the others. Put $r=r_{n-1}-(n-1)$.
Take $c=\min(A,B)>0$ for $q\ge0$ and $c=A>0$ for $q<0$,
including $q=-1$. Applying the bound to squared magnitudes
in each group gives, with subscripts denoting sign groups,
$$
 |F(x)|\ge c^n\prod_j|x_j|^{2r+1}
       |\Delta(x_+^2)\Delta(x_-^2)| .                       \tag{8}
$$
Indeed the exponents after factoring one power at odd indices
have excess at most $r$ in the squared variables. Sorting
only changes determinant signs. Equations (6)–(8) prove
strict positivity at every size, even when some weights vanish.

## 3. Exact real rate

By (7) we may use $h=0$ for an upper bound in (6) and replace
$F$ by $\Delta$, at a cost $e^{o(n^2)}$. For $\eta=-1$ reflect
the $y$ variables. The integral including its factorial factor
is now $4^n$ times (6) with $q=0$, $h=0$ and full indices,
since each $F$ there is $2^{-n}\Delta$. At those parameters
(3) splits into two parity blocks and its determinant is
$$
 16^{-n}\det L_{1/4}(\lceil n/2\rceil)
          \det L_{5/4}(\lfloor n/2\rfloor),\qquad
 L_a(m)_{ij}=\sum_{\ell\ge0}\frac1{(a+i+\ell)(a+j+\ell)}
 \quad(0\le i,j<m).
$$
By the [energy lemma](energy.md), for each fixed $a>0$
the log of this last single block determinant is bounded
above by $(-2\log3+o(1))m^2$. This gives
$\limsup n^{-2}\log P_n(S_h)\le-\log3$.

For the lower bound restrict both axes to a fixed sign pattern
with $\lfloor n/2\rfloor$ negatives. Let all squared magnitudes
be independent with equilibrium law $\mu$ from the energy lemma.
Use (8), change variables in (6) and apply Jensen's inequality.
The expected log contribution of the factorials, weights and
density changes is $O(n\log(n+1)+n(h+r+1))=o(n^2)$,
since $d\lambda_h$ becomes $u^{h/2-3/4}du/4$ on each sign
and $\mu$ has finite log moments and entropy.

Write $I_*=\iint\log|u-v|\,d\mu(u)d\mu(v)$ and
$J_*=\iint\log(1-uv)\,d\mu(u)d\mu(v)$. Each sign pairing
has finite log integral, by the energy lemma and the bounded
positive parts. For one $\Delta(x)$ there are $n^2/4+O(n)$
pairs of equal sign and $n^2/4+O(n)$ of opposite signs.
The two logs $\log|\sqrt u-\sqrt v|$ and
$\log(\sqrt u+\sqrt v)$ add to $\log|u-v|$. The contribution
is $n^2 I_*/4+O(n)$. The two Vandermondes in (8)
evaluated on squared magnitudes contribute
another $n^2 I_*/4+O(n)$. Both axes together give $n^2 I_*+O(n)$.
In the denominator the two sign types have counts $n^2/2+O(n)$
each and their logs add to $\log(1-uv)$ for either $\eta$.
Consequently the lower bound is
$$
 \log P_n(S_h)\ge n^2(I_*-J_*/2)+o(n^2)
                =-n^2\log3+o(n^2).
$$
This proves the first limit in (5).

## 4. Reversing the two positive weights

Suppose $q>1$. The moment and kernel identities through (6)
still hold, but $B<0$. For sorted nodes,
$|F(x)|\le A^n\det[x_j^{r_i}]$, since the weight is constant
down each column. This and the final bound in (7) give the same
upper estimate in §3 at an extra cost $A^{2n}=\exp(O_q(n))$.

For the lower bound denote the matrix in (3) restricted to
$I$ by $M_h[q]$. Separating the term $k=0$ gives
$$
 M_h[q]=vv^\top+q M_{h+1}[1/q],\qquad
 v_j=a_{r_j}/d_{r_j}.
$$
Indeed $a_{i+1}$ at $q$ equals $\sqrt q$ times $a_i$ at $1/q$.
The second matrix is a positive definite real Gram matrix by
(3) and its strictly positive determinant proved above.
Factoring its square root therefore gives
$\det M_h[q]\ge q^n\det M_{h+1}[1/q]>0$. This proves the real
limit for $q>1$. The arithmetic proof for $q\ne0$ already
allows this case.

For each fixed $q$ all the asymptotic estimates are uniform
over $h$ and index excess $r$ bounded by any prescribed
$o(n)$ envelope. The explicit losses from these parameters
in (7)–(8) use $L\le nr$ and $n(h+r+1)$, and the arithmetic
counts change by $O(h+r+1)$ per prime. Uniformity in $q$ is
not asserted.

## 5. Checks on the finite examples

The [replay](replay.py) uses rational elimination and Newton
interpolation of (2) at $0,\ldots,n$. It removes coefficient
content before and after (1), and checks an extra evaluation in
both variables. The full-index sizes are $8,16,24$ for six
choices of $(q,h)$. The three cases marked `gap=1` use
$n=11$, $h=3$ and omit indices $5,6$ from $0,\ldots,12$.
With `--records` it emits the data for (4) in ascending powers,
with positive leading coefficient, integer height and length,
and a rational interval at the corresponding $Y_b$.

For the interval computation put
$C_j^*=\int_0^1(1-x^2)^j\,dx$ and
$V_j=\int_0^1(-\log x)(1-x^2)^j\,dx$. Both start at $1$ and
integration by parts gives
$$
 C_j^*=\frac{2j C_{j-1}^*}{2j+1},\qquad
 V_j=\frac{2j V_{j-1}+C_j^*}{2j+1}.
$$
The ordinary alternating series for $G$ integrates to
$\int_0^1(-\log x)/(1+x^2)\,dx$, and expanding instead in
$(1-x^2)/2$ gives $G=\sum_{j\ge0}2^{-j-1}V_j$ with tail at
most $2^{-m}$ after $m$ terms. The replay uses
$m=6n^2+256$ and rounds outwards on the mesh $2^{-m}$.
For $\pi$ it uses the identity
$16\arctan(1/5)-4\arctan(1/239)=\pi$ from tangent addition,
bounding the alternating remainders by the next term. Interval
multiplication and Horner evaluation give nonzero intervals
with width below $2^{-80}$ times the absolute left endpoint.
Printed logs are diagnostics. The finite determinant table in
[§3 of the arithmetic proof](arithmetic.md) is checked
separately by exact fractions.
