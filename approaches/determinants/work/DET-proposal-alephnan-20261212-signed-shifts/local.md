# Rational entries and lattice costs at finite primes

For $n\ge1$, use $i,j=0,\ldots,n-1$ and
$$
 c_k=4^{-k}\binom{2k}{k},\qquad
 \eta=\frac12\sum_{k\ge0}\frac1{(2k+1)^2c_k}\in\mathbb Q_2 .
$$
Write $\nu=\nu_2$, $\nu(2)=1$. At each prime, use the maximum
absolute value on arrays with $|p|_p=1/p$.

## 1. Two specializations

Let $T_0=0,\ T'_0=4X$, and iterate the recurrence and its
derivative at successive nonnegative integers,
$$
 T(z+1)=\frac{2z+2}{2z+1}T(z)+\frac{2z+2}{(2z+1)^2}.
$$
Use the symmetric pencil
$$
 H(X)_{ij}=
 \begin{cases}
 (T_j-T_i)/(j-i),&i\ne j,\\
 T'_i,&i=j.
 \end{cases}
 \qquad H(X)=H_0+XH_1,\qquad H_1=4\operatorname{diag}(1/c_i).       \tag{L1}
$$
Indeed all $T_i$ are rational and independent of $X$, and
the coefficients of $X$ in the derivatives follow by the
homogeneous recurrence.

In both completions use
$$
 T(z)=\sum_{k\ge0}\frac1{c_k}
          \left(\frac1{2k+1}-\frac1{2k+1+2z}\right).
$$
The series and its derivatives converge locally near the
nonnegative integers over the reals, since
$c_k\ge1/(2\sqrt k)$ for $k\ge1$ by induction. At two they
converge on the closed unit disk, since
$$
 f(k)=\nu(k!)=k-s_2(k),\qquad
 w_k=\nu(1/c_k)=k+f(k)
$$
by counting powers of two in factorials, with $s_2$ the
binary digit sum. In particular $\nu(\eta)=-1$.
In $(2z+1)T(z+1)-(2z+2)T(z)$ the summand telescopes as
$$
 (2z+2)\left(\frac{1}{c_k(2k+1+2z)}
             -\frac{1}{c_{k+1}(2k+3+2z)}\right).
$$
This gives the stated recurrence. At two $T'(0)=4\eta$.

For the real derivative use
$1/((2k+1)c_k)=\int_0^1(1-v^2)^k\,dv$ by integration by parts.
Multiplying by $y^{2k}$ and summing for $0<y<1$ gives
$\arcsin(y)/(y\sqrt{1-y^2})$ by the geometric series and
an elementary integral. Integrate in $y$ by monotone convergence
and put $y=\sin t$. Then
$$
 T'(0)/4=\frac12\int_0^{\pi/2}\frac{t}{\sin t}\,dt
         =-\int_0^1\frac{\log u}{1+u^2}\,du=G .
$$
The second equality uses integration by parts with
$\log\tan(t/2)$ and $u=\tan(t/2)$. The last uses the
geometric expansion, with summable absolute integrals.
Thus at $X=G$ over the reals and $X=\eta$ at two,
$$
 H(X)_{ij}=\frac12\sum_{k\ge0}
     \frac{1}{c_k(k+1/2+i)(k+1/2+j)}.                              \tag{L2}
$$
In particular the entries at $G$ are bounded, and $H_0,H_1$
have at most polynomial growth at infinity.

## 2. Odd primes

Let $R=[H_0\ H_1]$ and denote by $W(A)$ the array of all
maximal minors of a full row rank matrix $A$. We show
$$
 \sum_{p>2}\log\|W(R)\|_p\ \le\ (\Lambda+o(1))n^2,
              \qquad \Lambda=8/3+\log 2 .                          \tag{L3}
$$
Iteration of the recurrence before differentiation gives
$$
 \begin{aligned}
 c_i T_i&=\sum_{l<i}\frac{c_l}{2l+1},\\
 c_i T'_i&=4X+\sum_{l<i}\frac{c_l}{2l+1}
   \left(-\frac2{2l+1}+\sum_{t=l}^{i-1}
   \left(\frac1{t+1}-\frac2{2t+1}\right)\right).
 \end{aligned}
$$
The terms in parentheses are the logarithmic derivatives of
the inhomogeneous denominator and of the successive multipliers.
For odd $p$, $0\le\nu_p(c_i)\le\lfloor\log_p(2n)\rfloor$ by
the factorial formula. Every entry of $R$ thus has pole order
$O(\log_p(2n))$. This costs $O(n^{3/2}\log(2n))$ in (L3) for
$p\le\sqrt{2n}$, and primes above $2n$ cost nothing.
These formulas also give a common positive integral denominator
$\exp(O(n))$ for all entries of $R$ and of $M=-H_1^{-1}H_0$.
Indeed at two an entry costs $O(n)$ powers, the odd prices
through $\sqrt{2n}$ are sublinear in the log, and the prime
number theorem covers the rest. The cleared entries have size
$\exp(O(n))$ as well, by §1 and $c_i\le1$.

For $\sqrt{2n}<p\le2n$ call a label high if its residue in
$[0,p)$ exceeds $p/2$, low otherwise. We have $\nu_p(c_i)=1$
at high labels and zero elsewhere. Thus $T_i$ costs at most
two powers at high labels, one at low labels, and none
for $i<p/2$. Derivatives cost at most one more power and
are integral for $i<p/2$. In an off-diagonal entry of $H_0$,
take the larger label cost and add one only in a common residue.
The only nonzero entries of $H_1$ are diagonal with cost at
most one, and only high labels can cost a power there.

In any determinant term each row occurs once and each column
from either pool at most once. Write $x=p/n$.

* If $x\le2/3$, charge two to every low row and three to
  every high row. Equal residues must be of the same kind,
  so this suffices. The high count is
  $n/2-(p/2)\operatorname{dist}(n/p,\mathbb Z)+O(1+n/p)$
  by counting complete periods and the final partial period.
* If $2/3<x\le1$, charge one to each row, one extra to each
  high row and each high column of the first pool, and one
  extra to every row and first-pool column with label at least
  $p$. This covers all entries. Among two low labels, an
  extra power can be needed only if one is at least $p$.
  The total is at most $3n-p+O(1)$.
* If $1<x\le2$, charge two per high row and high first-pool
  column. Only a diagonal can cost three. This costs at most
  $4n-2p+O(1)$.

The errors sum to $o(n^2)$ after multiplication by $\log p$,
even summing over integers. The [prime number theorem, DLMF §25.16(i) (1), (3)](https://dlmf.nist.gov/25.16)
(**source statement checked**) gives $\sum_{p\le t}\log p=t+o(t)$
since the higher powers cost at most $\sqrt t\log t$.
Step approximation now gives the upper rate
$$
 \int_0^{2/3}\left(\frac52-\frac x2\operatorname{dist}(1/x,\mathbb Z)\right)dx
       +\int_{2/3}^1(3-x)\,dx+\int_1^2(4-2x)\,dx .
$$
The first integrand is continuous at zero by extension.
For $d(t)=\operatorname{dist}(t,\mathbb Z)$, two integrations
by parts on the linear pieces, with derivative jumps
$2(-1)^j$ at $j/2$, give
$$
 \int_{3/2}^\infty \frac{d(t)}{t^3}\,dt
   =\frac19-\frac13+2\sum_{j>3}\frac{(-1)^j}{j}
   =\frac{13}{9}-2\log2 .
$$
Substitution $t=1/x$ proves (L3).

## 3. Two dyadic weights

For any minor of $H(\eta)$ of size $m\le n$ we have
$$
            \nu(\det H(\eta)_{I,J})
                        \ge5m^2-O(n\log(n+2)).                     \tag{L4}
$$
Indeed truncate (L2) and use Cauchy–Binet. Each term uses a
set $K$ of $m$ indices. With $V$ the Vandermonde product
on an increasing list, the valuation by the Cauchy formula is
$$
       m(2m-1)+\nu V(I)+\nu V(J)+2\nu V(K)+\sum_{k\in K}w_k .
$$
For each increasing integer list of length $m$, the
Vandermonde is divisible by $\prod_{i<m}i!$ by evaluating the
binomial polynomials through degree $m-1$. The $w_k$ increase
strictly, so the unique minimum occurs at $K=[0,m-1]$.
It survives passage to the limit. This proves (L4) using
$f(i)=i+O(\log(i+2))$, and also gives nonvanishing.

For fixed $0\le R_2,\kappa\le10$ it follows that
$$
\begin{aligned}
 \log\|W([H(\eta)\ \ 2^{\lfloor R_2 n\rfloor}H_1])\|_2
      &\le-\left(5-\frac{(10-R_2)^2}{24}\right)n^2\log2
                                                  +o(n^2),\\
 \log\|W([2^{-\lceil\kappa n\rceil}H(\eta)\ \ H_1])\|_2
      &\le-\left(\frac56-\frac{\kappa}{6}-\frac{\kappa^2}{24}\right)
                                         n^2\log2+o(n^2).           \tag{L5}
\end{aligned}
$$
In fact the exact minimum valuation for
$[2^{-t}H(\eta)\ \ 2^r H_1]$ with integer $t,r$ equals
$$
 \min_{0\le m\le n}
 \left\{
  \sum_{j<n-m}(2+w_j+r)+m(2m-1)-tm+\sum_{j<m}(w_j+4f(j))
 \right\}.                                                       \tag{L6}
$$
Choosing $n-m$ columns of $H_1$ forces their diagonal entries.
Their least total valuation uses the first $n-m$ labels since
$w_j$ increases. The remaining rows are consecutive, and we may
choose the first $m$ columns of $H(\eta)$. Both Vandermondes
in (L4)'s proof then attain their lower bounds simultaneously.
This proves (L6). With
$t=m/n$, minimize $5t^2+(1-t)^2+R_2(1-t)$ or
$5t^2+(1-t)^2-\kappa t$ on $[0,1]$. This gives (L5).

**The dyadic exception.** We need $2\eta\ne r$ for rational
$r$. In fact $\eta$ is irrational. Otherwise $\det H(\eta)$
would be a nonzero rational by (L4), with ordinary log size
at most $O(n\log(n+2))$ by §1. At odd primes its total log
absolute value is bounded by (L3) plus $O_\eta(n)$ by expansion
in the two pools of columns. Its dyadic log absolute value is
at most $-(5\log2-o(1))n^2$. This contradicts the product formula,
since $5\log2>\Lambda$.
