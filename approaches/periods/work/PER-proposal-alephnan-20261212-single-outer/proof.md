# One real outer pole for all rational Catalan slopes

## 1. Rate check and theorem

Write $G=\sum_{j\ge0}(-1)^j/(2j+1)^2=L(2,\chi_{-4})$.
For fixed rational $\kappa$, irrationality of $G-\kappa\pi^2$
follows from integer linear forms in that value and $1$ which
are nonzero and tend to zero along an unbounded sequence. We
arrange a real pole with the **same nonzero residue at every
slope**. After bounding the other singularities the test becomes
a finite set of rational linear equations subject to a size bound
and one nonzero integer evaluation. The first equation alone
forces an evaluation too large for this test at **every**
sufficiently large index.

For $N\ge3$ put
$$
 n=5N,\quad b=N,\quad d=7N,\qquad S(y)=y(1-y),\qquad
 P_N(y)=\frac1{n!}\left(\frac d{dy}\right)^n S(y)^{n+b}.
$$
For a polynomial $M$ over $\mathbb Q$ set
$$
 \begin{split}
 q&=M(2),\qquad
 V(y)=\int_0^y\frac{M(t)-q}{t-2}\,dt,\qquad v=V(1),\\
 a&=2i,\qquad c=2+2i,\qquad \ell=\log 2,\quad
 \theta=\arctan(1/2).
 \end{split}                                                       \tag{1}
$$
The integrand defining $V$ is a polynomial. For $\tau=48\kappa$
the test at $N$ uses $M=P_N T$ and requires
$$
 T\in\mathbb Z[y],\qquad \deg T\le12,\qquad
 \|T\|_\infty\le e^{d/4},\qquad T(2)\ne0,                          \tag{2}
$$
where the norm is the largest absolute coefficient. Its rational
linear equations, splitting complex equations into real and
imaginary parts, are
$$
 \begin{split}
 3V(c)-2\overline{V(a)}-v&=0,\\
 V(a)&=-v/2+\frac{2\tau}{\tau-i}V(4),\\
 \tau\big(V(-2)-2V(4)+v\big)&=0.
 \end{split}                                                       \tag{3}
$$

**Theorem (proved here, rung none).**

1. There are forms $\mathcal G,\mathcal H$ defined in (5) such
   that the thirteen rows $M=y^jP_N$, $0\le j\le12$, give pairs
   of rational linear forms in
   $G,\pi^2,\pi,\theta,\log2,\log3,\log5,1$. With the common
   scalar $D_N$ of (9), all coefficients become integers. The
   log cost divided by $d$ has limit below $1.199$. The maximum
   cleared coefficient is below $e^{3.611d}$ for large $N$.
   For every fixed rational $\tau$ and all sufficiently large
   $N$, (2) implies
   $$
      0< |D_N(\mathcal G+\tau\mathcal H)(P_N T)| < e^{-.011d}.    \tag{4}
   $$
   The lower inequality here asserts nonvanishing. The first
   and second forms have respective leading terms $qG$ and
   $-q\pi^2/48$. Equations (3) remove precisely the five other
   nonconstant slots in the combination, leaving
   $q(G-\kappa\pi^2)+r$ with $r\in\mathbb Q$.
2. Over $\mathbb Q$, before the size bound, the paired matrix
   of thirteen rows has formal rank nine. At fixed nonzero
   $\tau$ the combined matrix has rank seven and the equations
   (3) have rank five. At zero the ranks are six and four.
3. For every integral $T$ of degree at most twelve with
   $T(2)\ne0$ satisfying the first equation of (3),
   $$
      \log|T(2)|\ge (29/105-o(1))d ,\qquad 29/105>.2761 .
   $$
   This is uniform over the inputs, including the slope.
   Consequently (2)–(3) have no solution for sufficiently
   large $N$, even with a slope depending on $N$. If we
   drop $T(2)\ne0$ and keep the other bounds, every solution
   at a fixed rational slope gives the formally zero projected
   row for all sufficiently large $N$.
4. The [extension](growth.md) permits a degree cap $J_N\ge12$
   with $\limsup J_N/d\le1/5000$, the same coefficient cap
   and the same asymptotic upper bounds in part 1. The
   evaluation lower rate in part 3 is still above $.2755$,
   so its conclusions are unchanged. The formal ranks hold
   for all large $N$. An explicit space of dimension $J_N-12$
   maps to zero in both rows.

**Decision.** Stop this test at the stated scale. A solution
of (2)–(3) at unbounded indices for a fixed slope would give
irrationality by (4), after multiplication by the fixed
denominator of $\tau$. Part 3 excludes this possibility.
Changing the slope or allowing arbitrary sparse indices
does not remove the obstruction.

**Exponents.** In §4 the real pole gives raw log decay
$\gamma d+o(d)$ per row, $1.4606<\gamma<1.4607$. After
subtracting the pole, the remaining terms decay faster than
$e^{-1.712d}$. Thus the allowed $d/4$ costs less than both
$\gamma-1.199$ and $1.712-\gamma$ per $d$. The raw pole rate
minus the log cost of (9) is about
$.26202$, below the necessary evaluation rate $.2761$.
More precisely, at the common normalization the pole term
alone grows exponentially after the first elimination if
$T(2)\ne0$. The obstruction to (2)–(3) is independent of
this normalization. We make no growth claim for the primitive
form obtained by removing content from a single combination
outside the cap.

The [replay](replay.py) computes the primitive multiplier by
removing common content across the two sets of thirteen rows.
For each set the raw decay uses the maximum absolute value.
The last two columns use the smaller raw decay minus the log
multiplier, and the log primitive height. All entries after
$d$ are divided by $d$ and [certified to the displayed
rounding](checks.md).

| $N$ | $d$ | Multiplier | Raw $\mathcal G$ | Raw $\mathcal H$ | Net | Height |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 56 | 1.165050 | 1.347439 | 1.671766 | .182389 | 3.788492 |
| 16 | 112 | 1.130762 | 1.407126 | 1.701978 | .276364 | 3.639434 |
| 32 | 224 | 1.154576 | 1.435448 | 1.711736 | .280872 | 3.609999 |
| 64 | 448 | 1.186058 | 1.448842 | 1.714745 | .262784 | 3.617042 |

## 2. Periods and elimination

For $z\in\{a,c,4,-2\}$ take principal logarithms on the
segment and define
$$
 \begin{split}
 I(M)&=\int_0^1\frac{M(y)}{y-2}\,dy,\qquad
 J_z(M)=\int_0^1\frac{M(y)\log(1-y/z)}{y-2}\,dy,\\
 \mathcal G(M)&=2\Im J_a(M)+3\Im J_c(M)-\tfrac{3\pi}4 I(M),\\
 \mathcal H(M)&=-3\Re J_c(M)+2\Re J_a(M)
                   +2J_4(M)-J_{-2}(M)+\tfrac{\ell}2 I(M).
 \end{split}                                                      \tag{5}
$$
Both kernels use the same outer denominator. We first check that
$\mathcal G(1)=G,\ \mathcal H(1)=-\pi^2/48$.

Write $L(w)=\operatorname{Li}_2(w)=\sum_{j\ge1}w^j/j^2$ on
the closed unit disk and $u=(1+i)/2$. With $x=1-y/2$,
integration of the series gives
$$
 \begin{split}
 I(1)&=-\ell,\\
 J_a(1)&=-\ell\log(1+i)+L(u)-L(u/2),\\
 J_c(1)&=\ell\log(1-i)+L(i)-L(i/2),\\
 J_4(1)&=\ell^2+L(-1)-L(-1/2),\\
 J_{-2}(1)&=-\ell^2+L(1/2)-L(1/4).
 \end{split}
$$
Indeed $dy/(y-2)=dx/x$ with limits $1,1/2$. For $a,c$ the
two logarithm arguments are $(1+i)(1-ux)$ and
$(1-ix)/(1-i)$. For $4,-2$ they are $(1+x)/2$ and
$2(1-x/2)$. The integrated absolute series converge.

For clarity, the dilogarithm identities used here follow by
differentiation from $dL(w)=-\log(1-w)\,dw/w$. The elementary
values are $L(-1)=-\pi^2/12$, $L(i)=-\pi^2/48+iG$ and
$L(1/2)=\pi^2/12-\ell^2/2$ by the Basel sum, duplication
$L(w)+L(-w)=L(w^2)/2$, and reflection
$L(t)+L(1-t)=\pi^2/6-\log t\log(1-t)$ for $0<t<1$
(the constant follows at zero). For $s=\bar u,\ w=1/2$ set
$t=sw,\ s'=(s-t)/(1-t),\ w'=(w-t)/(1-t)$. Use
$$
 L(t)=L(s)+L(w)-L(s')-L(w')-\log(1-s')\log(1-w').
$$
To check this branch of Abel's identity, keep $s$ fixed and
move $w$ from $0$ to $1/2$. Differentiate, using
$1-s'=(1-s)/(1-t)$ and $1-w'=(1-w)/(1-t)$, and evaluate at
$w=0$. All arguments of $L$ have modulus below one on this
path and the logarithms are continuous from the displayed
factorizations. Also
$L(z/(z-1))=-L(z)-\tfrac12\log^2(1-z)$
by differentiation along the segments to $z=i/2,-u,-i$
and continuity at the endpoint.

Here $s'=(i/2)/(i/2-1)$ and $w'=u/(1+u)$.
Combining the squares of logs gives
$\tfrac12(\log(1-i/2)-\log(1+u))^2=\tfrac12\log^2(1+i)$,
since $(1-i/2)/(1+u)=1/(1+i)$ with the indicated arguments.
Duplication at $u$ now gives
$$
 L(\bar u/2)=L(\bar u)+L(1/2)+\tfrac32 L(i/2)-L(u)
                        +\tfrac12\log^2(1+i).
$$
Substituting this and $L(u)=-L(-i)-\tfrac12\log^2(1+i)$ yields
$$
 \begin{split}
 3J_c(1)-2\overline{J_a(1)}
 &=3L(i)+2L(-i)+2L(1/2)+2\log^2(1+i)+5\ell\log(1-i)\\
 &=-\pi^2/16+2\ell^2+i(G-3\pi\ell/4).
 \end{split}
$$
Finally $2J_4(1)-J_{-2}(1)=5\ell^2/2-\pi^2/12$ by duplication
at $1/2$. This proves both stated periods, with the log products
cancelled.

For the reduction put $Y_z=v-V(z)$ and $L_z=\log(1-1/z)$.
Integration by parts gives
$$
 I(M)=-q\ell+v,\qquad
 J_z(M)=qJ_z(1)+Y_z L_z-R_z,\qquad
 R_z=\int_0^1\frac{V(y)-V(z)}{y-z}\,dy .                          \tag{6}
$$
The last integral is polynomial integration. We have
$$
 L_a=\tfrac12\log5-\ell+i\theta,\quad
 L_c=\tfrac12\log5-\tfrac32\ell+i(\pi/4-\theta),\quad
 L_4=\log3-2\ell,\quad L_{-2}=\log3-\ell .
$$
In $\mathcal G+\tau\mathcal H$ the two equations for
$\log5,\theta$ are equivalent to $3Y_c=2\overline{Y_a}$.
Indeed for $Y_a=A+iB,\ Y_c=C+iE$ they set
$(2B+3E)+\tau(2A-3C)$ and
$(2A-3C)-\tau(2B+3E)$ to zero. The $\log3$ equation
is $\tau(2Y_4-Y_{-2})=0$. After these three eliminations
the $\pi,\ell$ equations read
$$
      A-\tau B=3v/2,\qquad B+\tau(A-2Y_4+v/2)=0.
$$
Solving gives exactly (3), including $\tau=0$.
These are formal coefficient calculations. No independence
hypothesis on the real constants is used.

## 3. Clearing and height

Let $d_j=\operatorname{lcm}(1,\ldots,j)$, $m=d+12$.
For integral $M$ of degree at most $m$ all coefficients of (5)
in our eight slots are cleared by
$$
                          48\,d_m d_{\lfloor m/2\rfloor}.          \tag{7}
$$
The first division in (1) preserves integrality. In (6) a monomial
of $V$ of degree $j$ costs a factor $j$ from the first integration.
Its contribution to $R_z$ has denominators $jk$, $1\le k\le j$.
The term $k=j$ is independent of $z$ and real. It cancels in
$\mathcal G$ by the imaginary parts and in $\mathcal H$ by
$-3+2+2-1=0$. For $k<j$ compare the two valuations of $j,k$
at any prime. The smaller is at most the valuation in
$d_{\lfloor m/2\rfloor}$ since two different positive indices
cannot both be multiples of a prime power greater than $m/2$.
The fixed $48$ covers all constants in (5)–(6).

The expansion
$$
    P_N(y)=\sum_{j=0}^{6N}(-1)^j
             \binom{6N}j\binom{6N+j}{5N}y^{N+j}
$$
gives a common saving. Let $B_N$ be the product of primes $p$
with $x=N/p$ in the disjoint intervals
$$
 t+j/6\le x<t+\min(j/5,(j+1)/7),\qquad
     0\le t<32,\quad 1\le j\le5,\quad t,j\in\mathbb Z.             \tag{8}
$$
Then $\{n/p\}+\{b/p\}\ge1$ and $\{n/p\}+2\{b/p\}<2$.
For a term of index $k$ in the expansion to survive the first
binomial modulo $p$ requires
$\{k/p\}\le\{(n+b)/p\}$ by the first-power factorial counts.
Thus $\{k/p\}+\{b/p\}<1$ while
$\{n/p\}+\{(k+b)/p\}\ge1$. The second binomial is divisible by
$p$. Hence $P_N/B_N$ is integral. Use the common multiplier
$$
                    D_N=48\,d_m d_{\lfloor m/2\rfloor}/B_N .       \tag{9}
$$
The prime number theorem $\sum_{p\le x}\log p=x+o(x)$
([Selberg (1.1)–(1.2)][pnt], **source statement checked**)
gives $\log d_j=j+o(j)$ since higher powers contribute
$O(\sqrt j\log^2 j)$. Applied to (8), it gives
$\lim(\log B_N)/N=\sum_{[u,w)}(1/u-1/w)>2.109$ by rational
arithmetic. Thus $\lim(\log D_N)/d<1.199$.

The polynomial $P_N$ is orthogonal on $[0,1]$ to degrees below
$n$ by parts. It has the endpoint factors $S^b$ and its remaining
$n$ roots are simple and in $(0,1)$. Otherwise multiplying by
the polynomial of the interior sign changes contradicts
orthogonality. For $r\in[0,1]$, the distance to every point
in the convex hull of $0,1,2,4,-2,a,c$ is at most $4-r$.
The product over the roots bounds $|P_N|,|P_N'|$ there by a
polynomial in $N$ times $|P_N(4)|$, using $4-r\ge3$ also for
the differentiated product. For each fixed shift $0\le j\le12$
this bounds (1) and (6) by the same amount up to a polynomial
factor. Both divided differences are integrals of the derivative
on a segment in this hull.

At $4$ the derivative formula gives
$|P_N(4)|=[X^{5N}]\big((4+X)(3+X)\big)^{6N}$. Evaluating the positive
polynomial at $X=247/100$ bounds its log divided by $d$ by
$[6\log((4+X)(3+X))-5\log X]/7<2.412$.
This proves the height bound.

## 4. The separate pole and nonvanishing

Use complex analytic kernels in (5) by replacing real and
imaginary parts of the logarithms with their half sums and
divided differences with the conjugate logarithms. Evaluated
at $y=2$, the numerators of the kernels in (5) are $\pi/2$
and $0$ respectively. Indeed the logarithms there have values
$\ell/2+i\pi/4,-\ell/2+i\pi/4,-\ell,\ell$ at $a,c,4,-2$.
Thus every combination $\mathcal G+\tau\mathcal H$ has residue
$\pi/2$ at $2$. Removing it leaves kernels analytic up to the
logarithmic cuts starting at $a,c$, their conjugates and $4,-2$.
Choose vertical cuts away from the real axis for the nonreal
points and outward real cuts for the real ones.

For $z$ outside $[0,1]$ write
$$
 I_N(z)=\int_0^1\frac{P_N(y)}{y-z}\,dy
       =\int_0^1\frac{S(y)^{6N}}{(y-z)^{5N+1}}\,dy .                \tag{10}
$$
The second expression follows by $n$ integrations by parts.
At $2$ the integrand has constant sign. The maximum of
$S(y)^6/(2-y)^5$ occurs at $4/7$, by differentiation.
Upper bounding by the maximum and lower bounding on a small
interval about it gives
$$
 |I_N(2)|=e^{-\gamma d+o(d)},\qquad
 \gamma=\frac{6\log(49/12)+5\log(10/7)}7 .                         \tag{11}
$$

For the other kernels use $w=\sqrt{1-1/z}$ with positive real
part. In (10) deform the path to $y=s/(w+s)$, $0\le s<\infty$.
It stays on the opposite side of the real line from nonreal
$z$ and is the original segment for real $z$. Along it
$$
 \left|\frac{S(y)}{y-z}\right|\le
 \frac1{|z|\,|1+w|^2},\qquad
 |S(y)|\le\frac1{2+2\cos(\arg w)}.
$$
Indeed the reciprocal of the first modulus is
$|zw|\,|s+s^{-1}+w+w^{-1}|$, minimized at $s=1$ by the
positive real part of $w+w^{-1}$. The second estimate follows
from $s/|w|+|w|/s\ge2$. The integral of $|dy|/|y-z|$ is
bounded on compact sets of such $z$, as seen by the same
parametrization.

On the cuts $z=\pm iv$ or $2\pm iv$ with $v\ge2$,
$|\arg w|\le\tfrac12\arctan(1/2)$. Using
$|z|\,|1+w|^2=|z|+|z-1|+2\sqrt{|z||z-1|}\cos(\arg w)$,
the smallest lower bound comes from $z=2i$ with equality
there. On the two real cuts both bases are larger. Consequently
the log decay bound per $d$ from (10) on these cuts is at least
$$
 \alpha=\frac{5\log(2+\sqrt5+2\sqrt{2+\sqrt5})
              +\log(2+\sqrt{2+4/\sqrt5})}{7}>1.712 .               \tag{12}
$$
For a Cauchy contour first take a large fixed circle, on which
the same bases suffice by $w\to1$, and excise narrow closed
neighborhoods of the cuts. On the remaining compact parts the
bases obey these estimates with arbitrarily small fixed losses
by continuity. Fix the contour disjoint from $[0,1]$ before
letting $N$ grow. Apply Cauchy's formula to the analytic kernel
times $y^j$ and interchange the two integrals. The contour
bound on $|I_N(z)|$ now bounds the corresponding integral
against $P_N$ up to a fixed factor, uniformly for $j\le12$.

Since $I(P_N T)=T(2)I_N(2)$ by orthogonality, the result is
$$
 (\mathcal G+\tau\mathcal H)(P_N T)
   =\tfrac{\pi}2 T(2)I_N(2)
    +O_\tau\big(\|T\|_\infty e^{-1.712d}\big).                      \tag{13}
$$
Under (2), $1\le |T(2)|\le8191 e^{d/4}$. The error is smaller
than the first term for large $N$, uniformly for this fixed
$\tau$. With (9) and (11) this proves (4).

[The Jacobi identities and formal rank](rank.md) prove part 2.
[The prime calculation](arithmetic.md) proves the necessary
divisor of $T(2)$ in part 3. For the final assertion there,
$t=T(2)=0$ now follows for large $N$. If all of (3) hold,
the projected row then has only a rational constant term.
After multiplication by $D_N$ and the fixed denominator of
$\tau$ this is an integer. By (13) and the size cap its
absolute value tends to zero, so the constant itself must
vanish. This does not assert $T=0$. The
[shift extension](growth.md) proves part 4.

[pnt]: https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2
