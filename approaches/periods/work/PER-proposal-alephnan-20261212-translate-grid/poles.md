# The two rational germs and the first finite places

## 1. Family and endpoint

We use the convolution in [the trace construction, (5)–(7)][trace].
All measures have finite support, rational weights and positive real
algebraic atoms. The product $*$ means convolution under multiplication.
Let $\mu$ be supported on totally positive algebraic units, invariant
under Galois conjugation, and taken to $-\mu$ by inversion of the atoms.
Allow $\mu=0$. Set
$$
 \nu=\delta_1-\tfrac32\mu+\tfrac12\mu*\mu*\mu,\qquad
 T(x)=\int_0^x\frac{\arctan z}{z}\,dz,\qquad
 A(x)=\int T(vx)\,d\nu(v).
$$
Start on the positive axis including zero. Fix $H=a/b\in\mathbb Q$
with $a\ge0$, $b>0$, $\gcd(a,b)=1$ and use
$$
 h(x)=\frac{(H+1)x}{1+Hx},\qquad w(x)=xh(x),\qquad
 F(x)=A(x)+A(h(x))-A(w(x)).                                      \tag{P1}
$$
The earlier example uses $H=10^7$. Its [cubic orbits, §3][trace]
satisfy the hypotheses directly. For each $-2\le s\le2$ the cubic
$X^3-(10+s)X^2+10X-1$ has signs $-,+,-,+$ at $1/12,1/5,2,12$.
Using $s=\zeta+\zeta^{-1}$ over all roots of unity of a fixed order
dividing an integer gives complete sets of positive algebraic units
with multiplicities. Differences with inverse sets, including
rational linear combinations of those differences, qualify. In
particular delay choices with first moment one have $\mu\ne0$.
We use no bound on their Taylor denominators.

The atom at one of $\nu$ has mass one, because the other two terms
are antisymmetric. Every complete conjugacy orbit of positive units
has zero logarithmic sum by the norm. Thus $\nu$ has logarithmic
moment zero. By differentiating and evaluating at one,
$T(v)-T(1/v)=(\pi/2)\log v$ for positive $v$. Pair the terms away
from one to obtain $A(1)=T(1)$. Termwise integration and absolute
convergence at one give $T(1)=G=\sum_{j\ge0}(-1)^j/(2j+1)^2$.

We have $F(0)=0,\ F(1)=G$. At zero all coefficients are rational
by the complete orbits and the power series for the arctangent.
Write $L(x)=x A'(x)=\int\arctan(vx)\,d\nu(v)$. Then
$$
                  L'(x)=\int\frac{v}{1+v^2 x^2}\,d\nu(v)
                        \in\mathbb Q(x).
$$
At one, $A(x)=G+L(1)\log x+Q(x-1)$ with $Q\in y^2\mathbb Q[[y]]$,
by integrating $L'(x)$ and then dividing by $x$ and integrating.
The logarithms cancel in (P1), since $w=xh$. In particular
$F(1+y)-G\in y^2\mathbb Q[[y]]$. These two rational jets are the
only Taylor data used, apart from additive algebraic translations
and substitution.

## 2. Singularities survive substitution

Let $S$ be the union of the preimages of $\{\pm i/v:v\in
\operatorname{supp}\nu\}$ by $x,h,w$ on the complex sphere. They are
finite, nonzero, different from $1$, and ordinary simple preimages.
For $H>0$ the only finite critical points of $w$ are $0,-2/H$,
mapping to real values. For imaginary nonzero $x$, the real part of
$h(x)$ is positive, and that of $w(x)$ negative. Also $h(x)$ and
$w(x)$ cannot both be imaginary nonzero since their ratio would
make $x$ real. Thus the three preimage sets are disjoint. For $H=0$
the first two coincide, with the same sign, and the last is disjoint.

Each point in $S$ is a logarithmic singularity of the derivative of
**every** continuation. In fact
$$
  F'(x)=\frac{L(x)-L(w(x))}{x}
          +\frac{L(h(x))-L(w(x))}{x(1+Hx)} .                       \tag{P2}
$$
The simple pole of $L'$ at $\pm i/v$ has nonzero residue, and the
coefficient of the corresponding local logarithm in (P2) is
nonzero at each preimage. At a preimage under $w$ this uses
$2+Hx\ne0$.

Take any number field $K$ and nonconstant $\varphi\in K(t)$ fixing
0 and 1. Use $\Phi=F\circ\varphi$ for either germ, with an arbitrary
additive constant. At a finite point $\beta$ over $S$ with local
degree $e$, $\Phi'$ has an analytic term plus an analytic multiplier
of $\log(t-\beta)$ of order exactly $e-1$. All these statements
also hold after every complex embedding of the coefficients of
$\varphi$. In particular a planar chart on which a germ is
single-valued holomorphic cannot contain such a point.

For arithmetic we need a **single polynomial differential operator**
$\mathcal P$ over $K$ such that $\mathcal P\Phi$ is rational with
a genuine pole at every such finite point. Here the derivative
coefficients are chosen to avoid losing poles under ramification.

In the pullback of (P2) write $\Phi'=\sum_{l=1}^k r_l U_l$ where
$r_l$ are independent rational functions,
$$
 r_1=\varphi'/\varphi,\qquad
 r_2=\varphi'/(\varphi(1+H\varphi)),
$$
and $U_l$ are the displayed differences of $L$ terms. For $H=0$
use just $r_1$ and add the two differences. Then $k=1$ or $2$ and
$U_l'\in K(t)$. Form a determinant with columns
$r_1,\ldots,r_k,\Phi'$ and rows the derivatives of orders
$0,1,\ldots,k-1,M$, where $M$ is large. Subtract from the last column the combination of the first $k$
columns with multipliers $U_l$. Only derivatives of
positive order of the $U_l$ remain there, so the determinant is
rational.

The leading coefficient on $(\Phi')^{(M)}$ is the nonzero
Wronskian of the $r_l$ (for $k=2$ their ratio is nonconstant).
All coefficients in this differential expression are regular at
each finite $\beta$ over $S$. Near such a point the term with
derivative $M\ge e$ has a polar part of order $M-e+1$ before
multiplication by the Wronskian, since
$(t-\beta)^{e-1}\log(t-\beta)$ has this property. The lower
derivatives have poles of order at most one apart from possible
logarithms. For $M$ sufficiently large, simultaneously at the
finitely many points, the leading pole survives multiplication by
the Wronskian and cannot cancel. Clear the rational coefficients
of the differential expression by a common polynomial denominator
nonzero at those points. This gives $\mathcal P$, with no term of
order zero in $\Phi$.

## 3. Consecutive coefficients at fixed primes

Use the absolute values on $K$ extending the usual absolute values
of $\mathbb Q$, weighted by $n_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]$
at $v\mid p$, and by local degrees divided by $[K:\mathbb Q]$
at infinity. They give the product formula with these weights.
One may enlarge $K$ to split the finite sets used in the proof
without changing weighted sums of log norms of vectors over $K$.

At $c=0,1$ write $y=t-c$, $\Phi=\sum f_j y^j$, allowing any constant
term, and write $\mathcal P\Phi=P(y)/Q(y)$ in lowest terms with
$Q(0)\ne0$. Let $\mathcal B$ be the finite preimages of $S$ and put
$$
          M_{v,c}=\max_{\beta\in\mathcal B}|1/(\beta-c)|_v .
$$
For some fixed positive integer $l$ and all $j$ sufficiently large,
$$
         \max_{0\le i<l}|f_{j-i}|_v
                    \ \ge\ C_v M_{v,c}^{\,j}                         \tag{P3}
$$
at every finite place, with $C_v>0$ and $C_v=1$ outside a fixed
finite set. Neither $l$ nor the constants depend on the translate.

To see this, let $d=\deg Q$, $R=P/Q=\sum r_j^* y^j$ and
$J>\deg P$. The polynomial $P-Q\sum_{j<J}r_j^* y^j$ has its
support in $[J,J+d-1]$. Its coefficients there use only $Q$
and $r_J^*,\ldots,r_{J+d-1}^*$, by taking the omitted tail.
Evaluation at $\xi=\beta-c$ gives $P(\xi)\ne0$. Hence
$$
 \max_{J\le j<J+d}|r_j^*|_v
 \ \ge\ \frac{|P(\xi)|_v\,|\xi|_v^{-J}}
       {\|Q\|_v\max(1,|\xi|_v^{d-1})}
$$
with the maximum coefficient norm. Each $r_j^*$ is a fixed-width
combination of $f_{j-h},\ldots,f_{j+h}$ for some fixed $h$, with
multipliers bounded in $v$-norm by the maximum norm of the polynomial
coefficients of the translated operator. Derivative multipliers are
integers. Place the above interval so its right end plus $h$ is the
index in (P3), and take a maximizing $\beta$. All losses are fixed
and are units outside finitely many places. This proves (P3). A
radius of convergence alone would only control a limsup.

Write $R_{c,j}$ for the row of Taylor coefficients of order $j$
for the columns $t^i Y^k$, $0\le i<N$, $0\le k\le m$, $m\ge1$,
after putting $Y=\Phi$. Once $N\ge l$ the columns $(t-c)^i Y$,
$0\le i<l$, give (P3) as a lower bound for the row norm by
integral binomial expansion. Bounded initial indices are harmless
since the row contains a unit on the polynomial columns for $j<N$.
Thus, with $\Lambda_c=\sum_{v\nmid\infty}n_v\log M_{v,c}$,
$$
 \sum_{j<k_c}\sum_{v\nmid\infty}n_v\log\|R_{c,j}\|_v
                  \ge \tfrac12 k_c^2\Lambda_c-O(k_c+1).              \tag{P4}
$$
In particular including negative log norms, as occurs after removing
all common row content, is legitimate. Individual fixed places in
this inequality can also be used separately.

[trace]: https://github.com/alephnan/CatalanTranscendence/blob/77b17daef3df97bae7b5f4b42705fc0f2fde7b29/approaches/periods/work/PER-proposal-alephnan-20261211-trace-series/proof.md
