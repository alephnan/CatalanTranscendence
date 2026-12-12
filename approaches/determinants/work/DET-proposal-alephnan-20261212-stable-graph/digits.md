# Raw rational moments and their leading reduction

Use the row basis and notation of [§2 of the proof](proof.md). These calculations reproduce [the differential-orbit formulas](scope.md) (P1)–(P5) for this normalization.

## 1. Rational entries

Use the monomial columns $x^j$ before filtering. Put
$m_i=\int_{-1}^1 t^i |t|(1-t^2)^{-1/2}\,dt$ for $i\ge0$, with
$m_{-1}=0$. For odd $i$ this vanishes. For even $i\ge0$,
$m_i=2/((i+1)c_i)$ by integration by parts, where
$c_i=2^{-i}\binom i{i/2}$ and $c_i=0$ for all other indices.
With the two row weights in (R2) separated and without $-3/2$,
the monomial entries are
$$
  M_0(i,j)=\sum_{k\ge0}\frac{m_{i+k}}{j+k+1},\qquad
  Z_0(i,j)=\sum_{k\ge0}\frac1{(i+k+1)(j+k+1)} .
$$
The geometric expansion is absolutely integrable by integrating in
$x$ first with $|t|$, leaving at most a logarithm times the original
integrable weight. For $K^-_i=M_0(i,0)$ and $K^+_j=M_0(0,j)$ one has
$$
 \begin{aligned}
 iK^-_i&=(i-1)K^-_{i-2}+m_{i-2}+m_{i-1} &&(i\ge1),\\
 (j-1)K^+_j&=(j-2)K^+_{j-2}+2/(j-1) &&(j\ge2).
 \end{aligned}                                                       \tag{P1}
$$
Drop zero multiples. Use $(i+1)m_i=i m_{i-2}$ for positive $i$.
In the first recurrence subtract the summands at the same index
$k$ to get $m_{i+k-2}-m_{i+k}$. In the second pair the summands at
$k-2,k$ for $k\ge2$ to get $m_{k-2}-m_k$. Include the two terms
omitted in the second sum.

For $M_0(0,0)$ integrate first in $x$, pair $t$ and $-t$ and set
$t=\sin\phi$. The integral of $\log((1+\sin\phi)/(1-\sin\phi))$
on $(0,\pi/2)$ becomes $-4\int_0^1\log y/(1+y^2)\,dy$ by
$y=\tan(\pi/4-\phi/2)$. This is $4G$ by integration of the series.
The value $K^+_1=\sum_{k\ge1}1/(2k^2 c_{2k})=\pi^2/4$ follows by
introducing $x^{2k}$ in that series. The result is $(\arcsin x)^2$
since both solve $(1-x^2)f''-xf'=2$ with zero initial data, and
one can increase $x$ to one. Thus $K^+_1=3\zeta(2)/2$ by the
[Basel identity, DLMF (25.6.1)](https://dlmf.nist.gov/25.6.E1).

Use $k^\pm$ for the same recursions with $k^-_0=k^+_0=k^+_1=0$.
Write $H_i^{(a)}=\sum_{d=1}^i d^{-a}$, and put
$$
 \begin{aligned}
 M^0(i,j)&=\begin{cases} k^-_{i-j} & i\ge j,\\ k^+_{j-i}& i<j\end{cases}
            -\sum_{l=0}^{\min(i,j)-1}\frac{m_{i-l-1}}{j-l},\\
 Z^0(i,i)&=-H_i^{(2)},\qquad
 Z^0(i,j)=(H_i^{(1)}-H_j^{(1)})/(i-j)\quad(i\ne j).
 \end{aligned}
$$
Then $Z_0=Z^0+{\bf1}_{i=j}\zeta(2)$ by partial fractions. Using
$M_0(i,j)-M_0(i+1,j+1)=m_i/(j+1)$ and (P1) gives
$M_0=M^0+4G c_{i-j}+\tfrac32\zeta(2)c_{j-i-1}$.
The contact (R1) cancels the two $\zeta(2)$ contributions. In particular
the raw columns for $b\le j<L$ are
$$
 B_j^0=M^0(P,j)-\tfrac32 Z^0(D_*,j),\qquad
 A_j^0=4\sum_i [t^i]P\ c_{i-j},                                    \tag{P2}
$$
where a polynomial in the first argument acts linearly. The slope columns are integral at every odd prime. The actual matrix columns apply the filter $x^b(1-x)^q$ to the raw powers.

## 2. Two powers of an odd prime

Put $h_z=c_z$ for even nonnegative $z$ and
$h_z=1/(z c_{z-1})$ for odd positive $z$. Thus
$h_{z+2}/h_z=(z+1)/(z+2)$. Division in (P1) gives
$$
 \frac{k^-_u}{h_u}=
 \begin{cases}
  \sum_z 2/(zh_z)^2&u\ \text{even},\\
  \sum_z 2/z &u\ \text{odd},
 \end{cases}\qquad
 \frac{k^+_{u+1}}{h_u}=\sum_z 2/(z^2 h_z).                         \tag{P3}
$$
The sums use $0<z\le u$ of the parity of $u$.

Fix $2\sqrt H<p\le H$, $p$ odd, and put
$e=(p-1)/2$, $\epsilon=(-1)^e$, $E(t)=(1-t^2)^e$.
For $0\le r<p$, $E_r=[t^r]E\equiv c_r$ and
$E_{p-1-r}=\epsilon E_r$. For $z=ap+r\le H$ we have
$$
\begin{array}{c|cc}
 &r\ \mathrm{even}& r\ \mathrm{odd}\\ \hline
 z\ \mathrm{even}&h_z\equiv E_r h_a&v_p(h_z)=1\\
 z\ \mathrm{odd}&p h_z\equiv\epsilon E_r h_a&v_p(h_z)=0 .
\end{array}
$$
For even $z$ compare binomial coefficients by
$(1+X)^p\equiv1+X^p$. The low digit of $z/2$ is $r/2$ or
$(p+r)/2$ respectively, with a single carry in the second case.
For odd $z$ and odd $r$ use the unit formula directly. For odd $z$
and even $r$ start at $ap$ using $c_{ap-1}\equiv\epsilon c_{a-1}$
and increment by two. Here $H<p^2/4$.

Consequently, with integral left sides at $p$,
$$
 \begin{aligned}
 p m_{z-1}&\equiv E_{p-1-r}m_{a-1},\\
 p^2 k^-_z&\equiv E_{p-1-r}k^-_a,\qquad
 p^2 k^+_{z+1}\equiv E_r k^+_{a+1}.                               \tag{P4}
 \end{aligned}
$$
Use $m_{z-1}=2h_z$ when $z$ is odd, zero otherwise. For odd $z$,
allocate one factor $p$ to $h_z$ and one to the sums of (P3).
Only odd multiples $jp$ survive, contributing $2/j$ or
$2/(j^2\epsilon h_j)$ respectively. For even $z$ use both factors
on the sums. The plus sum uses just even multiples $jp$ with terms
$2/(j^2 h_j)$. In the minus sum a prefactor with odd $r$ kills the
reduction. With even $r$ the contributing terms are the full blocks
$jp-i$, $j=2,4,\ldots,a$, $i=0,2,\ldots,p-1$. Stepping down by two
multiplies $p/(z h_z)$ by $(z-1)/(z-2)$, so
$p/((jp-i)h_{jp-i})\equiv c_i/(j h_j)$. Use
$\sum_{i=0}^{p-1}E_i^2=\binom{2e}e\equiv\epsilon$ to get (P4).

For $j=pJ+l$, $0\le l<p$, put $I=\lfloor(i-l)/p\rfloor$ and
$r=(j-i-1)\bmod p$, in $[0,p)$. With $M^0(-1,J)=k^+_{J+1}$,
$$
 p^2 M^0(i,j)\equiv E_r M^0(I,J),\qquad
 p^2 Z^0(i,j)\equiv{\bf1}_{i\equiv j\bmod p} Z^0(\lfloor i/p\rfloor,J).
$$
In the first formula apply (P4) to the boundary. In the subtracted
sum of §1 only denominators $kp$ remain. For $i\ge j$ write
$i-j=dp+\rho$ to get $E_r\sum_{k=1}^J m_{d+k-1}/k$ for this sum
after scaling. For $i<j$ write $j-i-1=dp+\rho$ to get
$E_r\sum_{k=d+2}^J m_{k-d-2}/k$ instead, with a possible earlier
term zero by $m_{-1}=0$. The second formula follows from
$p^a H_i^{(a)}\equiv H_{\lfloor i/p\rfloor}^{(a)}$.
Since $i+1+r=(I+1)p+l$, for $Q=t E P$ we obtain
$$
 X_{pJ+l}:=p^2 B^0_{pJ+l}\bmod p
  =\sum_{u\ge0}\left(M^0(u-1,J)[t^{pu+l}]Q
            -\tfrac32 Z^0(u,J)[t^{pu+l}]D_*\right).                 \tag{P5}
$$
