# A second-pole prime band for the triangle Hankel pencil

Let $\Delta=\{x,y\ge0:x+y\le1\}$, $t=(2xy)^2$, and let $\mu$ be the
image of $dx\,dy/(1-x^2-y^2)$ under $t$. Its support is $[0,1/4]$.
In the fixed triangle pencil $L_m(X)=a_m+b_mX$,
$L_m(G)=\int t^m\,d\mu$ and $b_m=4^{-m}\binom{2m}{m}$ is the $m$th
moment of the arcsine probability measure $\nu$ on $[0,1]$.
Here $G=\beta(2)=L(2,\chi_{-4})$; $\chi_{-4}$ vanishes at even integers
and equals $(-1)^{(p-1)/2}$ at odd $p$. We use the conventions and
rational recurrence in [the predecessor proof, §§1–2](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md).
In particular this is its simple-pole construction, not a change of period.

For $n\ge1$ and $h\ge0$ integers let
$$
 D(X)=\det[L_{h+i+j}(X)]_{0\le i,j<n},\qquad
 B=[X^n]D,\qquad M=D/B,\qquad P=A M .
$$
The endpoint weight is $k=0$ throughout; $P\in\mathbb Z[X]$ is primitive
with positive leading coefficient $A$. The matrices defining $B$ and
$D(G)$ integrate $t^h f(t)^2$ against $\nu$ and $\mu$ respectively.
Each is positive definite since a nonzero polynomial cannot vanish
on an interval of positive density. Thus $B>0$, $\deg M=\deg P=n$,
and $P(G)>0$ for **every** index considered. In particular $A$ is the
least common positive denominator of the rational coefficients of the
monic $M$: after clearing by that denominator, any common prime
factor would divide the leading coefficient too, contradicting its minimality.

## 1. Local theorem

Let $n\le h\le3n$, and let $p\ge7$ be a prime in the open interval
$$
 h+n<p<\min(2h,4n).
$$
Write
$$
 r=p-h-n+1,\quad s=n-r,\quad
 \tau=\min\{r,n+1-\lceil p/4\rceil\},\quad
 \epsilon=(-1)^{(p-1)/2}.
$$
Then $\Phi(Y)=p^{2n}M(Y/p^2)\in\mathbb Z_{(p)}[Y]$, its reduction is
monic and divisible by $(Y-\epsilon)^\tau$, and
$$
                         v_p(A)\ \ge\ 2\tau.                 \tag{1}
$$
The valuation is **after** removal of integer content. No lower bound on the
rank of an uncomputed full finite-field matrix is assumed.

### 1a. A plateau in the normalized rational part

Set $u_m=a_m/b_m$, with $u_0=0$. Simplifying (4) of the predecessor proof
against $b_m$ gives, for $\ell\ge0$,
$$
 u_\ell-u_{\ell+1}
   = d_\ell =
 \frac{16^\ell(2\ell)!(\ell!)^2(6\ell+5)}{(4\ell+3)!}.     \tag{2}
$$
For $m\le h+2n-2$ we have $m<p+n<3p/2$; we may also consider $m=p$.
In this range all factorial arguments used in (2) are $<6p<p^2$.
Legendre's factorial valuation therefore uses just the first floor. For
$0\le\ell<p$ its contribution to $v_p(d_\ell)$ is
$\lfloor2\ell/p\rfloor-\lfloor(4\ell+3)/p\rfloor$. For
$p\le\ell<3p/2$ there are two extra powers from $(\ell!)^2$ and
$\lfloor2\ell/p\rfloor\ge2$. Taking into account the nonnegative
valuation of $6\ell+5$, all relevant $d_\ell$ have valuation $\ge-2$.
For clarity, in the lower half $\ell\le(p-1)/2$ the denominator has at
most two powers; in the upper half $(p+1)/2\le\ell<p$ the numerator
has at least one and the denominator at most three.

The first term of order $p^{-2}$ occurs at $d_{(p-1)/2}$. Before it the
denominator factorial has at most one $p$. At this special term its
argument is $2p+1$; also $6\ell+5=3p+2$ is a unit. If
$(p+1)/2\le\ell<\lfloor3p/4\rfloor$, then $4\ell+3<3p$ and
$\lfloor2\ell/p\rfloor=1$, so all later terms up to that point have
valuation at least $-1$. In fact
$$
 p^2 u_m\equiv-\epsilon\pmod p\qquad
       ((p+1)/2\le m\le\lfloor3p/4\rfloor).                \tag{3}
$$
Indeed $16^{(p-1)/2}\equiv1$ and Wilson's theorem gives
$((p-1)/2)!^2\equiv-\epsilon$. Also $(p-1)!\equiv-1$ and
$(2p+1)!/p^2\equiv2$ (separate out $p,2p$). Hence
$p^2d_{(p-1)/2}\equiv\epsilon$. The negative sign in (3) comes from
summing $u_{\ell+1}=u_\ell-d_\ell$. We use only integrality of
$p^2u_m$ outside (3), not continuation of this congruence.

### 1b. Exactly how many row divisions the leading determinant permits

Write $(x)_j=x(x+1)\cdots(x+j-1)$. The beta product (5) in the predecessor proof
at $k=0$ is
$$
 B=b_h^n\prod_{j=0}^{n-1}
 \frac{j!(h+1/2)_j(1/2)_j}{(h+1)_{n+j-1}}.             \tag{4}
$$
Here $p/2<h<p$, so $v_p(b_h)=1$. The half-integer numerators
$2h+1,\ldots,2h+2j-1$ lie strictly between $p$ and $2p$ when present;
all the other numerator factors are units. Each denominator product
contains $p$ exactly once if $h+n+j-1\ge p$, i.e. $j\ge r$, and
not at all otherwise. Its largest factor is $h+2n-2<3p/2$.
Since $\min(2h,4n)\le h+2n$ we have $1\le r\le n$ and $s=n-r\ge0$.
Consequently $v_p(B)=n-s=r$.

### 1c. A nonzero residue factor gives a primitive denominator

Set $W(Y)=[b_m Y+p^2a_m]_{m=h+i+j}$. Each entry is $p$-integral since
it is $b_m(Y+p^2u_m)$. For $h\le m<p$, $v_p(b_m)=1$.
Every entry in the first $r$ rows has $m\le h+(r-1)+(n-1)=p-1$.
Divide these rows by $p$ to get an integral matrix $W'(Y)$. In the
split $r+s$, the lower left block of $W'$ vanishes modulo $p$ by the
same index bound on its first $r$ columns (these rows were not divided).
Moreover
$$
 \Phi(Y)=\frac{\det W'(Y)}{B/p^r}
$$
has $p$-integral coefficients and monic reduction, since $B/p^r$ is a unit.

In the upper left $r$ by $r$ block, a row of index $i<r$ has its largest
moment index at $h+i+r-1$. In its first $\tau$ rows this is at most
$\lfloor3p/4\rfloor$, because the number of such rows is
$$
 \min\{r,\lfloor3p/4\rfloor-h-r+2\}
   =\min\{r,n+1-\lceil p/4\rceil\}=\tau.
$$
All indices are at least $(p+1)/2$. By (3) each of these rows has the
factor $Y-\epsilon$ after reduction. The block-triangular determinant
therefore contains $(Y-\epsilon)^\tau$. This assertion uses the
upper **left** block; the upper right block need not have these factors.
As $\epsilon\ne0$ and the reduction has degree $n$, its order of vanishing
at $Y=0$ is at most $n-\tau$. For at least one $j\le n-\tau$ the
coefficient of $Y^j$ in $\Phi$ is a unit. If $M=\sum c_j X^j$ this
means $v_p(c_j)=-2(n-j)\le-2\tau$, which proves (1).

## 2. Sum of the additional prime powers

Assume $k=0$ and $h=h_n$ with $n\le h_n\le3n$ and $h_n/n\to\alpha$.
The primes of (1) are disjoint from $p>4(n+h)$, whose exact valuations
in [the predecessor proof, (1) and (6)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
already contribute $2n^2+o(n^2)$ to $\log A$. Hence
$$
 \liminf_{n\to\infty}\frac{\log A}{n^2}\ \ge\ 2+g(\alpha),\qquad
 g(\alpha)=
 \begin{cases}
 (\alpha-1)^2,&1\le\alpha\le4/3,\\
 (3-\alpha)^2/5-(2-\alpha)^2,&4/3\le\alpha\le2,\\
 (3-\alpha)^2/5,&2\le\alpha\le3 .
 \end{cases}                                                 \tag{5}
$$

Indeed the additional *forced* exponent sum $\sum 2\tau\log p$ divided
by $n^2$ tends to
$$
 2\int_{\alpha+1}^{\min(2\alpha,4)}
             \min(x-\alpha-1,1-x/4)\,dx.
$$
The ordinary prime number theorem $\vartheta(x)=\sum_{p\le x}\log p
=x+o(x)$ gives $n^{-1}\sum_{an<p\le bn}\log p\to b-a$ at fixed
endpoints. The bounded piecewise linear integrand may be sandwiched by
step functions. Replacing $h_n/n$ by its limit in the integrand costs
$o(1)$ uniformly on the common interval; the moving endpoints change
the normalized mass by $o(1)$ by the same limit and monotonicity.
The bounded rounding errors in $\tau$ cost $O(\vartheta(4n)/n^2)$.
The rising and falling lines meet at $4(\alpha+2)/5$. The full triangle
up to 4 has doubled area $(3-\alpha)^2/5$. If $\alpha\le4/3$ the
interval ends on the rising segment; between $4/3$ and 2 the missing
right-hand triangle has doubled area $(2-\alpha)^2$. These give (5).

## 3. The quadratic obstruction

For any **fixed** target algebraic degree $d\ge1$, the same-family
comparison in [the predecessor proof, (3), §§4–5](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
says, for $h=O(n), k=0$, that
$$
 \frac{\log(P(G)\|P\|_1^{d-1})}{n^2}
 = d\,\frac{\log A}{n^2}-(1+h/n)\log4+o(1).
$$
In particular, no estimate here takes the height from one polynomial
and the value from another. In the range of (5) the lower limit is
at least $d(2+g(\alpha))-(1+\alpha)\log4$.
At $h=2n$, (5) gives $g(2)=1/5$ and hence
$$
 \liminf_{n\to\infty}n^{-2}\log(P(G)\|P\|_1)
 \ \ge\ 22/5-3\log4=0.2411169\ldots>0.                    \tag{6}
$$
This rules out **every subsequence** of that shift for the quadratic
coefficient-norm resultant test. The older $8n<p\le12n$ rank-density
question is bypassed, not proved.

In fact for $k=0$ there is a positive lower rate whenever
$\limsup h_n/n<\alpha_*=2.1126055698\ldots$, the unique solution on
$[2,3]$ of $4+2(3-\alpha)^2/5=(1+\alpha)\log4$.
For limiting slopes at most $4/3$ the old lower bound
$4-(1+\alpha)\log4$ suffices. On $[4/3,2]$ the new bound
$4+2g(\alpha)-(1+\alpha)\log4$ is concave and positive at both
endpoints; on $[2,3]$ it strictly decreases through zero.
The same conclusion for a bounded, nonconvergent shift follows by
compactness: every convergent subsequence of slopes has these bounds
at its limit. Endpoint sequences approaching 1 from below use the old
bound. The equality case at $\alpha_*$ is not settled.

If $G$ had exact degree two with primitive minimal polynomial $T$, then
$P(G)>0$ makes its resultant with $T$ nonzero, and
[DET-0001](../../../determinants/README.md) gives
$P(G)\|P\|_1\ge C_T^{-n}$ with $C_T$ fixed. A score at most
$\exp(-\delta n^2)$ infinitely often for some $\delta>0$ would contradict
this; (6) rules out that strategy for the stated shift. It does **not**
give a lower bound for $|P(G')|$ at a specified second conjugate $G'$.
It proves no algebraic degree exclusion and no assertion about other
periods or general endpoint weights.

## 4. A separate, falsifiable next step

Write $v=\overline{p^2u_p}$ (defined even when $m=p$ is beyond the last
entry). If $s>0$, the lower-right $s$ by $s$ block in §1c has zero
entries before its anti-diagonal, and its anti-diagonal has the sole
moment index $h+2r+s-1=p$. Since $b_p=4^{-p}\binom{2p}{p}$ is a
$p$-unit, its determinant is a nonzero constant times $(Y+v)^s$:
reverse the columns. Thus **if** $v\ne0$, the same coefficient argument
gives $v_p(A)\ge2(\tau+s)$; the multiplicities add even if the two
nonzero roots happen to coincide. This strengthening is not used in
(5) or (6).

[The exact replay](certificate.json) finds
$p^2u_p\equiv-5\epsilon/6\bmod p$ for all 43 primes $7\le p\le199$.
This is finite evidence, not a general theorem here. The first open
step is to prove or refute this terminal congruence using (2); the proof
of the earlier plateau cannot simply cross the new double poles after
$\lfloor3p/4\rfloor$. Even proving the stronger divisibility for further
bands would obstruct more witnesses, not establish the degree of $G$.
