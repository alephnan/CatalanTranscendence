# A reflected moment form with a positive definite coefficient

The reflected interpolation in [#163, (R3)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/analytic.md)
suggests a second representation of (3). We use real partial
fractions. They exhibit positivity and reduce the exact coefficient
rate to a discrete optimization with double sites.

## 1. Partial fractions

Put $h_k=k+1/2$ and let $(x)_k$ denote the rising product.
For real $z$ away from $-h_0,-h_1,\ldots$ define
$$
 \begin{aligned}
 C(z)&=\frac1\pi\sum_{k\ge0}\frac{c_k}{z+h_k},
 & F_k(z)&=\frac{(z+1)_k}{(z+1/2)_k},\\
 S_X(z)&=4(X-G)zC(z)+\frac z2\sum_{k\ge0}
                      \frac{F_k(z)}{(z+h_k)^2}.
 \end{aligned}                                                       \tag{R1}
$$
Here $C(0)=1$ by integrating $t^{-1/2}(1-t)^{-1/2}$
on $[0,1]$ and using the binomial series. Direct index shift
gives $(z+1)C(z+1)=(z+1/2)C(z)$. Indeed the remaining
terms after matching denominators are $-c_0$ and
$c_{k-1}-c_k$ for $k\ge1$.

With $H_k=\sum_{j=1}^k 1/j$ put
$r_k=2\log2-2H_{2k}+2H_k$. The second series simplifies to
$$
    \sum_{k\ge0}\frac{F_k(z)}{(z+h_k)^2}
            =\sum_{k\ge0} c_k
                 \left(\frac{1}{(z+h_k)^2}+\frac{r_k}{z+h_k}\right).
                                                                         \tag{R2}
$$
In fact $F_k(-h_k)=c_k$ and logarithmic differentiation gives
$F'_k(-h_k)=-c_k(2H_{2k}-2H_k)$. For $0\le j<k$ the
residue of $F_k$ at $-h_j$ is
$c_j(k-j)c_{k-j}$ by cancellation in the products. Hence
the simple term there in $F_k(z)/(z+h_k)^2$ has coefficient
$c_jc_{k-j}/(k-j)$. Sum these for $k>j$ using
$\sum_{\ell\ge1} c_\ell/\ell=2\log2$, obtained by integrating
$((1-t)^{-1/2}-1)/t$ from zero to one. The partial fractions
are absolutely summable locally away from the indicated points,
as are their derivatives, by $c_k=O((k+1)^{-1/2})$ and the
bounded harmonic differences. This justifies (R1)–(R2).

Shifting $k$ in (R1) now gives
$$
         S_X(z+1)=\frac{z+1/2}{z}S_X(z)-\frac1{2z+1}.
$$
Use the continuous value at $z=0$. Since $F_k(0)=1/c_k$,
(8) at $i=j=0$ gives $S'_X(0)=4X$. Also $S_X(0)=0$,
$S_X(1)=2X-1$. Consequently $-S_X(-z)$ satisfies (2)
and interpolates the required values and derivatives in (3).

## 2. The polynomial basis

Use the original, unscaled labels in this note. Write
$$
 \begin{aligned}
 D_0(z)&=\prod_{i\in I}(z-i)\prod_{j\in J}(z-j),\\
 a_k&=\tfrac12 h_k c_k,\qquad \omega_k=a_k/D_0(h_k),\\
 d_k&=r_k-1/h_k+D_0'(h_k)/D_0(h_k),\qquad
 \tau=8(X-G)/\pi .
 \end{aligned}
$$
Every $\omega_k$ is positive. Nonnegative labels are common
and appear twice, and all other labels are negative.
On real polynomials of degree below $n$ define
$$
  Q_\tau(p,q)=\sum_{k\ge0}\omega_k
       \left((\tau+d_k)(pq)(h_k)-(pq)'(h_k)\right).                  \tag{R3}
$$
All terms are absolutely summable since $a_k=O(\sqrt{k+1})$,
$|d_k|=O(n)$ by half-integer spacing, and $\deg(pq)\le2n-2$.
For
$$
 p_i(z)=\prod_{\ell\in I\setminus\{i\}}(z-\ell),\qquad
 q_j(z)=\prod_{\ell\in J\setminus\{j\}}(z-\ell),
$$
one has $H_{ij}(X)=Q_\tau(p_i,q_j)$.
Indeed the divided differences of $z/(z+h)$ and $z/(z+h)^2$
at $-i,-j$ are $h K(h)$ and $-K(h)-h K'(h)$, respectively,
for $K(h)=1/((h-i)(h-j))$. These formulas include repeated
points. Inserting them in (R1)–(R2) and differentiating
$K=p_iq_j/D_0$ gives (R3).

Both lists are bases, by evaluation at their respective labels.
Write $V_0$ for ordinary Vandermonde products in increasing order.
The determinants of their coefficient matrices have magnitudes
$V_0(I),V_0(J)$, by the same evaluation. If $\mathcal M_\tau$
is the matrix of (R3) in the monomial basis, then
$$
       |\Delta_n(X)|=V_0(I)V_0(J)|\det\mathcal M_\tau|.             \tag{R4}
$$
Here $\mathcal M_\tau=\mathcal M_0+\tau K_0$ with
$\mathcal M_0$ real symmetric and $K_0$ positive definite, because
$\sum_k\omega_k p(h_k)^2>0$ for a nonzero real polynomial.
Conjugating by the positive inverse square root of $K_0$ shows
that $\Delta_n$ has degree exactly $n$ and only real zeros at
every size. The [root proof](roots.md) gives simplicity and
ordering near $G$ for each fixed number of zeros.

## 3. Cardinal polynomials

Choose any set $E$ of $n$ distinct sites $h_k$. When a site
$s=h_k$ occurs as a subscript of $\omega$, use $\omega_s=\omega_k$.
Set
$$
 P_E(z)=\prod_{s\in E}(z-s),\qquad
 l_j(z)=\frac{P_E(z)}{(z-j)P_E'(j)\sqrt{\omega_j}}\quad(j\in E).
$$
Put $Q_\tau^E=(Q_\tau(l_i,l_j))_{i,j\in E}$. Its coefficient
of $\tau$ is $K^E\ge I_n$ as a quadratic form, by the terms
on $E$ alone. Evaluation at the sites gives
$$
 |\Delta_n(X)|=V_0(I)V_0(J)\,W(E)\,|\det Q_\tau^E|,
 \qquad W(E)=V_0(E)^2\prod_{s\in E}\omega_s .                        \tag{R5}
$$
Define a real zero-diagonal matrix $D$ on $E$ by
$$
 D_{ij}=\sqrt{\omega_i}\,l'_j(i)
      =\frac{u_i/u_j}{i-j}\quad(i\ne j),\qquad
 u_i=\sqrt{\omega_i}P_E'(i).                                        \tag{R6}
$$
Here $D$ denotes a matrix only in this note and the
[coefficient proof](coefficient.md). The on-site diagonal
derivatives $\sqrt{\omega_i}l'_i(i)$ have magnitude at most
$n$ by unit spacing. Off $E$ one has $|l'_j(s)|\le n|l_j(s)|$
by logarithmic differentiation. Consequently if
$$
                  \max_{j\in E}\sum_s\omega_s l_j(s)^2
                          \le \exp(o(n)),                           \tag{R7}
$$
then the operator norm of $Q_\tau^E+D+D^{\mathsf T}$
is at most $\exp(o(n))$ uniformly for bounded $\tau$.
Here the sum in (R7) ranges over all sites. This bound uses
Cauchy–Schwarz on the off-site terms and polynomial dimension.

Let $M=D+D^{\mathsf T}$. As $\|(iI_n-M)^{-1}\|\le1$
in Euclidean norm, (R7) implies
$$
         |\det Q_\tau^E|\le \exp(o(n^2))|\det(iI_n-M)|               \tag{R8}
$$
for bounded $\tau$, with $i$ now the imaginary unit. Indeed
factor out $iI_n-M$ and bound the remaining determinant by
its norm to the power $n$. Conversely if $\Im\tau\ne0$ is
fixed then $\|(Q_\tau^E)^{-1}\|\le1/|\Im\tau|$ by $K^E\ge I_n$
and the imaginary part of the Hermitian inner product with a
unit vector. Interchanging the two matrices proves the reverse
of (R8) to the same accuracy.
