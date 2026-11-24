# A connection coefficient and two real approximation rates

Fix the positive real branches on $0<w=\sqrt{1+16x}<1$. Put
$$
 F(t)={}_2F_1(1/2,1/2;1;t),\qquad
 A=wF(1-w^2),\quad C=wF(w^2),\quad
 D=-\tfrac14 w^2 {}_3F_2(1,1,1;3/2,3/2;w^2).
$$
Write $B$ for the solution holomorphic at $x=0$ of
$x(1+16x)^2 B''+(1+16x)^2 B'-4B=1+16x$ with $B(0)=0$,
$B'(0)=1$. Derivatives in this definition are in $x$. We follow
the normalizations of Calegari, Dimitrov and Tang, immediately before
(5.10). Their (5.9) and the definition of $D$ can also be checked from
the hypergeometric coefficient recurrences. [arXiv:2510.04156v1, §5.2](https://arxiv.org/html/2510.04156v1#S5.SS2)

## 1. The sign of the real connection

In the $w$-coordinate the differential operator, divided by four, is
$$
 Lf=w^2(w^2-1)f''+w(w^2+1)f'-f.
$$
Then $LA=LC=0$, $LB=LD=w^2/4$. The local elliptic expansion at
$w=0$ gives $A=(w/\pi)(\log16-2\log w)+O(w^3|\log w|)$,
$C=w+O(w^3)$, and $D=-w^2/4+O(w^4)$. Thus $A,C$ are independent,
and $B=\lambda A+\kappa C+D$ for real constants. The expansion follows
from $F(t)=2K(\sqrt t)/\pi$, where $K$ uses the modulus convention.
[DLMF (19.12.1) and (19.12.3)](https://dlmf.nist.gov/19.12)

Use the integrating factor $p(w)=(1-w^2)/w$. The derivative of
$W=p(B'C-BC')$ is $-C/(4w)=-F(w^2)/4$, directly from $L$.
At $w=1$, $B=O(1-w)$ while $C=O(|\log(1-w)|)$ and
$C'=O(1/(1-w))$, so $W(1)=0$ by a one-sided limit. The expansions
at zero give $W(0)=-2\lambda/\pi$. Hence
$$
 \lambda=-\tfrac{\pi}{8}\int_0^1F(w^2)\,dw=-G/2.
$$
Indeed, Tonelli and the integral for $K$ give
$\int_0^1K(w)\,dw=\int_0^{\pi/2}\theta/\sin\theta\,d\theta
=-2\int_0^{\pi/4}\log\tan u\,du=2G$.
The integration by parts uses $(\log\tan(\theta/2))'=1/\sin\theta$;
the last equality follows by setting $t=\tan u$ and integrating the
finite geometric expansion for $1/(1+t^2)$ against $-\log t$.

To get $\kappa$, the coefficients of $F(t)$ are
$c_j=\binom{2j}{j}^2/16^j\sim1/(\pi j)$. Those of the
${}_3F_2$ in $D$ are
$$
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}{j}}\right)^2
 \sim\frac{\pi}{4j}.
$$
These follow from the defining hypergeometric series and Stirling's
formula. The quotient of their series tends to the quotient of the
coefficient asymptotics as $t\to1^-$: discard any fixed head and
bound the positive divergent tails termwise. Therefore $D/C\to
-\pi^2/16$ at $w=1$; both $A$ and $B$ are bounded there.
This determines $\kappa=\pi^2/16$ and proves
$$
 \boxed{D=B+\tfrac G2 A-\tfrac{\pi^2}{16}C.}
$$
The sign of $G A/2$ differs from the printed (5.10), under exactly
the normalizations above. This comparison was checked in the versioned
[PDF, p. 17](https://arxiv.org/pdf/2510.04156v1) and in the HTML.
We do not use (5.10) as a premise.

## 2. The original logarithmic asymptotic

Let $[x^n]B=B_n,\ [x^n]A=A_n$. The pair called $a_n,b_n$ in
Calegari's 2013 note is $B_n,-A_n/2$ for $n\ge1$. Their first two
pairs and the recurrence for $n\ge3$ agree by substitution in the ODE.
For these coefficients we obtain
$$
 -\frac{2B_n}{A_n}
 =G-\frac{\pi^3/8}{\log n+\log64+\gamma-2}
    +O\!\left(\frac1{n\log n}\right).
$$
Here $\gamma$ is Euler's constant. Thus the two numerical constants
in the denominator form proposed in the note are $8/\pi^3$ and
$8(\log64+\gamma-2)/\pi^3$.
[Original question and numerical asymptotic](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/)

For the proof set $z=-16x,\ \delta=1-z,\ H=B+GA/2$. At $z=1$,
$A=\sqrt\delta\,(\log16-\log\delta)/\pi+
O(\delta^{3/2}(1+|\log\delta|))$ on a slit, while
$H=D(\delta)+\kappa\sqrt\delta(1+O(\delta))$, where here $D(\delta)$
denotes the analytic series in $w^2=\delta$ defined above. The principal
terms $g_n(\alpha)=[z^n]\,(1-z)^\alpha=
\Gamma(n-\alpha)/(\Gamma(-\alpha)\Gamma(n+1))$ and their derivatives
give the two leading coefficients. Specifically
$g_n'(1/2)/g_n(1/2)=\psi(-1/2)-\psi(n-1/2)$, with
$\psi(-1/2)=2-\gamma-2\log2$ and
$\psi(n-1/2)=\log n+O(1/n)$. The local terms analytic in $\delta$
give no leading contribution. After division by $g_n(1/2)$ the next
terms are $O((\log n)/n)$ for $A$ and $O(1/n)$ for $H$.
These estimates follow termwise to the indicated orders by singularity
analysis: the ODE has no other singularity on the circle, the designated
germs extend to a larger slit disc, and the local convergent expansions
permit subtraction to any higher order. The common conversion factor
$(-16)^n$ cancels in the quotient. [Flajolet and Odlyzko, Theorem 2 and Corollary 4](https://www2.math.upenn.edu/~pemantle/2009-SS/flajolet-odlyzko.pdf)

## 3. A quadratic change with exponential convergence

Now set $s=1-w$, $x=(s^2-2s)/16$ and use lower case
$a_n=[s^n]A,\ b_n=[s^n]B$. Define $r_n=-2b_n/a_n$ for $n\ge1$.
Every $a_n$ is nonzero by the [dyadic calculation](dyadic.md).
For every complex $\alpha$, the radius of
$H_\alpha=B+\alpha A/2$ in $s$ is precisely 2 if
$\alpha=G$, and precisely 1 otherwise. Moreover
$$
 a_n\sim-\frac2{\pi n^2},\qquad
 h_n:=[s^n]H_G\sim-\frac{\pi}{8n}\,2^{-n},\qquad
 r_n-G\sim-\frac{\pi^2}{8}\,n\,2^{-n}.
$$
Indeed $H_G(w)=D(w^2)+\kappa wF(w^2)$ extends across $w=0$ and
$H_G(-w)=H_G(w)-2\kappa wF(w^2)$ there and along $0<w<1$.
Its first reflected singularity is at $s=2$, with logarithmic term
$(2\kappa/\pi)\log(1-s/2)$. This follows from the elliptic expansion
at $w=1$ and regularity of $H_G(w)$ there. The other finite ODE
singularities are $s=0,1$. Both are removable on this branch:
monodromy on the punctured disc is generated by the two corresponding
based small loops, which fix the germ by the continuations just given.
The same argument gives a larger disc slit at 2. In contrast
$A$ has first logarithmic term $-2(1-s)\log(1-s)/\pi$
at $s=1$. It too admits a slit continuation locally beyond its first
circle. Transfer now uses $[z^n]\log(1-z)=-1/n$ and
$[z^n]\,(1-z)\log(1-z)=1/(n(n-1))$ for $n\ge2$. The next
terms have strictly higher order, by the same convergent local
expansions as above. Finally $H_\alpha=H_G+(\alpha-G)A/2$
gives both radius assertions, and $r_n-G=-2h_n/a_n$.
