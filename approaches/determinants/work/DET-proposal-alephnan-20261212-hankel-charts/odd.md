# The odd-prime charge

Use [the determinant](forms.md) with
$$
       r=6N,\qquad p=(19N,22N,7N+\epsilon,31N,34N),
       \qquad \epsilon\in\{0,1\}.
$$
Here a tuple is denoted by $p$ and an odd prime by $q$. A pole
cost $C$ for a polynomial means every coefficient has
$\nu_q\ge-C$. Costs may be negative. The purpose is to prove
$$
 \sum_{q\ {\rm odd}}\log\|\Delta_{p,r}\|_q
        \le (6.054+o(1))r^2,                                         \tag{O1}
$$
uniformly in $\epsilon$, where the norm is the maximum coefficient
absolute value with $|q|_q=1/q$. This already allows subtraction of
common numerator content.

## 1. Six equal polynomials up to scale

The table records slopes per $N$. Sorting either pair before or after
an operation is allowed by symmetry. Use actual tuples, including
$\epsilon$, when applying (F7).

| resulting slopes | ordered input of (F7) |
| --- | --- |
| $(19,22,7,31,34)$ | initial |
| $(18,19,3,30,31)$ | $(19,22,7,31,34)$ |
| $(18,22,6,31,33)$ | $(22,19,7,31,34)$ |
| $(19,21,6,30,34)$ | $(19,22,7,34,31)$ |
| $(21,22,9,33,34)$ | $(22,19,7,34,31)$ |
| $(18,21,5,30,33)$ | $(18,19,3,30,31)$ from row two |

The displayed inputs have $s>12,\ d-b>6,\ e-a>6,\ d-b-6<a$
at slope level, and $0<m<\min(a,b,d,e)$. Thus the steps apply
for all sufficiently large $N$. On any row we may bound the
determinant there, then subtract the valuations of all multipliers
on its path from that pole cost.

## 2. Charges at one large prime

First use actual parameters $(a,b,m,d,e)$ of any row, with
$d\le e$ and the notation of (F3). Take $q>\sqrt{80N}$ for
large $N$. Then all factorial and half-integer counts in
(F3), (F7) involve only the first prime power. In particular
$\nu_q(i!)=\lfloor i/q\rfloor$ for nonnegative arguments and
$\nu_q(O_i)=\lfloor i/q+1/2\rfloor$ even for negative arguments
by reciprocity and oddness of $q$.

Group the terms of (F4) by $j=j_0\bmod q$, $0\le j_0<q$.
With $u=j_0/q$, put
$$
 \begin{aligned}
 K&=\lfloor D/q-u\rfloor,& T&=\lfloor E/q-u\rfloor,\\
 L&=\lfloor A/q+1/2-u\rfloor,& R&=\lfloor B/q+1/2-u\rfloor,\\
 M&=\lfloor m/q+1/2+u\rfloor,&
 W&=\lfloor s/q\rfloor+L+R+M-K-T .
 \end{aligned}                                                       \tag{O2}
$$
Ignore $T<0$. There are $T+1$ labels here, including
$\max(K+1,0)$ double poles. For $j\le D$,
$\nu_q(U_j)=W$ since the changes in the five floors and the
additional $-\lfloor j/q\rfloor$ in (F3) cancel when $j$ is
increased by $q$. For $j>D$ it is $W-1$ by the factorial
$(j-D-1)!$. In particular $K$ may be negative.

Write a group functional as the sum of terms
$\alpha_j(X)f(t_j)+\gamma_j f'(t_j)$. Define
$$
 \sigma=1+\mathbf 1_{\{T>0\ {\rm or}\ u>1/2\}}-W .
$$
Then $\alpha_j$ costs at most $\sigma$ and $\gamma_j$ at most
$\sigma-1$. Indeed all $c_i$ are integral at $q$, and (F1)
bounds the costs of $P_j,Q_j$ by $1,2$, since $2i+1,2i+2$ are
coprime. Both are integral for $j<q/2$. The harmonics in $h_j$
cost at most one. A simple pole has no derivative and only
involves $U_jP_j$. These estimates give both charges.

Reduce the cost of $\alpha_j$ by one when
$$
             T=K=L=R=0,\qquad M=\mathbf 1_{\{u>1/2\}}.               \tag{O3}
$$
This is a single double pole. For $u<1/2$ all harmonics are then
integral. For $u>1/2$ the unique index $i=(q-1)/2$ in (F1) with
$q\mid 2i+1$ gives
$$
        qP_j\equiv c_i,\qquad q^2 Q_j\equiv-4c_i\pmod q.
$$
In that summand $P_i$ is integral, $2i+2\equiv1$, and nowhere
in the recursion through $j<q$ is $2i+2$ divisible by $q$.
Exactly the two terms $-H^*_{m+j}$ and $-H^*_j$ contribute to
$q h_j\bmod q$, giving $-4$. Hence $q^2(Q_j-P_jh_j)$ vanishes
modulo $q$, which proves the saving in (F4).

## 3. From residues to determinant costs

Start in the monomial basis, so a translation of the variable by
$t_{j_0}$ is integral at $q$. In that translated basis the moment
block of one group has entry in position $(i,j)$ of cost at most
$\sigma-i-j$, for indices starting at zero. Each translated node
is a multiple of $q$ and the derivative costs one less than the
value coefficient. For a minor of size $k$, the index sums give
cost at most $k\sigma-k(k-1)$. Under (O3) a size-one minor costs
at most $\sigma-1$, using the saving in position $(0,0)$.
All these bounds hold after translating back, by Cauchy–Binet.
The group rank over $\mathbb Q(X)$ is at most
$$
                   b_0=T+1+\max(K+1,0),
$$
since a double pole uses only a value vector and its derivative,
and a simple pole only a value vector.

Thus the possible costs of order $k\le b_0$ are bounded by partial
sums of the decreasing list
$$
 \sigma,\ \sigma-2,\ \ldots,\ \sigma-2(b_0-1).
 \qquad\text{Under (O3) use }\sigma-1,\ \sigma-1.                    \tag{O4}
$$
For the full determinant take the largest $r+1$ entries among
all lists, with multiplicities. Indeed expand the determinant in
columns according to the chosen groups, then expand in the
corresponding row subsets. Each term becomes a product of group
minors, with orders summing to $r+1$. Returning to the binomial
basis adds
$$
                  2\sum_{i=0}^r\lfloor i/q\rfloor                    \tag{O5}
$$
to the pole cost through its two triangular basis determinants.

## 4. Continuous profiles

For the limit take $z=N/q$ and use lower-case parameters for the
slopes in the table. Thus $D=d-m$, $s=d+e-a-b-m$, and similarly
for $A,B,E$. In (O2) replace $D/q$ by $Dz$ and likewise for
every slope. Put $\rho=6z$. Use (O4) at each $0<u<1$, with
each listed entry having weight $du$. Let $Z_p(z)$ be the sum
of the largest $\rho$ units of this weighted list, with fractional
use at ties, **plus** $2J(\rho)$, where
$$
 J(t)=\int_0^t\lfloor v\rfloor\,dv
       =kt-k(k+1)/2,\qquad k=\lfloor t\rfloor .
$$
There is sufficient capacity, since the integral of $T+1$ is $Ez$
and all $E>6$ here. The term $2J(\rho)$ is the limit of (O5)
divided by $q$.

For a step with ordered slopes $p$, the valuation of (F7) divided
by $q$ has continuous-profile expression
$$
 \begin{aligned}
 g_p(z)={}&\rho\big(\lfloor sz\rfloor-\lfloor(e-a+6)z\rfloor\big)
       +I(b,0)-I(D-6,0)\\
       &+I(m,1/2)+I(s-12,1/2)-I(d-b-6,1/2)-I(e-a-6,1/2),\\
 I(t,h)={}&J((t+6)z+h)-J(tz+h).
 \end{aligned}                                                       \tag{O6}
$$
In fact, in the product indexed by $0\le i\le r$ each floor
depending on $i$ becomes its integral over $i/q\in[0,\rho]$.
The two factorials constant in $i$ give the initial term. Define
$$
       Z(z)=\min_{\rm rows}
         \left(Z_p(z)-\sum_{\rm path}g_{\rm ordered\ input}(z)\right).
$$
The first term uses the resulting row and the sum uses the route
to it in the table.

We justify summing these profiles. On each fixed range
$1/68\le z\le C$, the local cost is at most $q Z(z)+O_C(1)$
away from $O_C(1)$ exceptional primes. Indeed, the $u$ cuts are
at $0,1,1/2$ and the fractional parts of
$$
      Az+1/2,\quad Bz+1/2,\quad Dz,\quad Ez,\quad 1/2-mz.              \tag{O7}
$$
The parameters may differ from their slopes times $N$ by bounded
amounts. Moving these cuts by $O(1/q)$ and counting grid points
instead of lengths times $q$ affects $O_C(1)$ entries in bounded
lists. The same estimate applies to (O5), to the varying floors
of (O6) and to taking $r+1$ instead of $r$ entries. A constant
floor can jump when its argument $kN/q$ is within $O_C(1/q)$
of an integer. The nonzero integer slopes $k$ here are fixed.
This gives $|kN-jq|=O_C(1)$ for a bounded positive integer $j$,
hence only $O_C(1)$ possible primes for large $N$. Their cost is
$O_C(r)$ each. Beyond $68N+O(1)$ the base polynomial is integral
at the prime, and the base profile is zero for $0<z<1/68$.
For that last assertion all active residues satisfy $u<Ez<1/2$.
For $u<Dz$ the reduced pair in (O4) has cost zero and for
$Dz<u<Ez$ the simple charge is zero.

For the omitted tail $q<N/C$, it suffices for now to bound the
cost by $O(r)$ per prime when $q>\sqrt{80N}$. In the base lists
$\sigma$ is bounded since the linear parts in $W$ cancel.
Each list is majorized by $C_0-2i$ for $i\ge0$ and an absolute
$C_0$. Even extending these to infinity, taking the top $r+1$
entries across $q$ lists and adding (O5) costs at most $C_0(r+1)$.
For all odd $q\le\sqrt{80N}$ the formulas (F1), (F3), (F4)
give entry costs $O(\log_q(80N))$ in the binomial basis. Each
prime-power level in (F3) costs a bounded amount by the same
cancellation. Harmonic sums cost at most $\lfloor\log_q(80N)\rfloor$
and (F1) costs at most twice that. For a half-integer $t$,
$\binom ti$ is integral at odd $q$ by approximation by integers,
and its derivative costs at most $\lfloor\log_q r\rfloor$ by
differentiating $(1+z)^t$ in $t$. The same bounds apply to
products in (F5) up to an absolute constant. Thus all small primes
together cost $O(r\sqrt N\log N)=o(r^2)$ on the logarithmic scale.

The [prime number theorem](scope.md) gives
$\sum_{q\le x}\log q=x+o(x)$ over primes, equivalently the lcm
version since higher powers contribute $O(\sqrt x\log x)$.
On each fixed range the bounded piecewise continuous function
$Z(z)/\rho$ can be approximated by step functions. Summing
$q Z(N/q)\log q/r^2$ thus gives the limiting integral
$$
                   \int_{1/68}^{C}\frac{Z(z)}{36 z^3}\,dz.          \tag{O8}
$$
The omitted tail costs $O(1/C)$ in this normalization. We now
bound (O8) uniformly as $C\to\infty$.

## 5. Exact integration bound

Cut $1/68\le z\le 6$ at all potential crossings of the $u$ cuts
(O7), at the constant floor jumps, and at the breakpoints of all
$J$ terms in (O5)–(O6) in the continuous profiles. It suffices
for the first purpose to include all multiples of $1/(2k)$ where
$k$ is a positive difference among $0,A,B,D,E,-m$ for some row.
On every open cell $(l,v)$ the lists and their weights have fixed
charges and affine multiplicities. The top-$\rho$ sum is concave
in $z$. Indeed, writing $m_w$ for the multiplicity of cost $w$,
the sum equals
$$
         \min_{t\in\mathbb R}\left(t\rho+\sum_w m_w(w-t)_+\right)
$$
by placing $t$ at the last selected level. Every candidate is
affine in $z$. Adding the affine floor and multiplier terms and
taking the minimum over rows preserves concavity. Jensen's
inequality with weight $z^{-3}$ gives the cell bound
$$
        \int_l^v \frac{Z(z)}{36z^3}\,dz
        \le \frac{l^{-2}-v^{-2}}{72}
             Z\!\left(\frac{2lv}{l+v}\right).                       \tag{O9}
$$

For $z\ge6$ use the base row alone. Here all groups occur with
$T>0$, so $\sigma=2-W$. Its variation in $u$ is at most five
since each of the five varying floors has range at most one.
Its mean is $\overline\sigma=1/2+\{17z\}$ by (O2), using
$\int_0^1\lfloor y-u\rfloor\,du=y-1$.
For any selected integer number $k(u)$ of entries in each group
with $\int k=\rho$, write $k=\rho+w$. Ties can be split on
measurable subsets. The total, including $2J(\rho)$, equals
$$
 \begin{aligned}
 &\int_0^1(k\sigma-k(k-1))\,du+2J(\rho)\\
 &\hspace{1cm}=\rho\overline\sigma+\{\rho\}(1-\{\rho\})
       +\int_0^1(w(\sigma-\overline\sigma)-w^2)\,du\\
 &\hspace{1cm}\le \rho\overline\sigma+1/4+25/16 .
 \end{aligned}
$$
Here completing the square costs at most one quarter of the
variance, and the variance is at most $(5/2)^2$ by comparison
to the midpoint of the range. Change variables to $\rho=6z$
in (O8). Since $17\cdot6$ is integral, on each complete period
of $\{17\rho/6\}$ starting at $\rho=36$ the decreasing weight
$\rho^{-2}$ gives its fractional part mean at most $1/2$.
This holds also for a final initial piece of a period. Thus the
remaining integral costs at most
$$
                    \frac1{36}+\frac{29}{32\cdot36^2}.
$$

[The arithmetic certificate](odd.py) evaluates (O9) by integer
floors. For a rational node $z=x/U$ with $U$ even, the $u$
interval lengths are multiples of $1/U$. The functions
`charge` and `multiplier` return $U$ times $Z_p(z)$ and
$g_p(z)$. On 3287 cells, rounding each bound upwards to a
multiple of $10^{-14}$ gives a sum $6.02472220345351$.
On 719 cells a change of representation improves the bound.
Adding the tail gives less than $6.054$, proving (O1).
