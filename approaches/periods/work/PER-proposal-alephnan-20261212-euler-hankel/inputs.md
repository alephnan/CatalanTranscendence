# The trace input

We use the sign change $U(x)=Z_K(-x)$ from
[the trace construction, §§3–5](../PER-proposal-alephnan-20261211-trace-series/proof.md)
at `466d07612b41826fda7f069b4fe25056935850b8`.
The following verifies the ingredients here. All constants in the
new estimates may depend on the fixed odd $K\ge3$.

## An integral sequence

For $s=\zeta+\zeta^{-1}$ take the three roots of
$$
 P_s(Z)=Z^3-(10+s)Z^2+10Z-1.
$$
They are positive algebraic units of product one. Indeed for
$-2\le s\le2$ the signs at $1/12,1/5,2,12$ alternate starting
negative. For a positive real $v$ write $[v]$ for unit mass at $v$.
Form the signed measure
$$
 \mu=\tfrac12\sum_{d=1}^{K+2} c_d
  \sum_{\zeta^d=1}\ \sum_{P_s(\rho)=0} ([\rho]-[1/\rho]),
 \qquad M(n)=\int v^n\,d\mu(v).
$$
Here are explicit instructions for the integers $c_d$.
With $P=1-10z+10z^2-z^3$ solve
$$
 a/(1+a^2)=z/P,\qquad b/(1+b^2)=-z^2/P
$$
in $z\mathbb Z[[z]]$ by successive coefficients. The factors
$E_d=(1-b^d)/(1-a^d)$ start with $1+z^d$.
Successively choose $c_1,\ldots,c_K$ so $\prod E_d^{c_d}$
agrees with $(1-z)^{-1}$ through order $K$, then increase $c_K$
by 2. Put $c_{K+1}=\sum_{d\le K}d c_d$, $c_{K+2}=-c_{K+1}$.
These last choices make $\sum_d d c_d=0$.

In fact $\sum_{n\ge1} M(n) z^n/n=\log E$, where
$E=\prod_d E_d^{c_d}$. For each cubic, the sum for the differences
of root powers before multiplying by $c_d/2$ is the logarithm of
$(P+s z^2)/(P-sz)$. Substitute the expressions for $a,b$ above.
The two factors involving $a$ are $(1-\zeta a)(1-\zeta^{-1}a)$,
and likewise for $b$. Their products over the $d$ roots are squares.
The factors independent of $\zeta$ cancel by the weighted sum of
the $c_d$. This proves the identity. In particular
$$
 M(n)=1\ (1\le n<K),\qquad M(K)=1+2K.
$$
Factoring $E=\prod_{j\ge1}(1-z^j)^{-e_j}$ with integer $e_j$ by
successive coefficients gives $M(n)=\sum_{j\mid n} j e_j$.
Thus all moments at nonnegative integers are integral and, for
$p\mid n$, $M(n)-M(n/p)$ is divisible by $p^{v_p(n)}$.

## Coefficients and value

Let $*$ denote multiplicative convolution of measures, and set
$$
 \nu=[1]-\tfrac32\mu+\tfrac12\mu*\mu*\mu,\qquad
 W(u)=(u-1)^2(u+2)/2.
$$
The $n$th moment of $\nu$ equals $W(M(n))$, an integer for
$n\ge1$. Its support is in $[1/\Lambda,\Lambda]$, $\Lambda=12^3$.
Define
$$
 T(z)=\int_0^z \frac{\arctan t}{t}\,dt,\qquad
 U(x)=\int\frac{T(v\sqrt x)}{\sqrt x}\,d\nu(v)
     =\sum_{j\ge0} u_j x^j,\qquad
 u_j=\frac{(-1)^j W(M(2j+1))}{(2j+1)^2}.
$$
The series identity near zero follows by integration. The positive
branch gives $U(1)=G=L(2,\chi_{-4})$ with the odd primitive character
modulo four and no shift. Indeed $T(1)=G$ by its series,
$T(v)-T(1/v)=(\pi/2)\log v$ by differentiation, and $\nu-[1]$
changes sign under inversion and has zero logarithmic moment.
The latter holds for $\mu$ by the cubic root products and passes to
its convolution cube by additivity of the logarithm.

The order is $s_0=(K-1)/2$. For each nonzero coefficient put
$n=2j+1$. At every odd prime one has
$$
 v_p(u_j)\ \ge\ -2\min\{v_p(n),\lfloor\log_p(n/K)\rfloor\}.
 \tag{1}
$$
Indeed with $e=v_p(n)$ and $f=\lfloor\log_p(n/K)\rfloor<e$,
divide $n$ by $p$ successively down to $n/p^{f+1}<K$. The moment
congruence gives $M(n)\equiv1\pmod {p^{e-f}}$, so the square in
$W$ cancels the indicated powers. The case $f\ge e$ is immediate.
There are no dyadic denominators. For sufficiently large primes
$p$, the first negative valuation is exactly $-2$ at
$j=(Kp-1)/2$, since $W(M(Kp))\equiv 2K^2(2K+3)\pmod p$.

Let $\lambda$ be the largest support point of $\nu$ after equal
atoms are combined. It exceeds one. Indeed $M(1)=1$ and the
inversion antisymmetry imply that $\mu$ has a largest atom location
$w>1$. Then $w^3=\lambda$ occurs with nonzero mass.
Consequently $u_j\ne0$ eventually and
$\log |u_j|=2j\log\lambda+O_K(\log(j+2))$ there.

Finally the finite signed measure $\omega$ obtained by pushing
$v(-\log t)\,dt\,d\nu(v)$, $0<t<1$, forward by $y=v^2t^2$ gives
$$
 U(x)=\int\frac{d\omega(y)}{1+yx}.
 \tag{2}
$$
The identity follows by coefficient comparison and continues $U$
to the plane cut along $(-\infty,-1/\lambda^2]$.
This measure has total mass zero since $U(0)=0$, finite absolute
logarithmic moment and finite absolute negative moments of
orders less than $1/2$.

## A uniform bound for the total variation

We give the estimate of
[the trace construction, end of §3](../PER-proposal-alephnan-20261211-trace-series/proof.md)
for use in the varying-$K$ corollary. Let $\gamma_d$ denote the
successive exponents from matching $(1-z)^{-1}$ indefinitely without
the increment or the two balancing terms. Define the formal series
$J(z)=\prod_{d\ge1}(1-z^d)^{-\gamma_d}$. Thus
$J(a(z))/J(b(z))=(1-z)^{-1}$. The functions $a,b$ are analytic near
zero by the implicit function theorem. With $h$ the local inverse
of $a$ and $\phi=b\circ h$, we get
$$
 J(z)=J(\phi(z))/(1-h(z)),\qquad \phi(z)=O(z^2).
$$
This determines all coefficients from $J(0)=1$. In a sufficiently
small disk $|\phi(z)|\le|z|/2$ and $|h(z)|\le2|z|<1/2$.
The product of $(1-h(\phi^{\circ j}(z)))^{-1}$ over $j\ge0$
therefore converges locally uniformly to a nonvanishing analytic
solution. Cauchy's estimate applied to $zJ'(z)/J(z)$ bounds
$\sum_{d\mid n}d\gamma_d$ in absolute value by $C^n$ for an absolute
$C>1$. Möbius inversion gives $|\gamma_n|\le C^n$.
Increasing the absolute constant absorbs the increment, the two
balancing terms, the $O(d)$ mass bound per orbit of order $d$,
and the cubic convolution. Consequently $\|\nu\|_{\rm TV}\le C^K$.
