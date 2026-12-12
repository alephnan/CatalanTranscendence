# Dominant eigenvalues and the first zeros

Use the [pencil](proof.md) and [Lemma 2](minors.md). Set
$M=\max_{[-3/4,0]}U=\gamma/2$ as in (E6),
$L=[X]H(X)$ and $H_0=H(G)$. Lemma 2 gives invertibility
of $H_0$ for large $n$. The eigenvalues of $H_0^{-1}L$
control the roots through
$$
    \frac{\Delta_n(G+h)}{\Delta_n(G)}
            =\det(1+hH_0^{-1}L).                                    \tag{17}
$$

## 1. A diagonal similarity

Let $p(j)$ denote the position of $j$ in $J$ starting at one.
For the common indices it also equals the position in $I$.
For a list $A$ and $j\in A$ put
$d_A(j)=\prod_{u\in A\setminus\{j\}}(u-j)$. Set
$$
 e^{n\omega_j}=
 \begin{cases}
 \sqrt{d_I(j)c_j/(4d_J(j))} & j\in K,\\
 e^{-n/2} & j\notin K ,
 \end{cases}
 \quad S_{jj}=(-1)^{p(j)}e^{n\omega_j},\quad
 T=S^{-1}H_0^{-1}LS
$$
with $S$ diagonal. This section uses $T$ for a matrix, distinct
from the scalar interpolation data of (2). Retain in $T$
only the common block with the diagonal part of $L$,
$$
 P_{jk}=S_{jj}^{-1}(H_0^{-1})_{jk}\frac4{c_k}S_{kk}
             \quad(j,k\in K),\qquad P_{jk}=0\quad\text{otherwise}.
$$

For common $j$ the square root is positive by equal positions.
The truncation estimate of Lemma 2 for the two node lists gives
$\omega_j=V(y_j)/2+o(1)$ uniformly there. Here the powers of $n$
from scaling the products cancel.

The common block of $P$ is exactly real symmetric. In fact put
$v(z)=(1,z,\ldots,z^{n-1})^{\mathsf T}$ and use the coefficient
matrices $A_I,A_J$ of the lists of polynomials
$\prod_{u\in I\setminus\{i\}}(z+u)$ and
$\prod_{u\in J\setminus\{j\}}(z+u)$, one polynomial per row.
Equation (8) gives $H_0=A_I\mathcal H A_J^{\mathsf T}$ for
the real symmetric moment matrix
$$
 \mathcal H=\sum_{\ell\ge0}
  \frac{v(h_\ell)v(h_\ell)^{\mathsf T}}
       {2c_\ell\prod_{i\in I}(h_\ell+i)\prod_{j\in J}(h_\ell+j)},
 \qquad h_\ell=\ell+1/2 .
$$
Indeed the series is absolutely convergent entrywise.
By polynomial evaluation the $(j,k)$ entry of $H_0^{-1}$
is $v(-j)^{\mathsf T}\mathcal H^{-1}v(-k)/(d_J(j)d_I(k))$.
This proves symmetry after the indicated scaling.

For any fixed $d\ge1$ and any $d$-element subsets $R,C$ of
$K$, in increasing order, we have
$$
 \det P_{R,C}
   =\exp\left(n\left(\sum_{j\in R}U(y_j)
                   +\sum_{k\in C}U(y_k)+o(1)\right)\right)>0         \tag{18}
$$
uniformly for all large $n$. Indeed the complementary minor
identity for the inverse gives
$$
 \det (H_0^{-1})_{R,C}
      =(-1)^{\sum_{j\in R}p(j)+\sum_{k\in C}p(k)}
        \Delta_{C,R}/\Delta_{\varnothing,\varnothing}.
$$
This identity also follows by permuting the selected rows and
columns to the end and taking a Schur complement, since Lemma 2
makes the complementary block invertible. The signs of the two
determinants agree by (10) because no negative labels are removed.
The parity factors cancel those in $S$. Equation (11) gives
the exponent since $x_k=y_k$ at common indices and the $V/2$
terms cancel to within $o(1)$. The $4/c_k$ factors grow at most polynomially.

Every entry of $T-P$ is bounded in absolute value by
$\exp((\gamma-0.1)n)$ for large $n$. To verify this, in the
product for $T_{jk}$ consider a summand with $L_{ik}\ne0$.
By (9) the entries of $L$ are polynomially bounded. By (11)
its log magnitude divided by $n$ is at most
$$
           (B_1(y_j)-\omega_j)+(A(x_i)+\omega_k)+o(1).             \tag{19}
$$
The first parenthesis is at most $M+o(1)$ for common $j$ and at
most $1.2+0.3+0.5=2$ otherwise, by (E5) and the bound for $V$.
If $i,k$ are both common, $i=k$ and the second parenthesis
is $U(x_i)+o(1)\le M+o(1)$. If $i$ is negative it is at most
$1.2+0.3+0.3+o(1)=1.8+o(1)$. In the last case $i$ is common and $k$
is negative, giving at most $M+0.3-0.5=M-0.2$.
The bound follows by $M>2.16$ and summing at most $n$ terms.

For $d$ fixed, the matrix of all $d$-row minors of
$e^{-\gamma n}T$ (its $d$th compound) now has the form
$$
                  Q+E .                                             \tag{20}
$$
Here $Q$ vanishes outside a square block indexed by
$d$-element subsets of $K$. Within it, for
$b_R=\exp(n\sum_{j\in R}(U(y_j)-M))$,
$$
         Q_{R,C}=b_R b_C\, e^{o(n)}>0,\qquad
         0<b_R\le1,\qquad \max_R b_R=e^{-o(n)}.
$$
This follows from (18) and the availability of $d$ distinct
common nodes converging to $-49/102$. All errors are uniform.
Every entry of $E$ is $O(e^{-0.08n})$ by expanding each fixed
order determinant, using (19) for at least one discarded term
and the bound $e^{o(n)}$ for each normalized entry. The total
dimension is at most $n^d$.

## 2. Stability of the positive block

Here $Q$ is real symmetric by the exact similarity. We prove
that (20) has a positive simple eigenvalue of strictly largest
modulus, of size $e^{o(n)}$. Its trace is also positive of size
$e^{o(n)}$, directly from the diagonal entries and
$\max b_R=e^{-o(n)}$.

Work first with the nonzero block $Q_0$ alone. Its largest
eigenvalue $\lambda$ is positive of size $e^{o(n)}$, by the
diagonal lower bound and the row sums. A unit maximizing
vector $v$ for the Rayleigh quotient can be chosen nonnegative
by entrywise positivity, and $Q_0v=\lambda v$ makes it positive.
Thus $\lambda v_i=b_i(\sum_j b_jv_j)e^{o(n)}$ uniformly.
Since $\sum b_i^2=e^{o(n)}$, unit normalization gives
$v_i=b_i e^{o(n)}$.

Choose $0<\theta\le \lambda/2$ of size $e^{-o(n)}$ such that
$Q_0-\theta vv^{\mathsf T}$ is entrywise nonnegative,
possible by the uniform bounds. This matrix has eigenvector
$v$ with eigenvalue $\lambda-\theta$. After diagonal similarity
by $v$, all row sums equal $\lambda-\theta$, so every eigenvalue
has modulus at most $\lambda-\theta$. On the orthogonal
complement of $v$ this matrix coincides with $Q_0$.
Consequently the eigenvalue $\lambda$ of $Q$ is simple and
all others have modulus at most $\lambda-\theta$.

The perturbation $uE$, $0\le u\le1$, has Euclidean operator
norm less than $\theta/4$ for all large $n$. By the spectral
theorem the resolvent norm of $Q$ is the reciprocal of the
distance to its spectrum. The geometric inverse series thus
keeps every eigenvalue of $Q+uE$ within $\theta/4$ of that
spectrum. By continuity of characteristic roots exactly one,
counted with multiplicity, remains near $\lambda$. It is real
by conjugation symmetry, positive and of strictly largest modulus.

## 3. Recovering the zeros

Let $\lambda_1,\ldots,\lambda_n$ be the eigenvalues of $T$
in nonincreasing order of modulus, counted with multiplicity.
For each fixed $d$, the eigenvalues in (20) are the products
of $d$ distinct indexed entries of this list times
$e^{-d\gamma n}$. This follows by triangularization over
$\mathbb C$ and Cauchy–Binet for compounds. Simplicity and
strict dominance in §2 give
$$
 |\lambda_d|>|\lambda_{d+1}|,\qquad
       \lambda_1\cdots\lambda_d=\exp((d\gamma+o(1))n)>0 .
$$
In fact equality of the two moduli would give two indexed
products of largest modulus. Applying the conclusion through
any fixed $d=k$ gives positive simple $\lambda_j$ of size
$\exp((\gamma+o(1))n)$ for $1\le j\le k$. The nonzero
eigenvalues give precisely the zeros $G-1/\lambda_j$ by
(17), proving (6). The trace of the $d$th compound of $T$
is the coefficient of $h^d$ in (17), proving (5).

Finally $|\lambda_1|=\exp((\gamma+o(1))n)$ gives
$$
 \left|\frac{\Delta_n(G+h)}{\Delta_n(G)}-1\right|
        \le (1+|h|\,|\lambda_1|)^n-1 .
$$
This proves (7) uniformly on the stated disks and completes
Theorem 1.
