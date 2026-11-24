# One possible exceptional zero on the principal branch

The [kernel theorem](kernels.md) gives nonvanishing for the shifted family on the positive real axis. For the original diagonal family it leaves open whether the value at a specified point vanishes. The full principal branch severely restricts the exceptions.

Let $\Omega=\mathbb C\setminus(-\infty,-1]$ and use $F(z)=\int_0^1 w(x)/(1+zx)\,dx$ on $\Omega$. For every $n\ge1$:

1. The nonzero original diagonal remainder $R$ has **at most one further zero in $\Omega$, counted with multiplicity**, beyond the $3n+2$ prescribed at zero. Any additional zero is real. If it occurs away from zero, it is simple and $R$ has exact order $3n+2$ at zero.
2. The shifted remainder with $C(0)=0$ has exactly $3n+1$ zeros in $\Omega$, counted with multiplicity. All lie at the origin.

## An upper bound on interior sign changes

Every nontrivial $p+qh$ with $\deg p,\deg q\le n$ has at most $2n+2$ distinct zeros on $(0,1)$. If it had $2n+3$, form their monic product $W$ of odd degree $2n+3$. With $d\tau=t\,d\sigma/W(t)>0$, the same interpolation proof as in equation (2) of [the kernel theorem](kernels.md) gives
$$
\frac{p(z)+q(z)h(z)}{W(z)}=\int_E\frac{q(t)}{z-t}\,d\tau(t).
$$
The left side at $z=iY$ is $O(Y^{-n-5/2}(1+\log Y))$. The absolute moments $\int |t|^k |q(t)|\,d\tau$ exist through at least $k=n$. The expansion through $Y^{-n-1}$ forces $\int t^k q(t)\,d\tau=0$ for every $k\le n$. Testing with $q$ gives $q=0$, after which $p$ cannot have that many zeros. In the shifted case $\deg q\le n-1$, the odd sign lemma directly gives the better bound $2n$ distinct zeros: evaluation at any $2n+1$ nodes is nonsingular. These arguments also exclude identically zero $g=p+qh$.

## Real orthogonality from zeros of a complex transform

Put $J(z)=\int_0^1 g(x)xw(x)/(1+zx)\,dx$.
Then $R(z)=(-1)^{n+1}z^{n+1}J(z)$ on $\Omega$. If $J$ has order $k$ at zero, $g$ is orthogonal to $1,\ldots,x^{k-1}$ for $xw(x)\,dx$. The order is finite: otherwise all polynomial moments vanish, which is impossible by the sign-change bound just proved. For the original problem $k\ge2n+1$, for the shifted problem $k=2n$.

Take any finite multiset of nonzero additional zeros $z_j$ with multiplicities $r_j$ up to their actual multiplicities, choosing it invariant under complex conjugation. Reality of the Taylor coefficients supplies conjugate zeros with equal multiplicities. At each such point the first $r_j$ Taylor equations for $J$ give orthogonality to
$$
\frac{x^s}{(1+z_j x)^{s+1}},\qquad 0\le s<r_j.
$$
By triangular change of basis these are the partial fractions $(1+z_j x)^{-i}$, $1\le i\le r_j$. The common real denominator $V(x)=\prod_j(1+z_j x)^{r_j}$ is strictly positive on $[0,1]$: real $z_j$ in $\Omega$ exceed $-1$ and conjugate factors give positive squares of moduli. Ordinary partial fractions now give orthogonality to all polynomials up to degree $k+\deg V-1$ for the positive measure $xw(x)\,dx/V(x)$. Hence $g$ has at least $k+\deg V$ interior sign changes. The bounds $2n+2$ and $2n$ above imply respectively
$$
(k-(2n+1))+\deg V\le1,\qquad (k-2n)+\deg V\le0.
$$
This proves both claims, including when two zeros would form a nonreal conjugate pair. No control on other branches is asserted.

## A rational test on the original positive axis

Let $T$ be the actual first nonzero Taylor coefficient at zero in the original normalization. When $A$ has degree exactly $n$, its leading coefficient $a_n$ gives the eventual sign of $R(z)$ for $z\to+\infty$: $F(z)\to0$ by dominated convergence and $B(z),C(z)=O(z^n)$. Thus $a_n T>0$ certifies $R(z)\ne0$ for every $z>0$. An isolated positive zero, if present, would have to be simple and reverse the sign. If $a_n T<0$, there is precisely one positive zero, and its location must still be determined to settle $z=1$. Both inputs to this test are rational numbers from the **original** diagonal coefficient matrix. The theorem does not assume the signs coincide for every index.

## Finite classifications on the whole principal branch

For $n=1,2,3,4,6,8$ the original diagonal remainder has no zeros in $\Omega$ beyond the prescribed origin zeros. For $n=5,7$ it has exactly one further zero, satisfying
$$
16384<z<65536.
$$
These statements combine the all-index zero-count theorem with exact rational checks of endpoint signs. The [replay](replay.py) solves the original Taylor system, checks the first coefficient at order $3n+2$ and $[z^n]A$ are nonzero, matches the original primitive polynomial to the [predecessor certificate](../PER-proposal-alephnan-20261124-pade-large-prime-content/certificate-01-08.jsonl), and evaluates the signs at $-1,4^7,4^8$. The sign at $-1$ is the same as the sign immediately left of zero for each index, which excludes a negative exceptional zero by simplicity. On the positive axis the signs at $0^+$ and $+\infty$ agree except at $n=5,7$. The two stated finite endpoints bracket the exceptional zero in both cases.

For the endpoint computations $F(-1)=\pi^2/8$ by the odd part of the Basel sum. At $z=4^k$, put $I(y)=yF(y^2)=\int_0^y (\arctan t)/t\,dt$. The derivative of $I(y)-I(1/y)$ equals $\pi/(2y)$ and the difference vanishes at 1. Thus
$$
F(4^k)=4^{-k}F(4^{-k})+\frac{k\pi\log 2}{2^{k+1}}.
$$
The replay bounds $\pi$ using the alternating series in Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, and $\log2$ using the positive series $2\operatorname{arctanh}(1/3)$ with a geometric upper bound on the tail. For positive rational $z$, put $r=z/(1+z)$. Expanding $1/(1+zx)=(1+z)^{-1}\sum_{j\ge0}r^j(1-x)^j$ gives exact rational endpoints for $F(z)$ by truncation and an error less than $r^K$ after $K$ terms. The finite computation never uses a floating-point sign.
