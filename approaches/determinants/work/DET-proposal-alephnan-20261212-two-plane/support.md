# Rectangular volume costs

Retain all $n$ labels as rows. In each pool of columns retain
only $P=[0,m-1]$ with $m=\lfloor\tau n\rfloor>n/2$, writing
$S=[m,n-1]$. Here $1/2<\tau\le 2/3$. Set
$$
 R_m(X,z)=[H(X)_{:,P}\ \ z(H_1)_{:,P}],\qquad R_m=R_m(0,1) .
$$
This matrix has rank $n$ for $z\ne0$ over the rationals
at $X=0$, and over the reals at any $X$. Indeed the slope
columns span the $P$-rows and $H(X)_{S,P}$ is independent of
$X$. Every square subminor on equal numbers of these rows
and columns is strictly positive for increasing lists. By
(L2) and Cauchy–Binet the two Cauchy factors for any particle
list are strictly positive by the determinant formula.

## 1. Dyadic and odd content

In terms of the maximal minors of $R_m$, we have
$$
\begin{aligned}
 \log\|2^{-(n-m)\lfloor \ell n\rfloor} W(R_m(\eta,2^{\lfloor \ell n\rfloor}))\|_2
   &\le-(B_\tau(\ell)\log2+o(1))n^2,\\
 B_\tau(\ell)
   &=\min_{1-\tau\le x\le \tau}
       [5x^2+(1-x)^2+\ell(\tau-x)],\\
 \sum_{p>2}\log\|W(R_m)\|_p
   &\le(\Lambda-L_\tau+o(1))n^2,\\
 L_\tau&=2(1-\tau^2)-(1-\tau)/128+\tfrac32(2/3-\tau)^2 ,
 \qquad \Lambda=8/3+\log2 .                                         \tag{S1}
\end{aligned}
$$
For the first estimate use (L4) and the proof of (L6) in
[the local calculation](local.md). With $j$ columns of $H$
and $n-j$ of $H_1$ the same lower bounds on the unweighted
valuations apply. With $x=j/n$, the
normalizing scalar and the slope weights together contribute
$\ell(\tau-x)n^2+o(n^2)$. The minimum
valuation is attained up to lower order by choosing the
first $n-j$ slope columns and first $j$ other columns,
as in (L6). All the applications take $\ell=12\tau-2$,
so the minimum occurs at $x=\tau$.

For the odd estimate we compare the full matrix
$R=[H_0\ H_1]$ with $R_m$. Over the local integers
$\mathcal O=\mathbb Z_{(p)}$, let $K=\ker R\cap\mathcal O^{2n}$
and project $K$ to the deleted coordinates $(v_S,u_S)$.
Then
$$
 \log\|W(R)\|_p-\log\|W(R_m)\|_p
     =\log[\mathcal O^{2(n-m)}:\operatorname{pr}_S K].              \tag{S2}
$$
Indeed the quotient on the right is isomorphic to
$R\mathcal O^{2n}/R_m\mathcal O^{2m}$ by applying the
deleted columns. Diagonal elimination gives the index from
the difference of minimum valuations of the maximal minors.
In particular every difference is nonnegative.

Use the primes and notation of [the coordinate proof](profile.md).
At each such prime, every element of $K$ is a graph column
$(v,u)$ with $v,u=Mv$ integral at $p$. There is **no**
$MD_0v$ requirement here. In the middle band
$2n/3<p<n$, restrict further to $v_A\equiv0\bmod p$.
By (P5) and the singleton lemma this costs index at most $p$,
so we subtract at most $\log p$ on returning to $K$. Every
other divisibility step of (P1) now applies without $D_0v$,
including the extra paired power. For $i\in S$ this gives
$p^2\mid v_i$ whenever $n/256\le p\le2i$ apart from the
possible omission. Summing the resulting log indices over
$i\in S$ gives
$$
   \left(\int_\tau^1(4x-1/128)\,dx+o(1)\right)n^2 .
$$
Here the prime number theorem error is uniform on the indicated
linear scales and all middle-band index corrections cost $O(n)$.

There are additional restrictions on $u_S$ even after retaining
these $v_S$ divisibilities.

* For $m\le p\le 2n/3$, each label $s$ from $m$ to $p-1$
  is a high singleton in its residue, since $s+p\ge2m>n$.
  The reduction of $p^2M$ in such a row has just its diagonal
  entry by (P4). As $p^2\mid v$ throughout, $u_s\bmod p$ is
  determined by $v_s/p^2\bmod p$. This adds $p-m$ powers
  to the index.
* For $2n/3<p<n$, use the restricted sublattice just described.
  On the same high labels $m,\ldots,p-1$, reducing the equation
  $u=-H_1^{-1}H_0v$ modulo $p$ shows $u_s$ determined by
  $v_s/p^2$ together with the $k=(3p+1)/2-n$ coordinates
  $v_A/p$, all taken modulo $p$. In fact $H_1^{-1}$ has a
  simple zero there, all other high and paired entries
  of $v$ are divisible by $p^2$ and the off-diagonal
  couplings in $H_0$ cost at most two powers. This gives
  at least $(p-m-k)_+$ further powers.

In both cases the count refers to the index in the box
with the stated $v_S$ divisibilities and $u_S$ unrestricted.
One may first divide out the coordinate factors, then impose
the constraints modulo $p$ on $u_S$ for fixed divided inputs.
The additional rate by prime summation is
$$
  \int_\tau^{2/3}(x-\tau)\,dx+
  \int_{2/3}^1(1-\tau-x/2)_+\,dx=\tfrac32(2/3-\tau)^2.
$$
This proves the odd line of (S1) from (S2) and (L3).

## 2. Asymmetric real minors

For $r=2.11$ and the respective rows below we prove
$$
 \log\|e^{(n-m)rn} W(R_m(G,e^{-rn}))\|_{\mathrm{Eucl}}
                       \le -D_\tau n^2+o(n^2).                      \tag{S3}
$$

| $\tau$ | $D_\tau$ | cells $q$ | $b$ | $s$ |
|---:|---:|---:|---:|---:|
| $4/7$ | .750 | 28 | .1574 | −.423 |
| $7/12$ | .765 | 24 | .1572 | −.394 |
| $5/8$ | .822 | 24 | .1568 | −.313 |
| $2/3$ | .884 | 24 | .1561 | −.245 |

With $j$ columns of $H(G)$, put $x=\lim j/n$ along the
subsequence under consideration. The net weight of their
minor is $-r(\tau-x)$ at scale $n^2$. Its rows include
$S$ and its columns are in $P$. Denote the limiting empirical
densities of row and column indices **divided by $n$** by
$I_0,J_0$ on $[0,1]$. Both are between zero and one with
integral $x$. On $[\tau,1]$, $I_0=1,J_0=0$ almost everywhere.
Write $\mu_I,\mu_J$ for the corresponding measures reflected
onto $[-1,0]$.

Use the proof of (A2)–(A3) in [the real calculation](real.md),
keeping the two lists separate. The Cauchy formula has one
node Vandermonde per list and two particle Vandermondes.
The mixed factors occur once per list. In the chordal
conversion the residual weights are $w^{-1}$ per node of
either list and $w^{-2}$ per particle, with $w(x)=\sqrt{1+x^2}$.
The same mixed truncation estimate holds for each list.
Thus for the limiting particle measure $\rho$ the log rate
is bounded above by
$$
 E(\rho-(\mu_I+\mu_J)/2)
     +\tfrac14 E(\mu_I-\mu_J)-r(\tau-x).                             \tag{S4}
$$
Indeed the two node self-energies each have coefficient
$1/2$ and their mixed energy cancels.

For each row of the table use two trial densities $a,d$
constant on the $q$ equal cells, specified in
[the checker](support.py). Its lists are in thousandths.
On the first $\tau q$ cells pad the first list with zeros,
and on the remaining cells set $a=1,d=0$. Their integrals
agree. Apply (A4) to $w=(a+d)/2$ with $q$ in place of 24,
using the indicated $b$. Let $U,\xi$ be the resulting
potential and signed comparison measure. The same square-root
test as in §4 there verifies $U\ge0$ on $[0,b]$.
Use also
$$
 z=a-d,\qquad V(y)=-\int_0^1\log|y-v|\,z(v)\,dv,\qquad
 K=\int_0^1 V(y) z(y)\,dy .
$$
Since $z$ has mass zero, its reflected signed measure has
chordal energy $-K$. Apply nonpositivity of mass-zero energy
to the differences of each measure in (S4) from its
corresponding trial measure. This bounds (S4) by
$$
\begin{aligned}
 2\int_0^b U-E(\xi)+K/4-r\tau
  + \int_0^\tau\big[(F_I(y))_++(F_J(y))_+\big]\,dy
  + \int_\tau^1 F_I(y)\,dy ,\\
 F_I(y)=r/2+s-U(-y)-V(y)/2,\qquad
 F_J(y)=r/2-s-U(-y)+V(y)/2.                                         \tag{S5}
\end{aligned}
$$
In detail the second energy in (S4) gives
$K/4-\int V(I_0-J_0)/2$. The first gives the two contributions
as in (A5), with node term $-\int U(-y)(I_0+J_0)\,dy$.
Split $rx$ between the two lists using their equal masses,
then maximize pointwise subject to the fixed tail.

## 3. Certificate for (S5)

At the cell boundaries $y_j=j/q$ denote by $\Delta_j$ the
jump of $z$, extended by zero outside $[0,1]$. Set
$$
 f(t)=t(1-\log|t|),\qquad g(t)=\tfrac12t^2(3/2-\log|t|),
 \qquad f(0)=g(0)=0 .
$$
Then $V(y)=\sum_j\Delta_j f(y-y_j)$ and
$K=-\sum_{i,j}\Delta_i\Delta_j g(y_i-y_j)$ by integrating.
For a mesh of $M=64q$ intervals, apply the same trapezoidal
upper bound as in [the real calculation](real.md), splitting
at $\tau$. Its $J$ errors are unchanged. Each $f$ needs
integrated interpolation error at most
$9(1+\log M)/(4M^2)$. The two adjacent intervals cost at most
$(1+\log M)/M^2$ each by integrated variation of $f$.
Elsewhere $|f''(t)|=1/|t|$ and summing the secant bounds
costs at most $(1+\log M)/(4M^2)$. Multiply these errors
by $|\Delta_j|$ and sum, since each of the two lists has a
factor $1/2$ and positive part is 1-Lipschitz. The script
checks with outward rounding as in that calculation that
(S5) is at most $-D_\tau$ in each row. The number of minors
is at most $4^n$, proving (S3). See [the recorded output](support_output.txt).
