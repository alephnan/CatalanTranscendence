# A linear number of shifts modulo the explicit relations

## 1. Statement and rates

Keep $n=10N$, $b=N$, $d=12N$, the polynomial $P$, and the
five formal slots of [Theorem 1](proof.md). Replace the six
shifts by $0\le j\le J$ where
$$
                          5\le J\le d/100.
$$
Write $T=\sum_{j=0}^J c_j y^j$ for the input polynomial, so
the corresponding integral uses $M=PT$ in (6). Let $K_J$ be
the rational space of inputs given by
$$
 \begin{split}
   T&=(1+y^2)R,\qquad
   R=-\lambda Q-SQ''-(b+1)S'Q',\\
   Q&=(1+y^2)^2 E,\qquad \deg E\le J-6,\qquad
   \lambda=n(n+2b+1).
 \end{split}                                                     \tag{23}
$$
A negative degree bound allows only zero. Membership can be
tested without evaluating $G$ or any other real constant.

**Theorem 3 (proved here).** These $J+1$ rows have formal rank
five. The space $K_J$ has dimension $J-5$ and maps to zero.
With $D_{N,J}=8 d_{d+J}d_{\lfloor(d+J)/2\rfloor}/B_N$ in the
notation of (7)–(10), all rows are integral after multiplication
by $D_{N,J}$. Uniformly in the admitted range of $J$,
$$
 \limsup_{N\to\infty}\frac{\log D_{N,J}}d<1.284,\qquad
 \liminf_{N\to\infty}\frac{-\log\max_{j\le J}|\mathcal L_j|}{d}
          >1.386 .
$$
The cleared coefficient height has log divided by $d$ below
$2.927$ for all sufficiently large $N$.

For all sufficiently large $N$ every integral $T\notin K_J$
killing all four nonconstant slots satisfies
$$
                        \log\|c\|_\infty>.220d .                  \tag{24}
$$
For fixed rational $\kappa$ impose $p=l=h+\kappa g=0$ in the
notation of Theorem 2. All integer solutions of maximum norm
at most $e^{.102d}$ project to at most one rational line
modulo $K_J$, uniformly in the slope. Any solution outside $K_J$
retains $g\ne0$. The test for irrationality in [§1](proof.md)
therefore still applies to these solutions. Obtaining many short
vectors merely by increasing $J$ does not guarantee a useful one.

## 2. Uniform analytic estimate

Clearing uses exactly (7) with $m=d+J$, and $B_N$ still divides
the coefficients of each shift. The increase in the upper log
rate is at most $1.5/100$ by the prime number theorem. The same
increase suffices in the height bound.

For the decay, include the factor $|z|^j$ in the Cauchy estimate
following (12). On either cut at $z=\pm iv$ with $v\ge1$ put
$$
          H(v)=v+\sqrt{v^2+1}+\sqrt{2v(v+\sqrt{v^2+1})}.
$$
Each summand divided by $\sqrt v$ is nondecreasing, using
$(v^2+1)/v=v+v^{-1}$ in the middle term. Thus
$H(v)\ge\rho\sqrt v$ with $\rho$ as in (13), and
$v^{J}H(v)^{-n}\le\rho^{-n}$ since $J<n/2$. On an outer circle
of sufficiently large fixed radius the same bound holds with
$H(v)$ replaced by $|z||1+q|^2$ and $v$ by $|z|$ since $q\to1$.
Use continuity on the remaining compact portions of the cuts,
now with the extra uniform factor
$\max(1,|z|^{1/100})$ in the bound for the $d$th root.
The same contour argument gives (13) uniformly over all shifts.

## 3. Reduction cost

If the two target slots vanish, then $T=(1+y^2)R$ with
$\deg R\le J-2$. The triangular correspondence in (23) between
$Q$ and $R$ is still invertible since $J-2<n$. In (17) the
polynomial part now has degree at most $J-3<n$ and contributes
zero. Consequently (18)–(20) still hold. Vanishing of the pair
$(A,B)$ is equivalent to (23), by requiring a double zero at
each of $i,-i$. This proves the asserted dimension and inclusion
in the formal kernel. Rank five follows from the first six shifts.
In particular the formal kernel modulo $K_J$ has dimension one.

For integral $T$ use the coefficients $r_j=[y^j]R$ and
$q_j=[y^j]Q$ with $m=J-2$ and $q_{m+1}=0$. Then
$$
 r_j=(j-n)(j+d+1)q_j-(j+1)(j+b+1)q_{j+1}.
$$
Here $\max|r_j|\le(J+1)\|c\|_\infty$ by polynomial division.
In solving from the top down the multiplier of $q_{j+1}$ has
absolute value at most $1/2$ for all sufficiently large $d$,
since $j\le d/100$, $b=d/12$ and $n=5d/6$.
Thus $|Q(i)|+|Q'(i)|\le d^{O(1)}\|c\|_\infty$.

The denominators of all $q_j$ divide $L_1L_2$, where
$$
 L_1=\operatorname{lcm}(n-m,\ldots,n),\qquad
 L_2=\operatorname{lcm}(d+1,\ldots,d+1+m).
$$
Indeed the coefficient of $r_k$ in $q_j$ for $k\ge j$ is
$$
     \frac{\prod_{s=j+1}^k s(s+b)}
          {\prod_{s=j}^k(s-n)(s+d+1)} .                           \tag{25}
$$
For each prime power, compare the number of multiples in the
interval $[n-k,n-j]$ with that in $[j+1,k]$. The former count
exceeds the latter by at most one, because the lengths in
integers differ by one. A positive excess is covered by the
corresponding prime power in $L_1$. The same reasoning on
$[d+1+j,d+1+k]$ and $[b+j+1,b+k]$ uses $L_2$.

For any $s$ consecutive positive integers ending at $a$ their
lcm divides $d_s\binom as$. To see this, for each prime power
in the interval use the count in the product minus the count
in $s!$. For powers exceeding $s$ there is no subtraction, and
for powers up to $s$ the difference is nonnegative and $d_s$
supplies that power. Thus the full valuation of every prime in
the lcm is covered. Here $s=m+1\le d/100$ and $a\le1.01d$.
The bound $\binom as\le(ea/s)^s$ and $\log d_s=s+o(s)$ give
$$
 \frac{\log(L_1 L_2)}d
    \le \frac{2}{100}(2+\log101)+o(1)<.133                       \tag{26}
$$
uniformly. Indeed $s(2+\log(1.01d/s))$ is increasing over this
range and the prime number theorem error is $o(d)$ uniformly
by splitting at a fixed lower cutoff.

## 4. Consequences

Repeat the argument of [(21)](rank.md). If $T\notin K_J$ then
$(A,B)\ne(0,0)$, and a fixed constant times $L_1L_2$ clears
their denominators in (18). The loss in the lower exponent of
(21) is at most $.133$ by (26), leaving more than $.220$.
This proves (24).

A solution satisfying the three eliminations outside $K_J$
with $\|c\|_\infty\le e^{.102d}$ must have $g\ne0$ by (24).
Two such solutions give parallel values of $T(i)$ over
$\mathbb Q$ as in [§4](rank.md). The cancelling combination
now has maximum norm at most $2(J+1)e^{.204d}$. Inequality
(24) forces this combination into $K_J$. This proves the
assertion about the quotient. The direction bound (22) also
holds with $3$ replaced by $J+1$ and $.117$ by $.102$ for
solutions outside $K_J$.
