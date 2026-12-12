# Fricke moments and approximate slope matching

## Rate check

Let
$$
 G=L(2,\chi_{-4})=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},
 \qquad g=G/2,\quad \gamma=\pi^2/32,\quad \theta_r=g+r\gamma .
$$
Here $\chi_{-4}$ is the primitive character modulo four and
$r\in\mathbb Q$ is fixed. Irrationality of $\theta_r$ would
follow from integers $t,k$ with $0<|t\theta_r-k|\to0$.
We prove an exponentially decreasing **upper bound** with $t\ne0$
at every rational slope, keeping two real error bounds before
projection. Strict nonvanishing at the actual value remains open.

Take $s^2=2$, $\mathcal O=\mathbb Z[s]$ and $X_s=g+s\gamma$
at the two real signs. The two sequences in $\mathbb Q(s)$ solve
$$
 \begin{aligned}
 j^2 c_j&=[6j(j-1)+2-(2j-1)s]c_{j-1}-(j-1)^2c_{j-2}
                  &&(j\ge2),\\
 (A_0,A_1)&=(1,2-s),\qquad
 (B_0,B_1)=(0,(2+s)/8).
 \end{aligned}                                                      \tag{1}
$$
Define $\alpha=3+2\sqrt2$, $\beta=3-2\sqrt2$ using the positive
root. The change of variable $V(x)=x(1-x)/(1+x)$ is invariant
under $x\mapsto(1-x)/(1+x)$, the Fricke involution in the
Landen formula. The errors $A_j X_s-B_j$ at **both** signs are
positive moments supported on $[0,\beta]$. The homogeneous terms
can be filtered on the larger interval $[0,\alpha]$.

For $n=132m$, $m\ge1$, let
$$
 \begin{aligned}
 f(z)&=\big[z^{59}(1-6z)^5(1-6z+z^2)\big]^2,\qquad
             f(z)^m=\sum_{j=118m}^n c_j z^j,\\
 \mathcal A_i&=\sum_j c_j A_{j+i},\qquad
 \mathcal B_i=\sum_j c_j B_{j+i}\qquad(i=0,1).
 \end{aligned}                                                      \tag{2}
$$
The quadratic factor vanishes at both $\alpha$ and $\beta$.
With $w=(u,v_0)\in\mathcal O^2$ use the four integer coordinates
in the basis $1,s$ and their Euclidean norm. Write
$$
 \begin{aligned}
 P&=u\mathcal A_1+v_0\mathcal A_0=t+s y,\\
 Q&=u\mathcal B_1+v_0\mathcal B_0=k+s h,\qquad d=2y-rt.
 \end{aligned}                                                      \tag{3}
$$
Require only $t,k\in\mathbb Z$. The rank-four lattice $\Lambda$
of such inputs is measured by
$\|\iota(w)\|^2=\|w\|^2+e^{2\tau n}d^2$. This permits a small
rational $d$. Exact matching would require $d=0$.
The average of the two errors is $t\theta_r-k+\gamma d$.
Thus small norm in these coordinates controls the projected
value and each signed error.

The growth, decay, dyadic denominator and volume estimates are
$$
 \begin{aligned}
 A&=\tfrac1{132}\log\max_{0\le z\le\alpha} f(z)
                   =1.8172788158\ldots,\\
 \tau&=-\tfrac1{132}\log\max_{0\le z\le\beta} f(z)
                   =1.9014803908\ldots,\\
 \mu&=\tfrac{127}{66}\log2=1.3337832110\ldots,\qquad
 H=\tfrac14(A+\tau+\mu+2)=1.7631356044\ldots,\\
 \delta&=\tau-H=0.1383447864\ldots .
 \end{aligned}                                                      \tag{4}
$$
The lattice estimate charges $\mu$ for integral $t$, the full
odd squared lcm cost $2$ for $k$ and $A+\tau$ for the weighted
coordinate $d$. It needs $\delta>0$.
The separate $t\ne0$ argument also needs
$$
 \begin{aligned}
   2-\kappa-\mu+\delta&=0.0058242016\ldots>0,\\
   v-\kappa&=0.4405257672\ldots>0,\qquad v=\tfrac{59}{33}\log2,\qquad
   \kappa=2\left(\tfrac7{66}\sum_{j=1}^8\frac1j+\tfrac19\right).
 \end{aligned}
$$
Here $v$ is the dyadic gain for the residual $Q-\rho P$ in
[(L3)](lattice.md) and $\kappa$ counts primes for which the
two filtered rows cross a multiple of the prime. We obtain
$A+H<3.5805$ as an upper exponent for both primitive height
and coefficient length. The quotient $(A+H)/\delta<25.881$
compares these two upper estimates. It is **not** an irrationality
measure, and the unrestricted problem of obtaining an upper
bound on a single scalar value already has elementary methods.

**Three sizes.** All entries are natural logs divided by $n$.
The first three take maxima over the two signs, and over both
filtered rows where applicable. The last five use $r=2$ and the
input found by the [sign test](lattice.md#nonvanishing-tests).
Write $D=\gcd(t,2k)>0$. The primitive positive-leading polynomial
is $\operatorname{sgn}(t)(tX-2k)/D$, with coefficients listed in
ascending powers in the witnesses.
At $X=G+r\pi^2/16=2\theta_r$ its absolute value is exactly
$2|t\theta_r-k|/D$. The factor two leaves the upper exponents
unchanged.
The last column takes the larger of the two absolute signed errors
before any primitive reduction.

| $n$ | growth | error | determinant | input | height | length | value | signed |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|132|1.811752|−1.921121|−0.148046|1.742976|3.503545|3.506438|−0.177271|−0.184436|
|264|1.813251|−1.912605|−0.118745|1.745430|3.530234|3.531681|−0.169933|−0.168777|
|396|1.814093|−1.909404|−0.108253|1.753867|3.543851|3.544816|−0.160286|−0.156565|

See [output](output.txt), [exact witnesses](witnesses.json)
and [control method](scope.md). The individual signs here
are finite checks.

### Adjacent control and comparisons

For the unfiltered pair $(A_n,B_n),(A_{n-1},B_{n-1})$ one
has $A=\tau=\log\alpha$, $\mu=v=2\log2$ and $\kappa=0$.
The rank-three volume with $d=0$ gives input exponent
at least $2.01177$, even at its best slope. This exceeds
$\tau=1.76274\ldots$. The rank-four norm gives a positive
margin $0.0347999\ldots$ for every rational $r$.

At the best exact-match slope $r=3/2$, the first three
data columns give the rank-three log covolume, primitive
height and absolute value for an exhibited vector.
The other columns use the adjacent rank-four lattice at $r=2$.
All logs are divided by $n$ as above.

| $n$ | exact volume | height | value | rank-four volume | height | value |
|---:|---:|---:|---:|---:|---:|---:|
|40|5.587885|3.316654|−0.004384|6.491766|3.132017|−0.207345|
|80|5.703994|3.526708|0.120290|6.763785|3.251244|−0.120803|
|120|5.868884|3.606251|0.162360|6.755295|3.357586|−0.101812|

For an intermediate example, replacing $f$ by
$z^{18}(1-6z)^2$ and taking $n=20m$ gives
$A=11\log\alpha/10$, $\tau=-\log((3/20)^9/10)/10$
and $\mu=19\log2/10$. Here the critical point is $3/20$,
$v=9\log2/5$ and
$\kappa=(1+\sum_{j=1}^9 1/j)/5$. The same argument gives
$\delta=0.1392494\ldots$ and $(A+H)/\delta=26.839875\ldots$.
The growth maximum is now at $\alpha$, and the positive
part of (M8) still concentrates there.

For a numerical benchmark, substituting
$A=2.53009609\ldots,\ \tau=1.79037131\ldots,\ \mu=39\log2/80$
from the cubic design of
[#142, (3)–(6)](../PER-proposal-alephnan-20261212-filtered-cubic/proof.md)
into the rank-four volume expression gives
$\delta=0.1257771\ldots$ and $(A+H)/\delta=33.350177\ldots$.
These are comparisons of the formulas only. That package
uses an exact direction in rank three. No cubic theorem is
needed for the Fricke results.

### Numerical bounds in (4)

Away from the zeros of $f$, $132^{-1}\log f$ is strictly concave
on each intervening interval by factorization into linear terms.
Its stationary points solve
$$
 59(1-6z)(1-6z+z^2)-30z(1-6z+z^2)+z(1-6z)(2z-6)=0.
$$
They lie in intervals of width $10^{-15}$ starting at
$0.151857335876225$, $0.170915737303484$ and
$5.740358239951603$, respectively, by substitution.
The respective log rates are in $(-1.902,-1.901)$,
$(-1.942,-1.941)$ and $(1.817,1.818)$.
In particular the growth maximum is unique and lies above four.
[Exact rational checks](rates.py) use monotonicity of each
factor on these small intervals. After scaling the argument
of each logarithm by a power of two into $[1,2]$, they sum
$2\sum_{i=0}^{15} z^{2i+1}/(2i+1)$ for $z=(x-1)/(x+1)$
with tail at most $2z^{33}/(33(1-z^2))$.

## Results

**Theorem (proved here, rung none).**

1. The moments in [(M4)](moments.md) solve (1), with both
   positive densities (M6). The estimates (M7) and (M9)
   hold at both real signs. In particular the unscaled
   two-row determinant is positive for all sufficiently
   large $m$, with log rate $A-\tau<0$.
2. Fix any odd prime $p$, $\chi=(-1)^{(p-1)/2}$ and
   $\omega=4^{1-p}$. Define $\dot A_j$ by differentiating
   at $h=0$ the recurrence
   $$
   \begin{aligned}
   T_{-1}&=0,\qquad T_0=1,\\
   (j+h)^2T_j&=\big[6(j+h)(j+h-1)+2-(2j+2h-1)s\big]T_{j-1}
                       -(j+h-1)^2T_{j-2}\qquad(j\ge1).
   \end{aligned}                                                     \tag{5}
   $$
   For every $0\le l,j<p$ the congruences
   $$
   \begin{aligned}
     A_{lp+j}(s)&\equiv\omega^l(A_j(s)+lp\dot A_j(s)) A_l(\chi s),\\
     p^2 B_{lp+j}(s)&\equiv\chi\omega^l(A_j(s)+lp\dot A_j(s)) B_l(\chi s)
                                                \pmod{p^2}
   \end{aligned}                                                     \tag{6}
   $$
   hold in $\mathbb Z_{(p)}[s]$, including offsets where $A_j$ is a
   nonunit. See [the common-multiplier proof](primes.md).
3. For the adjacent exact-match lattice, write $B_l/A_l=x_l+s y_l$.
   Its log covolume divided by $n$ tends to
   $\log\alpha+4\log2+2$, less $1/(l(l+1))$ if
   $r=\pm x_l/y_l$ for some $l\ge1$. Such an $l$ is unique if
   it exists. This computes the volume criterion, without
   excluding exceptional short vectors. See [(L8)](lattice.md).
4. For every fixed rational $r$ and every sufficiently large
   $n=132m$ there is a nonzero input $w\in\Lambda$ with
   $\|\iota(w)\|\le e^{(H+o(1))n}$. Every sequence of nonzero inputs
   meeting this bound satisfies, eventually,
   $$
   \begin{aligned}
     &t\ne0,\qquad |t|+|k|\le e^{(A+H+o(1))n},\\
     &|d|,\quad |P X_s-Q|\ \ (s=\pm\sqrt2),\quad
                        |t\theta_r-k|\ \le e^{(-\delta+o(1))n}.
   \end{aligned}                                                     \tag{7}
   $$
   The projected height and value upper bounds hold after
   primitive reduction too. The same result holds for adjacent
   rows with their parameters above at all large $n$.
   See [the lattice proof](lattice.md).

**Decision.** Approximate matching permits short inputs even
in the adjacent design where the exact rank-three volume test
fails at every rational slope. In the filtered design (2) the
next step is strict nonvanishing of the projected scalar at
unbounded indices. The [available tests](lattice.md#nonvanishing-tests)
use a sign condition, rank, a lower bound on a minimum, or the
dyadic valuation of the raw leading coefficient.
For example a proof that the shortest nonzero length in
$\iota(\Lambda)$ exceeds $e^{1.7171n}$ for unbounded $n=132m$
would suffice. The estimates here prove no new irrationality,
linear independence or degree exclusion.
