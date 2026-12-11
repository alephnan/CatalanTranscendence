# One denominator budget for all powers

## Rate check

For a fixed function $B_K$, the joint cost of its first $m$ powers
has rate $2H_m/K$ by the [single-series theorem](proof.md). To keep
one finite rate as $m$ grows, use a product of different functions
having the same endpoint. For $K_i=K(2i-1)$ the rates through $m$ are
$2\sum_{a\le m}a^{-2}/K$. At $K=5$ these are $0.4$, $0.5$, and
$0.544444\ldots$ for $m=1,2,3$. For all $m$ at once the rate is
$\pi^2/15=0.657973\ldots$. The analytic cost is an upper bound
$C^{K m^2}$, so using this bound on a scale $R$ at cost $o(R)$
requires $K m^2=o(R)$. The prefix estimate remains meaningful when
$m$ grows. This warrants the joint calculation. No endpoint separation
is assumed or deduced.

## Theorem and proof

Let $3\le K_1\le K_2\le\cdots$ be any sequence of odd integers and put
$$
 S_a=\sum_{i=1}^a K_i,\qquad U_0=1,\qquad U_j(x)=\prod_{i=1}^j B_{K_i}(x).
$$
Let $\mathcal L_N$ be the lcm of the reduced denominators of **all**
$[x^n]U_j$ for $0\le n\le N$ and $j\ge0$. This is finite because
$\operatorname{ord}_0 U_j=S_j$ for positive $j$.
Then
$$
 \mathcal L_N\mid\prod_{a\ge1}D(N/S_a)^2,\qquad
 \lim_{N\to\infty}\frac{\log\mathcal L_N}{N}
           =2\sum_{a\ge1}\frac1{S_a}.                                \tag{9}
$$
The limit can be infinite. For a finite list ending at $m$ take
$j\le m$ and $a\le m$ throughout. In either case $U_j(1)=G^j$,
$U_j(1+y)\in\mathbb Q[G][[y]]$, and $\|U_j\|\le C^{S_j}$ on the
common closed disk of radius greater than one about $1$.
The same claims at zero and the same norm bound hold with all $B$
replaced by $A$, with no assertion on the coefficient ring at $1$.

In each product term with $\sum n_i\le N$, sort the ratios $n_i/K_i$
in descending order. At least $a$ indices attain or exceed the $a$th
ratio, and the sum of their $K_i$ is at least $S_a$. Thus this ratio
is at most $N/S_a$. Now [the clearing in §5](proof.md) proves the
divisibility, for all primes and all sizes. If $\sum 1/S_a$ converges,
the prime number theorem and $\log D(t)\le C' t$ for all $t\ge0$
justify taking the limit in the upper bound by dominated convergence.

For a lower bound first retain only $j=1,\ldots,m$ with $m$ fixed.
For all sufficiently large primes $p$ and $1\le a\le m$, the coefficient
$[x^{p S_a}]U_a$ has valuation exactly $-2a$. Every involved factor
has valuations at least $-2$ through this range $O_m(p)$ with the list
fixed. To reach $-2a$ each must contribute valuation $-2$, which
requires at least $pK_i$ in that factor. Their first such coefficients
have valuation exactly $-2$ by [§6](proof.md). At total degree $p S_a$
there is exactly one choice meeting every lower bound. Hence the
prefix lcm of this list contains at least two more powers at each
threshold $p S_a$. Summing over primes proves the lower rate
$2\sum_{a\le m}1/S_a$. Take the supremum over fixed $m$ for the
infinite list. This argument requires no uniform prime threshold as
$m$ varies.

## Choice of delays

The example $K_i=K(2i-1)$ has $S_a=K a^2$. Equation (9) gives the
exact joint rate $\pi^2/(3K)$ by
[the Basel sum, DLMF (25.6.1)](https://dlmf.nist.gov/25.6.E1).
It can be made as small as desired by choosing $K$ first.
If the size of the functions matters more, take
$K_i=K(1+2\lfloor\log_2 i\rfloor)^2$. In this case $S_a$ has order
$K a\log^2(a+1)$ by considering the last half of its terms, so
$\sum 1/S_a$ still converges. One can trade the same two costs by
other summable choices.

Equation (9) addresses source denominators for a list of functions with
prescribed values. Products of distinct functions can have different
Taylor relations from powers of a single function. In particular an
arithmetic hypothesis proved only for powers of one function would need
to be checked again for this list.
