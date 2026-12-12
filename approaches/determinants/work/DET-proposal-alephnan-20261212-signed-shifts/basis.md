# Dyadic eigenvectors and the shift

Use the pencil [(L1)](local.md) on $0,\ldots,n-1$, $N=n-1$ and
$$
 M=-H_1^{-1}H_0,\qquad D_0=\operatorname{diag}(-j),\qquad
 (U v)_j=v_{j+1},\quad v_n=0 .
$$
The estimates below rederive the eigenbasis argument of
[#166](scope.md) in this specialization. We then represent
ordinary shifts together with polynomial weights.

## 1. The basis estimate

Identify a column vector $v$ with
$$
 F(z)=\sum_{j=0}^N v_j\prod_{0\le l\le N,\ l\ne j}(z+l).
$$
Evaluation at $-j$ shows this is an isomorphism, under which
$D_0$ acts by multiplication by $z$ modulo $Q(z)=\prod_{j=0}^N(z+j)$.
Write
$$
 m_i=N-i,\qquad x_k=k+1/2,\qquad
 \Pi_i(z)=\prod_{y<i}(z+y)\prod_{k<m_i}(z-x_k),
 \qquad Z_i=2^{N-2i}\Pi_i,\quad 0\le i\le N .
$$
These are bases by triangular evaluation at $0,-1,\ldots,-N$.

In the monic basis $\Pi_i$ there exists an eigenbasis $E$
for $M-\eta I_n$ over $\mathbb Q_2$ with eigenvalues $\tau_i$
satisfying
$$
 \begin{aligned}
 \lambda_i=\nu(\tau_i)&=-1-w_i+5m_i+5f(m_i),
                 &\lambda_i-\lambda_{i+1}&\ge6\quad(i<N),\\
 E_{ii}&=1,& \nu(E_{ij})&\ge 2|i-j|.                              \tag{B1}
 \end{aligned}
$$
The inverse matrix satisfies the same off-diagonal valuation
bound by the geometric series for $E^{-1}$ and the triangle
inequality on the indices.

**Proof.** Change both bases of the symmetric pairing
$H(\eta+Y)$ to $Z_i$, writing its new matrix as $A+YB$.
By (L1)–(L2),
$$
 A_{ij}=\sum_{k\ge0}\frac{Z_i(x_k)Z_j(x_k)}{2 c_k Q(x_k)^2},
 \qquad
 B_{ij}=\sum_{y=0}^N\frac{4 Z_i(-y)Z_j(-y)}{c_y Q'(-y)^2}.
$$
Indeed the column coordinates of $F$ are $F(-y)/Q'(-y)$.
In the first sum $Z_i(x_k)$ vanishes for $k<m_i$, and for
$k\ge m_i$ its valuation is $-2N+3m_i+f(k)-f(k-m_i)$.
In the second sum $Z_i(-y)$ vanishes for $y<i$, and otherwise
its valuation is $-i+f(y)-f(y-i)$.

Write
$$
 a_i=2n-1-4N+7m_i+3f(m_i),\qquad
 b_i=2-i+f(i)-2f(m_i).
$$
They satisfy $a_i-b_i=\lambda_i$ and
$$
 \begin{array}{ll}
 \nu(A_{ii})=a_i,&\nu(A_{ij})\ge a_i+4(i-j),
                               \quad\text{strict if }j>i,\\
 \nu(B_{ii})=b_i,&\nu(B_{ij})\ge b_i,
                               \quad\text{strict if }j<i .
 \end{array}                                                       \tag{B2}
$$
In fact the nonzero summands of the first sum have excess
valuation above the indicated bound
$$
 s_2(k-m_j)+3(f(k)-f(m_i))-f(k-m_i)\ge0 .
$$
This uses $\nu\binom{k}{m_i}\ge0$, and the diagonal minimum
occurs only at $k=m_i$. For the second sum the excess is
$$
 s_2(y-j)+\nu\binom yi+2(f(N-i)-f(N-y))\ge0 ,
$$
with diagonal minimum only at $y=i$. The digit sums give
the stated strict inequalities.

Fix $r$ and put $Y=2^{\lambda_r}X$. Multiply column $j$
of $A+YB$ by $2^{g_j}$, $g_j=4\max(j-r,0)$, and divide
row $i$ by $2^{g_i+\min(a_i,b_i+\lambda_r)}$. By (B2) the
two coefficients have valuations bounded below by
$$
 4(i-j)+g_j-g_i+(\lambda_i-\lambda_r)_+,\qquad
 g_j-g_i+(\lambda_r-\lambda_i)_+ .
$$
The formula for $\lambda_i$ decreases by at least six at every
step. For $i<r$ the first bound is at least $2(r-i)>0$,
and the second is nonnegative and positive for $j>r$.
For $i>r$ the second bound is at least $2(i-r)>0$, and the
first is nonnegative and positive for $j<r$. In row $r$,
both bounds are nonnegative and the off-diagonal entries
vanish in reduction by the strict parts of (B2).
Deleting row and column $r$ leaves, in reduction, an upper
triangular block with diagonal $X$ and a lower triangular
block with diagonal one, with zero cross blocks.
Thus the scaled determinant reduces to $X^r(1+X)$.

Its simple root one lifts to an odd dyadic root by successive
powers of two, since adding $2^j$ toggles the next bit for
$j\ge1$ when the derivative is odd. This gives the eigenvalue
$\tau_r$ because $H(\eta+Y)=H_1(YI_n-(M-\eta I_n))$.
The deleted minor is a dyadic unit there, including for an
empty minor. Hence a kernel vector of the scaled matrix can be
chosen integral with coordinate $r$ equal to one. Undo the column
scaling and convert $Z_i$ to $\Pi_i$. Normalizing coordinate
$r$ to one leaves valuation at least $g_i-2(i-r)=2|i-r|$
in position $i$. The distinct eigenvalues exhaust the size.
This proves (B1).

## 2. Representing both label operations

On the $\Pi_i$ coordinates let $S$ shift a basis vector down
one index, killing index zero, and let $L=S^t$ shift it up,
killing index $N$. Thus $S$ and $U$ refer to different
coordinate systems. Let $A_*=\operatorname{diag}(-i)$ in
the monic basis and set
$$
 K=A_*+\gamma L(I_n-L)^{-1},\qquad \gamma=1/2-n .
$$
Then
$$
                      \operatorname{rank}(D_0-K)\le1.             \tag{B3}
$$
Indeed the operators agree on the $N$ independent differences
$\Pi_i-\Pi_{i+1}$, whose degrees are below $N$, since
$$
 z(\Pi_i-\Pi_{i+1})=-i\Pi_i-x_{N-i-1}\Pi_{i+1}
                  =K(\Pi_i-\Pi_{i+1}).
$$

For integers $0\le s\le e\le N$ define
$$
 A_e(z)=\prod_{r<e}(z-r-1/2),\qquad
 B_s(z)=\prod_{r<s}(z+N-r),\qquad
 R_s(z)=B_s(z)\prod_{r=s}^{e-1}(z-r-1/2).
$$
All products start at zero unless otherwise indicated. On
$\mathcal V_e=\operatorname{span}\{\Pi_i:i\ge e\}$,
$$
                      A_e(D_0)U^s=R_s(D_0)S^s .                   \tag{B4}
$$
To check this, for $i>0$ one has
$\Pi_{i-1}(z)=(z-1/2)\Pi_i(z-1)/(z-1)$ by cancellation
of factors. At $z=-j$ with $j<N$, the change from polynomial
values to vector coordinates contributes the ratio
$Q'(-j-1)/Q'(-j)=-(j+1)/(N-j)$. Thus $S$ sends the vector
at $j+1$ to its multiple $(z-1/2)/(z+N)$ at $j$.
Iteration is valid for $s$ steps on $\mathcal V_e$.
For $j+s>N$ the left side vanishes, and so does $B_s(-j)$,
which handles the terminal columns in (B4).

## 3. A polynomial band matrix

Let $d,e,h\ge0$, $e\le N$, and $w=d+e$. For polynomials
$p_{sj}$ of degrees at most $d$ over a number field, consider
$$
                  \sum_{j=0}^h\sum_{s=0}^e p_{sj}(D_0)U^s M^j .
$$
Embed the field into a finite extension of $\mathbb Q_2$.
Translate powers from $M$ to $M-\eta I_n$, retaining the
nonzero tuple property. In the following formulas write
$p_{sj}$ for the translated coefficients. Left multiply
by $A_e(D_0)$, which is invertible, then use (B4) to replace
each coefficient by $p_{sj}(D_0) R_s(D_0)S^s$.
This changes the matrix by rank at most $(h+1)e$, because
the identities hold whenever $(M-\eta I_n)^j v\in\mathcal V_e$
for $0\le j\le h$. Replace $D_0$ by $K$ in these polynomials.
This costs at most $w$ in total, by telescoping powers,
since the entire difference has image in the sum of
$K^i\operatorname{im}(D_0-K)$ for $0\le i<w$.

Left multiply by the invertible matrix $(I_n-L)^w$.
In the monic basis the result has the form
$$
              \sum_{j=0}^h C_j(M-\eta I_n)^j,\qquad
 (C_j)_{il}=
 \begin{cases}
  q_{j,l-i}(i),&-w\le l-i\le e,\\
  0,&\text{otherwise},
 \end{cases}                                                       \tag{B5}
$$
up to one more rank loss of at most $(h+1)e$.
Here the polynomials $q$ have degrees at most $w$, and if
the starting tuple was nonzero, at least one $q$ is nonzero.

Indeed $L A_*=(A_*+I_n)L$ even at the endpoints, so for $t>0$
$$
 (I_n-L)^t K
   =\big(A_*(I_n-L)+(\gamma-t)L\big)(I_n-L)^{t-1}.
$$
Iterating shows that $(I_n-L)^w P(K)$ for $\deg P\le w$
is a sum of $L^i$, $0\le i\le w$, each multiplied on the
left by a polynomial in $A_*$ of degree at most $w$.
The coefficient of $L^0$ is $P(A_*)$. Multiplication on the
right by $S^s$ now gives the claimed bands except possibly
in the first $e$ columns of each $C_j$, since $L^i S^s$
annihilates inputs below index $s$. Filling these columns by
the band formula costs at most $(h+1)e$ in rank.
For any nonzero group at power $j$, take its largest index $s$
with $p_{sj}\ne0$. Offset $l-i=s$ has formal polynomial
$p_{sj}(-i)R_s(-i)$, which is nonzero. This proves (B5) and
the total rank allowance $w+2(h+1)e$.
