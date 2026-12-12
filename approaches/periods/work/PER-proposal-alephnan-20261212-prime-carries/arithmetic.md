# Exact denominators of the elliptic moments

Write $G=\sum_{k\ge0}(-1)^k/(2k+1)^2=L(2,\chi_{-4})$,
$r=u/v\in\mathbb Q$ with $v>0$ and $\gcd(u,v)=1$, and
$\theta_r=G/2+r\pi^2/32$. Fix this reduced pair throughout.
Define
$$
  c_i=4^{-i}\binom{2i}i,\quad d_i=\frac1{(2i+1)c_i},\quad
  K(t)=\int_0^{\pi/2}\frac{d\phi}{\sqrt{1-t^2\sin^2\phi}},
  \quad C(t)=K(\sqrt{1-t^2}),\quad F_r(t)=\frac{K(t)+rC(t)/2}{4}.
$$
Use $0<t<1$ in the real integrals.

## 1. Affine data

We derive the formulas in
[#160, (M1)–(M2)](https://github.com/alephnan/CatalanTranscendence/blob/826738db8eb238961631ff70666bcc15f119d042/approaches/periods/work/PER-proposal-alephnan-20261212-cubic-transfer/moments.md)
for the present parameters. No claim about descent from that
unreviewed package is required. Set
$$
 M_j=\int_0^1 t^jF_r(t)\,dt = a_j\theta_r+b_j.
$$
These are *specified* rational coefficients, whether or not
$\theta_r$ is irrational. They are given by
$$
 \begin{aligned}
 a_{2k}&=c_k^2,& b_{2k}&=\frac{c_k^2}4\sum_{i<k}d_i^2,\\
 a_{2k+1}&=0,& b_{2k+1}&=\frac{d_k^2}4
                           \left(\frac r2+\sum_{i=0}^k c_i^2\right).
 \end{aligned}                                                       \tag{1}
$$

Indeed the density of the product $xy$ for the two measures
$dx/\sqrt{1-x^2}$ and $dy/\sqrt{1-y^2}$ on the unit interval is
$$
 \int_t^1\frac{dx}{\sqrt{(1-x^2)(x^2-t^2)}}=C(t)
$$
by $x^2=1-(1-t^2)\sin^2\phi$. The $j$th moment of $C$ is the
square of $\int_0^{\pi/2}\sin^j\phi\,d\phi$, hence equals
$(\pi c_k/2)^2$ at $2k$ and $d_k^2$ at $2k+1$ by parts.
For $K$, direct integration first in $t$ gives
$$
 \int_0^1K(t)\,dt=\int_0^{\pi/2}\frac{\phi}{\sin\phi}\,d\phi=2G,
 \qquad \int_0^1tK(t)\,dt=\int_0^{\pi/2}\frac{d\phi}{1+\cos\phi}=1 .
$$
For the first identity integrate by parts using $\log\tan(\phi/2)$,
then put $x=\tan(\phi/2)$ and expand $1/(1+x^2)$ under the
integral against $-\log x$, with summable absolute integrals.
The binomial series gives
$K(t)=(\pi/2)\sum_{k\ge0}c_k^2t^{2k}$ and
$(t(1-t^2)K')'=tK$. The flux $t(1-t^2)K'$ tends to one at one
by the second integral and is zero at zero. Thus $K$ grows at
most logarithmically at one. Two integrations by parts against
$t^{j-1}$, together with the homogeneous relation for $C$, give
$$
 M_0=\theta_r,\qquad M_1=(2+r)/8,\qquad
 j^2M_j=(j-1)^2M_{j-2}+1/4\quad(j\ge2).
$$
Substitution verifies (1).

Set $g=\gcd(2v,u)=\gcd(2,u)\in\{1,2\}$ and $\xi=2v\theta_r/g$.
Extend $a,b$ linearly from $t^j\mapsto a_j,b_j$. On $\mathbb Z[4t]$
use
$$
    A(P)=a(P),\qquad B(P)=2v\,b(P)/g,\qquad
    E(P)=A(P)\xi+B(P)=\frac{2v}{g}\int_0^1 PF_r.
$$
Then $A(P)$ is integral since $4^{2k}c_k^2=\binom{2k}k^2$.
Also $B(P)$ is integral at two. To see this, write $s_2(i)$ for
the number of ones in the binary expansion. Counting factors of
two in factorials gives $\nu_2(d_i)=2i-s_2(i)$, nonnegative
and nondecreasing. In the even case $k>0$ the central binomial
coefficient is even and its square absorbs $1/(2g)$ after scaling.
In the odd case every $d_k^2 c_i^2$ with $i\le k$ is integral
at two and $4^{2k+1}$ absorbs the remaining division by $4g$ for $k\ge1$.
For $k=0$ we have $B(4t)=(2v+u)/g$.

## 2. Prefix theorem

Let $P_j$ be any polynomials of degree $j$ in $4t$ with integer
coefficients and leading coefficient $\pm1$. Put
$$
    D_N=\operatorname{lcm}_{0\le j\le N}\operatorname{den} B(P_j),
    \qquad D_0=1 .
$$
Use positive reduced denominators and $\nu_p(0)=+\infty$.
For each odd prime $p\le N$, take $q=p^e\le N<p^{e+1}$ and
put $\chi=(-1)^{(p-1)/2}$. Then
$$
 \boxed{\displaystyle
 \nu_p(D_N)=2e-\mathbf 1_{N<2q}
        \min\{2,\nu_p(u+2v\chi^e)\}.}                              \tag{2}
$$
No other primes divide $D_N$. In particular the only possible
jumps $J_j=D_j/D_{j-1}$ are
$$
 \begin{array}{c|c}
 j & J_j\\ \hline
 p^e &p^{2-\epsilon}\\
 2p^e &p^\epsilon
 \end{array}
 \qquad \epsilon=\min\{2,\nu_p(u+2v\chi^e)\},\quad p>2,\ e\ge1 .
                                                                         \tag{3}
$$
Every $J_j$ is at most $j^2$. The theorem also applies when
$P_0=2$, since $B(1)=0$.

### Upper bounds and the first possible jump

Triangular changes of basis over $\mathbb Z$ preserve each prefix
of denominators, so use $(4t)^j$. At an odd prime $p$,
$\nu_p(c_k)\ge0$ and
$$
  -\nu_p(d_i)=\sum_{l\ge1}
   \left(\left\lfloor\frac{2i+1}{p^l}\right\rfloor
   -2\left\lfloor\frac i{p^l}\right\rfloor\right).
$$
Each summand is zero or one and vanishes for $p^l>2i+1$.
Formula (1) gives the upper bound $2e$ after the factor $2v$
clears $r/2$. It also excludes primes above $N$.
Fix a power $q=p^e$ and let $h=(q-1)/2$. At $i=h$ the sum
has exactly $e$ ones. For every $h\le k<q$,
$$
              \sum_{i=0}^k c_i^2\equiv\chi^e\pmod{p^2}.             \tag{4}
$$
Indeed for $i\le h$,
$$
 \binom hi\binom{-h-1}i
   =c_i^2\prod_{a=1}^i\left(1-\frac{q^2}{(2a-1)^2}\right)
   \equiv c_i^2\pmod{p^2}
$$
since $2a-1<q$. Their sum to $h$ is $\binom{-1}h=(-1)^h=\chi^e$
by the binomial theorem and reduction of $p^e$ modulo four.
For $h<i<q$ the term at $p^e$ in the factorial valuation of
$\binom{2i}i$ is one, so $c_i^2\equiv0\bmod p^2$.

Now the odd degrees from $q$ through $2q-1$ have denominator
exponent at most $2e-\epsilon$, and degree $q$ attains this
bound if $\epsilon<2$. For the even degrees $2k<2q$, either
$k\le h$, when the inner denominators in (1) cost at most
$2(e-1)$, or $h<k<q$, when $c_k^2$ saves two powers.
Degrees below $q$ already have maximum $2(e-1)$ by induction,
starting with zero for $e=1$. Here $2p^{e-1}<p^e$ for odd $p$.
This proves (2) up to $2q-1$, including $\epsilon=2$.

### The second jump

If $p\mid v$ then $\epsilon=0$, so it suffices to consider $p\nmid v$.
Now $c_q$ is a unit by the factorial valuation, and (1) at $2q$
attains denominator exponent $2e$ if
$$
                    \sum_{i=0}^{q-1}(q d_i)^2\not\equiv0\pmod p.
$$
Terms with $i<h$ vanish modulo $p$. Also $q d_{q-1}$ is a unit
by the floor sum. For $0\le l\le h$ the exact ratio
$$
   \frac{d_{q-1-l}}{d_{q-1}}
       =\prod_{a=1}^l\frac{2q-2a+1}{2q-2a}
       =c_l\prod_{a=1}^l\frac{1-2q/(2a-1)}{1-2q/(2a)}
$$
is $c_l$ times a unit congruent to one modulo $p$.
Thus the sum is congruent to $(q d_{q-1})^2\chi^e$ by (4),
which is nonzero. This completes the induction.

## 3. Cost without correction

Consequently
$$
        \lim_{N\to\infty}\frac{\log D_N}N=
          \begin{cases}3/2&r=\pm2,\\ 2&r\ne\pm2.\end{cases}        \tag{5}
$$
Powers of exponent at least two contribute $O(\sqrt N\log N)$.
For $r\ne\pm2$ only the finitely many prime divisors of
$(u-2v)(u+2v)$ can reduce a first jump. For $r=\pm2$ one
class modulo four moves the whole jump to twice the prime.
The primes of that class in $(N/2,N]$ have log sum $N/4+o(N)$.
Here and for the sum over both classes we use the prime number
theorem in the fixed progressions $1,3\bmod 4$, for instance
[Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2, (1.12)](https://arxiv.org/pdf/1802.00085#page=5)
with modulus four and a coprime class (source statement checked).
The finite identities (2)–(4) use no asymptotics.

## 4. The two coordinates together

The additive lattice generated by the pairs $(A(P_j),B(P_j))$
through any degree $N\ge2$ is exactly
$$
                     \mathbb Z\times D_N^{-1}\mathbb Z.             \tag{L}
$$
Here take $P_0=1$ or $-1$. Indeed the pairs at $1,4t,(4t)^2$
are $(1,0),(0,(2v+u)/g),(4,2v/g)$. The two last vertical
coordinates have gcd one, so the lattice contains $\mathbb Z^2$.
Subtracting integral first coordinates and using the lcm
definition proves (L). This is why we divide by $g$, which
does not affect a single odd jump in (2).
