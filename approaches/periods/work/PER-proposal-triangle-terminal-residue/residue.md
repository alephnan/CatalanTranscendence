# The terminal residue of the triangle moments

For the triangle period $G=L(2,\chi_{-4})$ in
[PR #12](https://github.com/alephnan/CatalanTranscendence/pull/12), write
$L_m(X)=a_m+b_mX$ and $u_m=a_m/b_m$ over $\mathbb Q$. Thus
$b_m=4^{-m}\binom{2m}{m}$ and $u_0=0$. We use only the recurrence in
[PR #27, equation (2)](../PER-proposal-alephnan-20261124-triangle-linear-shifts/proof.md):
$$
 d_\ell:=u_\ell-u_{\ell+1}
 =\frac{16^\ell(2\ell)!(\ell!)^2(6\ell+5)}{(4\ell+3)!}.
 \tag{1}
$$
The prime-local ring is $\mathbb Z_{(p)}$; a reduction modulo $p$ always
refers to an element of this ring.

**Proposition.** For every prime $p\ge7$, put $N=(p-1)/2$ and
$\epsilon=(-1)^N=\chi_{-4}(p)$. Then
$$
 \begin{aligned}
  p^2u_m &\in \mathbb Z_{(p)} &&(0\le m<3p/2),\\
  p^2u_m &\equiv-\epsilon \pmod p
       &&(N+1\le m\le\lfloor3p/4\rfloor),\\
  p^2u_p &\equiv -5\epsilon/6\pmod p. &&
 \end{aligned}                                            \tag{2}
$$
The first two statements are the integrality and plateau from PR #27,
recalled for the proof. The third settles its §4 open question.

## 1. Isolate and reflect the double poles

In (1), for $0\le\ell\le m-1$ and $m<3p/2$, the factorial
arguments are $<6p<p^2$. The contribution from the factorials to
$v_p(d_\ell)$ is therefore
$$
 \left\lfloor \frac{2\ell}{p}\right\rfloor+
 2\left\lfloor \frac{\ell}{p}\right\rfloor-
 \left\lfloor\frac{4\ell+3}{p}\right\rfloor.
$$
For $\ell<N$ the denominator has at most one factor of $p$; at
$\ell=N$ it has exactly two. For $N+1\le\ell<\lfloor3p/4\rfloor$
the denominator has at most two and the numerator has one.
For $\lfloor3p/4\rfloor\le\ell\le p-1$ the denominator has three
and the numerator one. For $\ell\ge p$ in the required range
the numerator has at least four, and the denominator at most five.
The factor $6\ell+5$ can only increase the valuation. Consequently
all increments lie in $p^{-2}\mathbb Z_{(p)}$ and, before $\ell=p$,
the only possible nonzero contributions to $p^2d_\ell\bmod p$ are
at $\ell=N$ and in the interval $\lfloor3p/4\rfloor\le\ell<p$.

At $\ell=N$, Wilson's theorem gives $(N!)^2\equiv-\epsilon$ and
$(p-1)!\equiv-1$. In addition $16^N\equiv1$, $6N+5\equiv2$, and
$(2p+1)!/p^2\equiv2$ after separating out $p,2p$. Thus $p^2d_N\equiv\epsilon$
and $p^2u_m\equiv-\epsilon$ throughout the plateau.

For the upper interval set $j=p-1-\ell$, so
$0\le j\le\lfloor p/4\rfloor$. The elementary factorial rule
$$
 (ap+b)!/p^a\equiv(-1)^a a!b!\pmod p
 \qquad(0\le a,b<p)
$$
follows by separating the multiples of $p$ and using Wilson on the full
blocks. The related reflection $(p-1-v)!\equiv(-1)^{v+1}/v!$ is
obtained by peeling $v$ factors off $(p-1)!$. Applying them here,
$(2\ell)!/p\equiv-1/(2j+1)!$ and
$(4\ell+3)!/p^3\equiv6/(4j)!$. In addition,
$(\ell!)^2\equiv1/(j!)^2$, $16^\ell\equiv16^{-j}$, and
$6\ell+5\equiv-(6j+1)$. The contribution of the upper interval is
$S/6$, with
$$
 S=\sum_{j=0}^{\lfloor p/4\rfloor}
       \frac{(6j+1)(4j)!}{16^j(2j+1)!(j!)^2}\quad\text{in }\mathbb F_p.
 \tag{3}
$$
All inverted factorials have arguments $<p$. Since $u_p=-\sum_{\ell<p}d_\ell$,
it remains to prove $S=-\epsilon$.

## 2. Represent the sum by one coefficient

Use an indeterminate $t$, set $c=t+t^{-1}$,
$Q=1+t+t^2$, and write $\operatorname{CT}_t$ for the constant
coefficient in $t$. The coefficient of $x^{2j}$ in the polynomial
$\operatorname{CT}_t(1+xc)^N$ equals
$$
 \binom{N}{2j}\binom{2j}{j}
 \equiv \frac{(4j)!}{16^j(2j)!(j!)^2}.
$$
Indeed $N\equiv-1/2$ and $2j\le N<p$. Odd coefficients vanish.
The factor $(6j+1)/(2j+1)=3-2/(2j+1)$ can be supplied by
three times evaluation at $x=1$ minus twice formal integration
from $x=0$ to $x=1$. This is well-defined since $N+1<p$. As
$N+1\equiv1/2$, it follows that
$$
 S=\operatorname{CT}_t\!\left(3(1+c)^N
             -4\frac{(1+c)^{N+1}-1}{c}\right).
$$
The quotient in this expression is a Laurent polynomial.
Rewrite the expression as $-(1+c)^N(1+4/c)+4/c$ and expand
$1/c=t/(1+t^2)$ at $t=0$. The last term has zero constant
coefficient. With $R=1+4t/(1+t^2)$, this gives
$$
 S=-[t^N]Q^N R=-[t^N]\frac{R}{\sqrt Q}.
 \tag{4}
$$
For the second equality choose the unique power series $\sqrt Q$
with constant term one. In characteristic $p$,
$Q^N\sqrt Q=(\sqrt Q)^p=1+O(t^p)$ and $N<p$.

## 3. Evaluate the coefficient by a logarithmic derivative

Choose $i$ with $i^2=-1$ in $\mathbb F_p$ or its quadratic extension.
Write $F=tQ$, $y^2=F$, $L_i=1+(1+i)t$, and consider
$$
 f_i=\left(\frac{y-L_i}{y+L_i}\right)^4
     \left(\frac{y+it}{y-it}\right)^2.
$$
Here $d\log f$ means $df/f$, not a choice of logarithm. For a linear
polynomial $L$,
$$
 d\log\frac{y-L}{y+L}
  =\frac{L F'-2L'F}{F-L^2}\frac{dt}{y}.
$$
For $L=L_i$ the denominator is $(t+1)(t-i)^2$; the coefficient
after cancellation is $(1+i)+2i/(t-i)-i/(t+1)$. For $L=-it$ the
denominator is $t(t+1)^2$ and the coefficient is
$-i+2i/(t+1)$. Taking four and two copies, respectively, gives
$d\log f_i=(4+2i+8i/(t-i))\,dt/y$. Subtracting the expression with
$i$ replaced by $-i$,
$$
 d\log(f_i/f_{-i})=4i R(t)\,\frac{dt}{y}.
$$
Now put $t=z^2$, $y=z\sqrt{Q(z^2)}$. The ratio $f_i/f_{-i}$ is a unit
power series in $z$: the first pair of basic factors starts at $-1$;
the second pair starts at $1$ after common factors $z$ are canceled.
Thus its logarithmic derivative is $H(z)\,dz$, where
$H(z)=8i R(z^2)/\sqrt{Q(z^2)}$.

In characteristic $p$, the logarithmic derivative of **any** unit
series satisfies $[z^{p-1}]H=H(0)^p$. To see this, match the unit
series through degree $p$ with a constant times
$\prod_{j=1}^p(1-v_j z^j)$, selecting $v_j$ in increasing order.
That agreement suffices for the logarithmic derivatives through
degree $p-1$. At degree $p-1$ only factors with $j\mid p$ could
contribute, since their logarithmic derivatives contain only
degrees $j\ell-1$. The derivative for $j=p$ vanishes; the $j=1$
contribution is $-v_1^p=(-v_1)^p$ and its constant term is $-v_1$.
This proves the property without any algebraic-geometry input.

Apply the property to $H$. Because $p-1=2N$ and $H(0)=8i\ne0$,
$$
 [t^N]\frac{R(t)}{\sqrt{Q(t)}}=(8i)^{p-1}=\epsilon .
$$
In the last step, $i^p=\epsilon i$ and $8^p=8$. Equation (4) now gives
$S=-\epsilon$ and the terminal value in (2) is
$-(\epsilon-\epsilon/6)=-5\epsilon/6$. Both residues in (2) are nonzero
for every $p\ge7$.
