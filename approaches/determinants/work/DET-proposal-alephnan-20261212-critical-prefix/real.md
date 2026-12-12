# Positive errors across the critical prefix

Use (3) of [the theorem](proof.md), $n=2r+1$, and
$\mu=\mu_n$ from [(11)](graph.md). In this file
$E_i=Gv_i-u_i$.

## 1. A discrete difference formula

For integers $k\ge0$ put
$$
 R(k)=\frac{(k+r)!^2}{k!\,\Gamma(k+2r+3/2)},\qquad
 \nabla R(k)=R(k)-R(k-1),
$$
extending $R$ by zero at negative integers. Then
$$
 \mu(k)A(k)=\frac{\sqrt\pi}{2(r!)^2c_r}\nabla^rR(k).                 \tag{15}
$$
Indeed for $0\le h\le r$,
$$
 \nabla^hR(k)=
 \frac{(k+r-h)!^2}{k!\,\Gamma(k+2r+3/2)}Q_h(k),
 \quad Q_0=1,\quad
 Q_{h+1}(k)=(k+r-h)^2Q_h(k)-k(k+2r+1/2)Q_h(k-1).
$$
The recurrence works at $k=0$ as well. Cancellation of leading
terms gives $\deg Q_h\le h$ and $Q_r(0)=(r!)^2$.
For fixed $r$, the differences are $O_r((k+1)^{-h-1/2})$
by Stirling's formula. Thus $\nabla^rR$ annihilates polynomials
of degree $<r$ by $r$ summations by parts. In detail, each
step moves a backward difference to the other factor as a
negative forward difference. The boundary at the lower end
vanishes by the zero extension, and at the upper end the
product of $\nabla^{r-1-j}R(k)$ with the $j$th difference of
a polynomial of degree $\le r-1$ is $O_r((k+1)^{-1/2})$.
Consequently $Q_r$ lies in the one-dimensional space (11).
Using $A(0)=1/c_r$ proves (15).

## 2. Exact sign and initial size

By (9)–(11),
$$
 E_i=\frac{c_i r!}{4}(r+1-i)_r
             \sum_{k\ge0}\frac{\mu(k)A(k)}{k+i+1/2}.
$$
Here division of $(k+r+3/2)_r$ by $k+i+1/2$ leaves the
displayed remainder, and the polynomial quotient of degree
$<r$ contributes zero. By (15) and summation by parts,
$$
 E_i=\frac{\sqrt\pi\,c_i(r+1-i)_r}{8c_r}
               \sum_{k\ge0}\frac{R(k)}{(k+i+1/2)_{r+1}}>0 .         \tag{16}
$$
The $r$th negative forward difference of $1/(k+i+1/2)$ is
$r!/(k+i+1/2)_{r+1}$. The same boundary argument now uses
differences decaying at infinity.

We need both upper and lower polynomial bounds for $E_0$.
Up to absolute multiplicative constants the summand of (16),
including $(r+1)_r$ and excluding the factor $\sqrt\pi/(8c_r)$,
is
$$
   \frac{(2r)!\,(k+r)!}{r!\,(k+2r)!}
       \frac1{\sqrt{(k+1)(k+r+1)(k+2r+1)}} .
$$
This follows by applying $\Gamma(a+1/2)/\Gamma(a+1)
\asymp (a+1)^{-1/2}$ at $a=k,k+r,k+2r$ with the one-step
gamma shifts as needed. The factorial quotient is at most
one and equals one for $k=0$. Summing the majorant
$(k+1)^{-3/2}$ and keeping the first term for the lower
bound gives $\log E_0=O(\log(r+2))$.

## 3. The other coordinates

In §2's first sum one may replace $A(k)$ by
$A(k)^2/A(-i-1/2)$ after summation. Indeed the divided
difference of $A$ has degree $<r$ and (11) applies. Put
$$
             Z_i=\sum_{k\ge0}\frac{\mu(k)A(k)^2}{k+i+1/2}.
$$
It converges, and $1/(2i+1)\le Z_i/Z_0\le1$ by termwise
comparison. Thus
$$
 \frac{E_i}{E_0}
     =c_i\,\frac{(r+1-i)_r}{(r+1)_r}\,
           \frac{A(-1/2)}{A(-i-1/2)}\,\frac{Z_i}{Z_0}.               \tag{17}
$$

For $z=i/r$ the logarithm of $A(-i-1/2)$ equals
$r g(z)+O(\log(r+2))$ uniformly for $r\ge1$.
To see this, write the positive terms as
$$
   \binom rh^2\binom{i+h}h\,\frac{c_{i+h}}{c_i c_{r-h}} .
$$
The $c$ factors cost $O(\log(r+2))$ in the log.
Stirling's formula gives $r$ times the function maximized
in $g$ at $h/r$, with the same error including endpoints.
Rounding a maximizer to the nearest grid point also costs
$O(\log(r+2))$, since the modulus of continuity of
$x\log x$ on $[0,2]$ at mesh $1/r$ is
$O(\log(r+2)/r)$. The sum and the largest term differ by at most
a factor $r+1$. Taking account of $\binom ri$ in (3) gives
the first part of (7).

The log of the rising-factorial ratio in (17) equals
$r(L(z)-2\log2)+O(\log(r+2))$. Since $g(0)=2\log2$,
formula (17) gives the second part of (7), again with
$O(\log(r+2))$ log error. For a useful uniform bound,
$L(z)\le 2\log2-z\log2$ by differentiation. In the maximum
defining $g(z)$ take $t=1/2$. The extra term
$$
 \ell(z+1/2)-\ell(z)-\ell(1/2)
$$
is concave in $z$, zero at $0$ and larger than $\log2$
at $1$ because $27>16$. Hence $g(z)\ge2\log2+z\log2$.
We conclude that $E_i\le4^{-i}\exp(O(\log(r+2)))$
uniformly.

Finally, for $z=2/3$ the maximizing $t$ is
$(\sqrt{33}-1)/8$. Indeed the derivative in $t$ is the
logarithm of $(1-t)^2(t+z)/t^3$, strictly decreasing
through zero. Substitution at the critical point gives
$$
                   g(z)=-2\log(1-t)+z\log(1+t/z).
$$
This expression is used in [the rate certificate](bounds.py).
