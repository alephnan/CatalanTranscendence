# Integral output, covolume and the projected value

Use (1)–(6) of the [main note](proof.md). Write
$\nu(2)=1$ for the valuation on $\mathbb Q_2(\sqrt2)$.
For $x,y\in\mathbb Q_2$ it satisfies
$\nu(x+s y)=\min(\nu(x),\nu(y)+1/2)$.

## Dyadic estimates

The Wronskian and the valuation of the homogeneous terms are
$$
 A_{j-1}B_j-A_j B_{j-1}=\frac{B_1}{j^2},\qquad
 \nu(A_j)=-2j+2S(j)+\tfrac12\mathbf1_{j\ {\rm odd}},               \tag{L1}
$$
where $S$ is binary digit sum. Indeed the determinant is
multiplied by $(j-1)^2/j^2$ at each step. For
$U_j=(j!)^2 A_j$, the recurrence has coefficients of valuations
$1/2$ and $4\nu(j-1)$. At each odd $j\ge3$ the first term wins,
at each even $j$ the second wins, starting with
$\nu(U_0)=0,\nu(U_1)=1/2$. This gives (L1) by counting factors of
two in $j!$.

Define the convergent dyadic sum
$$
        \rho=-\sum_{l\ge0} h_{2l+1}\in\mathbb Q_2 ,
$$
using (M2). Its summands have valuations $4l-2-2S(l)$, strictly
increasing. Substituting $\rho$ for $X_s$ in $M_j=a_j X_s+b_j$
gives valuations bounded below uniformly. For even indices $2l$
the result is $-a_{2l}\sum_{j\ge l} h_{2j+1}$ of valuation $-2$.
For odd indices use (M2) and the strictly decreasing valuations
$-4l+2S(l)$ of $a_{2l}$. By the integral factors in (M4) the
same uniform lower bound up to a constant holds for
$\rho A_j-B_j$. Thus $B_j/A_j\to\rho$ dyadically.
By (L1) successive differences of these quotients have valuation
$4j-O(\log(j+2))$, so
$$
 \nu(\rho-B_j/A_j)\ge4j-O(\log(j+2)),\qquad
 \nu(\rho A_j-B_j)\ge2j-O(\log(j+2)).                             \tag{L2}
$$

For $n=132m$ the coefficients in (2) have support in $[118m,132m]$
and $\nu(c_j)\ge\max(0,j-122m)$ by the binomial factor.
Consequently for all integral inputs
$$
 \nu(P)\log2\ge-\mu n-O(1),\qquad
 \nu(Q-\rho P)\log2\ge vn-O(\log n),\qquad
 \mu=\frac{127}{66}\log2,\quad v=\frac{59}{33}\log2 .              \tag{L3}
$$
The exponents before multiplication by $\log 2$ are
$-254m-O(1)$ and $236m-O(\log n)$, respectively.
In particular $t$ integral implies a bounded dyadic denominator
for $k$ because $\rho$ has no $s$ component.

## The rank-four lattice

The conditions $t,k\in\mathbb Z$ cut out a full rank lattice
$\Lambda$ in $\mathbb Z^4$. Indeed the outputs are rational
linear forms, and the index is the size of the image of
$(t,k)$ modulo $\mathbb Z^2$. At two the $t$ component costs
at most $\exp(\mu n+O(1))$ and the remaining $k$ component
only a bounded factor by (L3). At odd primes $t$ is already
integral and $k$ needs at most the odd part of $D_{n+1}^2$
by the [odd-prime bound](primes.md).
We use the [prime number theorem in progressions, Theorem 1.2,
equation (1.12)](https://arxiv.org/pdf/1802.00085#page=5)
for $q=4$, $a=1,3$, giving $\sum_{p\le x,\ p\equiv a\bmod4}
\log p=x/2+o(x)$. Higher powers cost $O(\sqrt n\log^2 n)$
by direct counting. Hence
$$
                 \log\operatorname{covol}(\Lambda)
                         \le(\mu+2+o(1))n .                         \tag{L4}
$$

For $d=2[P]_1-rt$ map each input $w\in\Lambda$ to
$$
                  \iota(w)=(w,e^{\tau n}d)\in\mathbb R^5 .
$$
Use Euclidean norm in these coordinates. The four-dimensional
volume multiplier is $\sqrt{1+e^{2\tau n}\|d\|^2}$, where $\|d\|$
is the norm of the linear functional on the input. By (M9),
this functional has norm at most $\exp((A+o(1))n)$.
Thus the image has covolume
$$
      V_n\le\exp((A+\tau+\mu+2+o(1))n)=\exp((4H+o(1))n).
$$
A ball in the image space of radius $V_n^{1/4}$ has volume
greater than $V_n$. Two points of it coincide modulo the
lattice by integrating the overlap on a fundamental cell.
Their nonzero difference has norm at most $2 V_n^{1/4}$.
For every nonzero vector satisfying the resulting bound
$\|\iota(w)\|\le\exp((H+o(1))n)$, the two signed error
bounds and the bound on $d$ in (7) follow by (M7) and linearity.
Averaging the errors gives
$$
          \tfrac12 \sum_{s=\pm\sqrt2}(P X_s-Q)
                     = t\theta_r-k+\gamma d.                       \tag{L5}
$$
This proves the upper estimates on the projected value and
the two integer coefficients. We next prove $t\ne0$.

## The zero leading coefficient

For $l\ge1$ set $B_l/A_l=x_l+s y_l$.
Both quotients at the two signs are positive and increasing by
(L1) and the positivity of $A_l$ proved after (M6).
The increments at the positive sign are larger. Their ratios
to the increments at the negative sign are strictly increasing,
since $\overline{A_l}/A_l$ at the positive sign is strictly
increasing. Thus $x_l,y_l>0$ and
$B_l\overline{A_l}/(A_l\overline{B_l})$ increases strictly as
a weighted mean of these ratios. Equivalently $x_l/y_l$ is
strictly decreasing.

Call a prime $p$ crossing if it has a multiple in $(118m,132m+1]$.
For $1\le j\le8$ the intervals $118m/j<p\le(132m+1)/j$
are disjoint for large $m$. For $j\ge9$ these intervals
overlap consecutively and cover $(0,(132m+1)/9]$.
The log weight with multiplicity two of the crossing primes is
therefore
$$
          (\kappa+o(1))n,\qquad
 \kappa=2\left(\frac{7}{66}\sum_{j=1}^8\frac1j+\frac19\right).        \tag{L6}
$$
For each remaining odd prime $p\le n+1$, all the indices of
the two rows lie in one block $lp,\ldots,(l+1)p-1$, $1\le l\le8$.
In particular $p$ tends uniformly to infinity in this set.
The elements $A_l(\chi s)$ are units in $\mathbb Z_{(p)}[s]$
for large $m$, since these are fixed nonzero elements.
Applying (6) and dividing only by this compressed term gives
$$
        Q-\frac{\chi x_l+s y_l}{p^2} P
                    \in\mathbb Z_{(p)}[s].                          \tag{L7}
$$
Thus the integral component $k$ forces the congruence
$(\chi x_l+r y_l)t+y_l d\equiv0\bmod p^2$.

If $t=0$, every such prime has $p^2\mid d$ in
$\mathbb Z_{(p)}$, since $y_l$ is nonzero and fixed.
The only possible denominators of $d=2[P]_1$ are dyadic,
with log at most $\mu n+O(1)$ by (L3).
Consequently $d\ne0$ would imply
$$
       |d|\ge\exp((2-\kappa-\mu-o(1))n).
$$
But $2-\kappa-\mu+\delta>0$ and $|d|\le\exp((-\delta+o(1))n)$.
Therefore $d=0$, so $P=0$. For this input the odd denominators
of the components of $Q$ have log at most $(\kappa+o(1))n$
by (L7) and the ordinary squared lcm bound. Dyadically (L3)
gives a lower bound $vn-O(\log n)$ for their valuations times
$\log2$, up to a fixed cost. If $Q\ne0$, at least one component
has real magnitude at least $\exp((v-\kappa-o(1))n)$.
This contradicts $v>\kappa$ and the two signed error bounds.
Finally $P=Q=0$ forces $w=0$ by (M10).

The identical argument works with $H$ replaced by any fixed
$c<\tau+2-\kappa-\mu$ here, subject also to $c<\tau$.
For the unfiltered pair $A_n,A_{n-1}$ the substitutions are
$A=\tau=\log\alpha$, $\mu=v=2\log2$ and $\kappa=0$.
In that case (M7) follows from the positive density (M6)
at the endpoint, (M9) from the ratio recurrence and independence
from (L1). The crossing primes divide $n$.
For (L7) first retain only primes $p>n/(M+1)$ with any fixed
integer $M\ge1$. The omitted prime squares have total log cost
at most $(2/(M+1)+o(1))n$ apart from higher powers. Sending $M$
to infinity gives the same proof.

## Why exact matching changes the index

For the unfiltered adjacent pair we now impose $d=0$ exactly.
This section computes the *actual* log covolume of the resulting
rank-three lattice, including both output integrality conditions.
Let
$$
 \lambda_r=2-\begin{cases}
  1/(l(l+1))& r=\pm x_l/y_l\text{ for some }l\ge1,\\
  0&\text{otherwise}.
 \end{cases}
$$
There is at most one such $l$, as proved above. We claim that
$$
 \log\operatorname{covol}(\Lambda\cap\ker d)
         =(\log\alpha+4\log2+\lambda_r+o(1))n.                      \tag{L8}
$$

Before imposing $t,k$ integrality, the covolume is the length
of the primitive integer normal to $d=0$. A basis on that
hyperplane extends by a vector pairing to one with the normal
to a unimodular basis. On each of the two field coefficients
$u+s v$ of $P$, the pair of normal coordinates is
$(2v-ru,2u-2rv)$, an invertible fixed transformation because
$r^2\ne2$. Thus the real norm before primitive reduction is
$\exp((\log\alpha+o(1))n)$, and the primitive scaling at two
has log $(2\log2+o(1))n$ by (L1).

At odd places, ignoring fixed factors of this transformation
and its inverse, common factors of the normal are bounded by
those of $A_n,A_{n-1}$. For each fixed $M$ and every sufficiently
large $n$, at any place over $p>n/(M+1)$ the two entries generate
the unit ideal. For $p>n$ this follows at once from (L1) and
integrality of both $B$ entries. For $p\le n$ use (6) modulo $p$.
The compressed factor is a unit. At offset zero $A_n$ is
a unit, and at each other offset consecutive terms below index
$p$ cannot both vanish by the recurrence run backwards to $A_0$.
At the remaining primes the common valuation at every place
is at most $2\nu_p(D_n)$ by (L1), since $B_1$ has norm $1/32$.
Letting $M$ increase proves total log cost $o(n)$.

For the index of the extra conditions we can again work locally.
The unimodular extension identifies the local kernel of the
normal over $\mathbb Z_p$ with the span of the integral basis
there. At two the $t$ constraint costs $(2\log2+o(1))n$ in log
index. The upper bound is immediate from (L1). For the lower
bound choose the multiplier of $A_n$ to be
$(1+sr/2)2^b/A_n$, the other multiplier zero, where
$b=-2n+O(\log n)$ is large enough to make the input dyadically
integral. This gives $t=2^b$. The extra $k$ condition at two
costs only a fixed factor by (L2).

At large odd primes $n/(M+1)<p\le n$ with $p\nmid n$, the
preceding unit-ideal calculation allows every
$P=(1+sr/2)t$, $t\in\mathbb Z_p$. By (L7), the exact local
index is $p^2$ unless $\chi x_l+r y_l=0$, when it is one.
Indeed the finitely many nonzero coefficients for fixed $M,r$
are all units for sufficiently large $p$. The band
$n/(l+1)<p\le n/l$ has log weight
$n/(2l(l+1))+o(n)$ in each class $1,3$ modulo four by the
same prime number theorem. The primes dividing $n$ cost
$O(\log n)$ within these bands. The smaller primes are
controlled by the lcm estimate with $M\to\infty$.
This proves (L8).

## Nonvanishing tests

None of the following tests is assumed to hold at unbounded
indices.

* For $w=(u,v_0)\in\Lambda$, $u,v_0\in\mathcal O$, write
  $L_\pm(z)=u_\pm z+v_{0,\pm}$ at the two real signs.
  If $w\ne0$, $d\le0$, and
  $L_+(z)\ge0$, $\alpha L_+(z)+L_-(z)\ge0$ at $z=0,\beta$,
  then $t\theta_r-k>0$. Indeed the affine inequalities hold
  throughout $[0,\beta]$, and (M6) gives strict positivity
  of the averaged integral in (L5) away from the zeros of the
  filter. The nonzero affine function $L_+$ is strictly positive
  in the interior. Reversing input signs reverses the test.
* If $\theta_r$ is rational, then for each fixed $c<\tau$
  and all sufficiently large $n=132m$, all inputs in $\Lambda$
  with $\|\iota(w)\|\le e^{cn}$ satisfy $k=\theta_r t$ by (L5).
  The functional $\mathcal E=t\theta_r-k$ is nonzero on the
  full real space by (M10), since $(P,Q)=(0,1)$ is attainable.
  Thus four independent such inputs at unbounded indices
  would suffice for irrationality.
* In the same rational case, let $\lambda_1$ be the shortest
  nonzero length in the image lattice. On its real span,
  $\|\mathcal E\|\le e^{(-\tau+o(1))n}$ by (L5).
  The lattice image of $\mathcal E$ is a nonzero discrete
  subgroup with positive generator at least the reciprocal
  of the fixed denominator of $\theta_r$. Adjoining one lift
  of this generator to a kernel basis shows that the kernel
  covolume is at most a fixed multiple of $V_n\|\mathcal E\|$.
  The ball argument in dimension three gives
  $\log\lambda_1\le ((A+\mu+2)/3+o(1))n$.
* Still under rationality, for the same inputs of size $e^{cn}$
  with $t\ne0$, (L3) forces
  $\nu_2(t)\log2\ge vn-O(\log n)$, since the dyadic number
  $\rho$ differs from every rational. This valuation applies
  to the raw integer $t$.

For completeness, irrationality of $\rho$ in this last test
admits a short proof. This is the dyadic differential equation
of [the earlier Ramanujan argument](../PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)
and [the adjacent cubic calculation](../PER-proposal-alephnan-20261211-cubic-hankel/dyadic.md).
Take $v_0=1+16y$ and
$$
 U=v_0^{1/2}E(1-v_0),\qquad
 D=-\sum_{j\ge0}h_{2j+1}v_0^{j+1},\qquad
 L=v_0^2(d/dy)\,y(d/dy)-4 .
$$
The Legendre equation gives $LU=0$ and (M2) gives $LD=v_0$
by coefficient comparison in $v_0$. The sum defining $D$
converges coefficientwise over $\mathbb Q_2$. Thus $D=B+\rho U$
with $B(0)=0$, $LB=v_0$, a unique rational series.
The series $U$ has integral coefficients by the binomial
series. For $\Theta=y\,d/dy$,
$\Theta(U^2\Theta(B/U))=y U/v_0$, so two integrations give
$D_n^2 [y^n]B\in\mathbb Z$. Both $U,B$ are holomorphic in
$|y|<1/16$ over $\mathbb C$ by their equations and regular
germs at zero. If $\rho$ were rational, multiplication of
$[y^n]D$ by its fixed scalar denominator and $D_n^2$ would give
integers bounded by $\exp((4\log2+2+o(1))n)$ in absolute
value. For $n\ge1$ the term $j=n-1$ has valuation
$8n-6-2S(n-1)$ and every later term has strictly higher
valuation by (M2). Thus these integers would be nonzero
multiples of $2^{8n-O(\log n)}$, impossible since $4\log2>2$.
