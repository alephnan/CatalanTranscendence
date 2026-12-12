# Independent checks of the two analytic kernels

Run `python3 -B analytic.py | diff -u analytic_output.txt -`
in this directory, with Python 3.10 or later and its standard
library. The [script](analytic.py) computes the bounds from
[(R8)](analytic.md) and checks the signs, double poles and
normalization on all entries at $n=4,8,12$.
The [saved output](analytic_output.txt) records the resulting
intervals and counts. These are self-checks, separate from the
asymptotic proof.

Write $a_k=k+1/2$ and $v_k=(2k+1)c_k$. At $z=-a_k$ the
coefficients of orders $-2,-1$ in $S_X(z)$ are respectively
$$
 -v_k/4,\qquad
 v_k\left(e_k-\frac{2(X-G)}\pi\right),\qquad
 e_k=\frac{1-\log2}{2}-\sum_{j=1}^k\frac1{4j(2j+1)}.
$$
Indeed $S_X(1/2)=\log2+4(X-G)/\pi$ by (R3) and
$C(k+1/2)^{-1}=\pi(k+1/2)c_k$. Here one uses
$\sum c_k/(k+1)=2$, $\sum c_k/(k+1)^2=4-4\log2$,
from integration of $(1-t)^{-1/2}$ against $1,-\log t$ on
$[0,1]$. The second integral follows immediately by
$t=1-u^2$ and splitting $\log(1-u^2)$.
Now expand
$$
 S_X(z)=\frac{2z}{2z+1}S_X(z+1)+\frac{2z}{(2z+1)^2}.
$$
At $-1/2$ this gives the two initial coefficients, and at
$-k-1/2$ for $k>0$ the multiplier has value
$(2k+1)/(2k)$ and derivative $1/(2k^2)$, giving the formulas.
The alternating harmonic series gives
$e_k=\sum_{j>k}1/(4j(2j+1))\le1/(8k)$ for $k>0$.

The residue with the sign from (R4) at $X=G$ is
$$
 \frac{v_k}{(i-a_k)(j-a_k)}
      \left(-e_k-\frac1{4(i-a_k)}-\frac1{4(j-a_k)}\right).
$$
For $k\ge K=4097$ use $|a_k-i|,|a_k-j|\ge k/2$
and $v_k\le3\sqrt k$ to bound the omitted absolute sum
by $9/(K-1)^{3/2}$.
For (R2) subtract its $(0,0)$ entry $4G$ before truncating.
Writing $M=\max(|i|,|j|)$, the difference
between $1/((a_k+i)(a_k+j))$ and $1/a_k^2$ is at most
$10M/k^3$ for $k\ge K$ by direct subtraction.
Using $1/c_k\le2\sqrt k$ by induction for $k\ge1$ gives
tail bound $20M/(3(K-1)^{3/2})$.

For the coefficient of $X$ the residues sum to
$4\sum_{k\ge0}a_k c_k/(\pi(i-a_k)(j-a_k))$.
Off the diagonal this is
$4(iC(-i)-jC(-j))/(i-j)$ by partial fractions.
For $i=j\ge0$ it is $4(C(-i)-iC'(-i))=4/c_i$, using
the reciprocal identity in §1 of the analytic proof to obtain
$C'(-i)=-1/(i c_i)$ for $i>0$.
The script compares these expressions exactly against the
affine recurrence.

All truncations use outward integer rounding in units $2^{-128}$.
The two real series intervals must both contain the interval
from the recurrence, with width below $1/2000$.
For $\log2$ take 128 terms of $\sum 2^{-j}/j$.
For $G$ expand $1/(1+t^2)$ in powers of $(1-t^2)/2$ and
integrate against $-\log t$ from zero to one.
The term of index $k\ge0$ is $u_k\sum_{j=0}^k1/(2j+1)$ with
$u_0=1/2$, $u_{k+1}=u_k(k+1)/(2k+3)$, by differentiating
the beta integral for $t^s(1-t^2)^k$ at $s=0$.
The tail after 128 terms is at most $130\cdot2^{-128}$
since $u_k\le2^{-k-1}$.
The rates use the series of $2\operatorname{atanh}((x-1)/(x+1))$
through exponent 159, followed by a geometric tail bound.
