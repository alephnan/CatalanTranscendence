# Forced Taylor coefficients from one prime at a time

Write $f(u)=F(u/(2-u))$ for $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$.
For $P\in\mathbb Z[y,X]$ of bidegree at most $(n,s)$ write
$$
J_a(u)=P^{[a]}(u-1,f(u)),\qquad P^{[a]}=\partial_X^a P/a!.
$$
The index $s$ is fixed as $n\to\infty$. Denote by $M_b$ any known lower bound for the Taylor order of $J_b$, taking $M_b=0$ in the absence of information. All $M_b$ considered are $O_s(n)$, with fixed parameters allowed in the constant.

## 1. Local valuation, including primes smaller than the row index

Suppose $0\le a\le s$ and $r=O_s(n)$. Write $\ell=(p-1)/2$. Exclude $p=2$, $p\le s$, and primes whose square is at most twice the largest series order used below plus one. For odd $p$ outside this set we claim
$$
 v_p([u^r]J_a)\ \ge\ 2\,\#\{b\ne a:0\le r+(a-b)\ell<M_b\}
       -2\min(s-a,\lfloor r/\ell\rfloor).                                      \tag{1}
$$
Here $v_p(0)=+\infty$. It suffices to use (1) for $p=O_s(n)$, since larger primes affect neither valuations of input denominators nor the modulus estimates. Thus one cutoff $p>C_s\sqrt n$ suffices for the proof when $r/n$, $M_b/n$ and $p/n$ are bounded.

Through the finite series orders required, $f=g+p^{-2}u^\ell v$ with $g\in\mathbb Z_p[[u]]$ and $v\in\mathbb Z_p[[u]]^\times$. Indeed $(2j+1)^{-2}$ has no $p$-denominator before $j=\ell$, valuation $-2$ there, and valuation at least $-2$ throughout the prefix under the square cutoff. Composition with $u/(2-u)$ is integral with unit linear coefficient. Take $g$ from the integral prefix before $\ell$ and extend $v$ by integral coefficients. When necessary for identifying the first pole, extend the prefix at least to $\ell$; the resulting cutoff still has the asserted size.

Introduce the polynomial in $Z$ with integral series coefficients
$$
 Q(u,Z)=P(u-1,g(u)+v(u)Z)=\sum_{c=0}^s Q_c(u)Z^c .
$$
At weight $w=t+a\ell$, with $0\le t\le r$, collect the single-variable polynomial
$$
 q_w(T)=\sum_{c=0}^{d_t} [u^{w-c\ell}]Q_c(u)\,T^c,\qquad
 d_t=\min(s,a+\lfloor t/\ell\rfloor).
$$
If $b\le d_t$ then
$$
 q_w^{[b]}(p^{-2})=[u^{w-b\ell}]\,v^b J_b .
$$
In particular it vanishes whenever $0\le w-b\ell<M_b$. If $b>d_t$, $q_w^{[b]}$ vanishes identically.

Fix the set $B=\{b\ne a:0\le r+(a-b)\ell<M_b\}$ for the **last** index $r$. For a smaller $t$, each $b\in B$ still gives a zero of $q_w^{[b]}(p^{-2})$: its row index is either below $M_b$ or negative. In the latter case $b>d_t$ and the equation is automatic. To handle automatic equations without counting them as nontrivial constraints, pad the degree bound to $d=\min(s,a+\lfloor r/\ell\rfloor)$ at every $t$. Coefficients above $d_t$ are zero. All $b\in B$ lie between 0 and $d$. Put $k=|B|$.

Multiplying a row for derivative $b$ by $p^{2(d-b)}$ gives the binomial row $(\binom cb)_{0\le c\le d}$ on variables $q_c p^{2(d-c)}$ for $q_w=\sum q_c T^c$. The $k$ rows for $b\in B$ span all their coordinates on the $k$ rightmost columns modulo every such prime. More precisely the corresponding square minor is a $p$-adic unit. At column $c=d-j$, $0\le j<k$, use
$$
 \binom{d-j}{b}=\binom d b\binom{d-b}{j}/\binom d j.
$$
The determinant of the consecutive-degree binomial polynomials on the distinct integers $d-b$ is a Vandermonde divided by $\prod_{j<k}j!$. All nonzero differences and factors are units since $p>s$. For $k=0$ no elimination is needed. Subtract an integral combination of these zero rows from the scaled $a$-row to clear the rightmost $k$ columns. Every remaining variable is divisible by $p^{2k}$. Thus
$$
v_p(q_w^{[a]}(p^{-2}))\ge 2k-2(d-a)
$$
simultaneously for all $t\le r$. These are coefficients of $v^aJ_a$. Multiplication by the integral unit $v^{-a}$ gives (1). Padding is essential when a previously matched derivative index exceeds $a$.

## 2. Global implication

Suppose $H(P)$, the maximum absolute coefficient in the $y^iX^j$ basis, is at most $\exp(hn)$. Let $M_b=\lfloor\tau_b n\rfloor$, $\tau_b\ge0$. Define
$$
 E_*(x)=
 \begin{cases}-x\log x-(1-x)\log(1-x),&0\le x\le1/2,\\ \log 2,&x\ge1/2,\end{cases}
 \quad E_*(0)=0 .
$$
For a fixed $x>0$ the following strict inequality forces $J_a=O(u^{\lfloor xn\rfloor})$ for every sufficiently large $n$:
$$
4\sum_{b<a}\frac{(\tau_b-x)_+}{a-b}
  >h+E_*(x)+4\sum_{b>a}\frac{(x-\tau_b)_+}{b-a}.                           \tag{2}
$$
This rule allows matches in either direction of the derivative index. Successive applications use a finite collection of indices and constants fixed before $n$ grows.

For the proof take any $0\le r\le\lfloor xn\rfloor$ and write $z=r/n$. For $b<a$ the prime interval in (1) has $0<\ell<(M_b-r)/(a-b)$ if $M_b>r$. For $b>a$ it has $(r-M_b)/(b-a)<\ell\le r/(b-a)$, subject to $\ell>0$. Since $p=2\ell+1$, the prime number theorem gives weight $4n(\tau_b-z)_+/(a-b)+o(n)$ for $b<a$ and $4n\min(z,\tau_b)/(b-a)+o(n)$ for $b>a$, including the factor 2 in (1). The negative contribution in (1) has total weight $4nzH_{s-a}+o(n)$, by writing $\min(s-a,\lfloor r/\ell\rfloor)=\sum_{j=1}^{s-a}\mathbf1_{j\ell\le r}$. The PNT errors are uniform for the finitely many interval endpoints in a bounded interval of length $O_s(n)$: $\sup_{0\le t\le C n}|\vartheta(t)-t|=o(n)$ for fixed $C$. Omitting the small primes costs $o(n)$ in these bounded multiplicities. At omitted odd primes the actual denominator cost is at most $O_s(\log n)$ per prime, including $\log p$, as every coefficient through the prefix is a sum of products of at most $s$ inverse squares of odd numbers $O_s(n)$, followed by an odd-integral change of variable. The total of these losses is $o(n)$. At 2 the Taylor coefficients of all powers $f^j$, $0\le j\le s$, have bounded denominator by the [dyadic estimate of PR #46](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/dyadic.md).

For nonzero rational $[u^r]J_a$, summing (1) gives a lower bound on its logarithmic absolute value of
$$
4n\left(\sum_{b<a}\frac{(\tau_b-z)_+}{a-b}
       -\sum_{b>a}\frac{(z-\tau_b)_+}{b-a}\right)+o(n).
$$
Uncounted numerator primes can only increase the absolute value. In the other direction, the two-place moment estimate in [PR #46, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md) bounds $|[u^j]f^v|\le 2^s2^{-j}$ for $v\le s$. The coefficient of $(u-1)^if^v$ through index $r$ is bounded by $2^s(n+1)\max_{j\le\min(n,r)}\binom n j$. The binomial theorem with success probability $j/n$ bounds this maximum by $\exp(nE_*(z))$. Thus $\log|[u^r]J_a|\le (h+E_*(z))n+O_s(\log(n+2))$. The lower-bound expression is decreasing in $z$ and $E_*$ is nondecreasing. Condition (2) therefore forces all these rational coefficients to be exactly zero. The rounding at an interval endpoint changes prime weights by at most $O_s(\log n)$.
