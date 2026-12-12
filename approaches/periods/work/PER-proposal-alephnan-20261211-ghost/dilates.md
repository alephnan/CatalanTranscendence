# Direct delay in the angular logarithm

## Rate check

There is a distinct arithmetic tradeoff if the integral must stay
in the original coordinate with a single rational logarithm times
$T/(1-x)$. The product of initial degree and prefix log-rate is
$5/2$ for $A,E$ in [Theorem 1](proof.md). An ordinary substitution
of order $m$ multiplies the initial degree by $m$ and divides the
rate by $m$. The direct construction below gives $2+1/K$, strictly
smaller for $K>2$, at the expense of a shrinking disk. The
[replay](output.txt) uses the reduced prefix of $T U_K$.

| $K$ | $N=300$ | $N=600$ | $N=1200$ | Limit |
|---:|---:|---:|---:|---:|
| 2 | 0.76330446 | 0.81862387 | 0.81571347 | $5/6$ |
| 3 | 0.52592695 | 0.56733123 | 0.56910692 | $7/12$ |
| 4 | 0.40653044 | 0.41472708 | 0.43777414 | $9/20$ |

**Proposition 4 (proved here).** For each $K\ge2$ take the $K+1$
integers $n\equiv1\bmod4$ with $|n|\le2K+1$ and put
$$
 c_n=6n\prod_{m\ne n}\frac{-m}{n-m},\quad
 L_K=\sum_n c_n\log C_6^*(z^n),\quad
 U_K=-\frac12\int_0^x L_K(v)\frac{T(v)}{1-v}\,dv ,
$$
using the notation of (4). Then $U_K(\alpha)=G$ by continuation
along the real interval and $T(G-U_K)$ is regular at $\alpha$.
The initial degree is $K+1$. For all sufficiently large primes
$p$, the first costs of $p^{2h-1},p^{2h}$ occur at
$Kp^h+p^{h-1},(K+1)p^h$ for every $h\ge1$. The prefix log-rate is
$1/K+1/(K+1)$.

**Proof.** Lagrange interpolation at zero gives
$\sum c_n/n=6$, $\sum c_n n^j=0$ for $0\le j<K$ and
$\sum c_n n^K\ne0$ by the Vandermonde determinant.
The shift $v=nu-\pi/4$ in [the angle calculation](angles.md)
gives
$$
 \int_0^{\pi/4}\log C_6^*(e^{inu})\,du
       =(\pi/2)\log2-\frac{2G}{3n}.
$$
Indeed after subtracting $2\log2$ the integrand in $v$ is a
cosine series of mean zero, whose integral from zero vanishes
at $(n-1)\pi/4\in\pi\mathbb Z$. This proves the endpoint.

Each $W(z^n)$ equals $(-1)^{(n-1)/4}\sqrt2\,T_{|n|}(w/\sqrt2)$
with $T_j$ here the Chebyshev polynomial. This is integral in $w$
by the recurrence $S_{j+2}=2(w^2-1)S_j-S_{j-2}$ on odd indices,
starting with $w,2w^3-3w$. The log arguments are positive on the
interval and take value one at zero, giving regularity as in (5).
The $K$th derivative of $\log C_6^*(e^{iu})$ at zero is
$2\bmod4$. In fact put $v=w-1$ and expand
$\log(1+2(v+2v^2))$. The $m$th power of $v+2v^2$ has all
derivatives at zero divisible by $m!$ by the multinomial formula,
while $w^{(K)}(0)=\pm1$. Thus the moments give order exactly $K$
for $L_K$.

Clear the fixed denominators of $c_n$ to use
[the local calculation](arithmetic.md). For $p>2K+1$ the
operation (6) commutes with these signed dilations. The transformed
product takes value one at the basepoint since $\sum c_n=0$.
Its logarithm also vanishes to order at least $K$ by the same
moments. For $1\le j<K$, the block computation of (8) gives
$$
 S_{(j+1)p}-S_{jp}\equiv A_j(C^{[p]})/(jp)\equiv0\pmod p,
$$
using $1+j(1-U(r))\equiv U(r)^{-j}\bmod p^2$ there.
Thus $S_{jp}\equiv0$ for $1\le j\le K$.
The lift (10) gives $p^{h-1}S_{jp^h}\equiv0\bmod p$ throughout
this range by applying its lifting identity to each $A_{\ell p^h}$
with $\ell<j$. Between these indices the cost is at most $2h-2$
because $\nu_p(n)<h$ and $A_{\ell p^h}\equiv0$ for $\ell<K$.
For $Kp^h<n\le(K+1)p^h$ the cost is $h+\nu_p(n)$, as the
index $Kp^h$ alone contributes a unit after multiplication of
$S_n$ by $p^h$ for all sufficiently large $p$. The remaining
indices below $p^{h+1}$ cost at most $2h$ by (7).
The finitely many excluded primes cost $O_K(\log N)$ in total
by the integral log arguments and one integration. Summation by
the prime number theorem proves the rate.

**Geometric cost.** For $N_0=2K+1$ the radius of $T(G-U_K)$
is exactly
$$
 \min_{C_6^*(z^n)=0,\ n\text{ as above}}
     \left|\frac{(z-1)(z-i)}{(z+1)(z+i)}\right|
 \ \sim\ \frac{\sqrt{(\log2/2)^2+(\pi/12)^2}}{2N_0}.
$$
The zeros have $|\log|z||=(\log2)/(2|n|)$ by the angle factors,
so distinct $n$ cannot cancel. They are simple and none is a
branch point of $W$. A zero with $|n|=N_0$ can be chosen with
$|\arg z|=\pi/(12N_0)$, giving $|z-1|<1/(2N_0-1)$ and modulus
of the displayed quotient below $1/(2N_0)<\alpha$. This proves
the exact minimum by the logarithmic singularity in (5).
For the asymptotic, a minimizing $z$ must approach $1$ or $i$.
Exchange these by $z\mapsto i/z$ if needed. Near one the quotient
has modulus asymptotic to $|\log z|/2$, and the angle factors
force $|n\log z|\ge\sqrt{(\log2/2)^2+(\pi/12)^2}$.
The chosen zero attains this last bound.
