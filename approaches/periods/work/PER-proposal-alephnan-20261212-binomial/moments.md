# Positive moments on two arcs

[Rate check and statements](proof.md) · [Classification](companions.md) · [Determinant proof](spectrum.md)

## The logarithmic density

Let $\chi=\chi_{-4}$, equal to zero on the even integers and
$(-1)^{(j-1)/2}$ at odd $j$. Put $G=\sum_{j\ge1}\chi(j)/j^2$.
On $0<t<\pi$ define
$$
 \begin{aligned}
 I&=[\pi/4,\pi/2]\ \cup\ [3\pi/4,\pi],\\
 s_j(t)&=\operatorname{sgn}\cos jt,\qquad e=(s_1-s_2)/2,\\
 L(t)&=3\log(2\sin^2 t)-\log(2\cos^2 t),\qquad
 \rho(t)=e(t)L(t)/8 .
 \end{aligned}                                                       \tag{1}
$$
Values at the finitely many endpoints never matter. The weight is
integrable and strictly positive in the two interiors. Indeed $e$
is $1,-1$ there and zero off $I$. The sign of $L$ agrees on each
interval since $L(\pi/4)=0$ and $L'=6\cot t+2\tan t$.

Use $[f]_n=\int_0^\pi f(t)\cos(nt)\,dt$. Direct integration on the
intervals of constant sign gives $[s_1]_j=2\chi(j)/j$ for $j>0$.
The integral $[s_2]_j$ vanishes for odd $j$ by reflection and equals
$[s_1]_{j/2}$ at even indices by substitution. Hence $D_0=[e]_0=0$
and for $j>0$
$$
       D_j=[e]_j=\frac{\chi(j)-2\mathbf1_{2\mid j}\chi(j/2)}{j},
$$
where the second term in the numerator is used only for even $j$.

Reflection cancels $s_1$ against $L$. The Fourier coefficient of
$\cos(2jt)$ in $L$ for $j\ge1$ is $(-6+2(-1)^j)/j$. Indeed
use $\log|1\pm r e^{2it}|$ for $0<r<1$ and let $r$ increase to
one. For $r\ge1/2$ the squared moduli are bounded above by four
and below by $2\cos^2 t$ or $2\sin^2 t$, giving integrable log
bounds. Integration against $s_2$ gives an absolutely summable
series. Its constant term makes no contribution. Thus
$$
                 [\rho]_0=-[s_2L]_0/16=G.
$$

For $m_j=[\rho]_j$ at **every** $j\ge1$ we get
$$
 j m_j=-D_j/2-
 \sum_{\substack{1\le k<j\\2\mid(j-k)}}
              \frac{3-(-1)^{(j-k)/2}}{2}D_k .                         \tag{2}
$$
To check this, $\rho'\sin(2t)=e(1+\tfrac12\cos(2t))$ on each
interval. Integrate against $\cos(nt)$ by parts. Boundary terms
vanish since $L$ vanishes at the two outer jumps and sine kills
the logarithmic divergences. For $n\ge0$ this gives
$$
 (n+2)m_{n+2}-(n-2)m_{|n-2|}
             =-2D_n-(D_{n+2}+D_{|n-2|})/2 .
$$
At $n=2$ the coefficient of $m_0$ is zero. Substituting $z=\sin t$
on the two arcs gives
$$
 m_1=\tfrac18\int_0^1
          (3\log(2z^2)-\log(2(1-z^2)))\,dz=-\tfrac12 .
$$
These identities give $m_2=1/4$, $m_3=-11/18$, $m_4=1/2$.
Equation (2) has these four seeds and satisfies the recurrence by
cancelling common summands. In particular all nonconstant cosine
moments are rational.

## Two continuous corrections

Use $B_a(t)=\max(0,t-a\pi)$ and put
$$
 \begin{aligned}
 H&=B_{1/4}-\tfrac32 B_{1/3}+\tfrac12 B_{1/2}+B_{3/4},\\
 K&=-\tfrac35 B_{1/3}+B_{2/5}-\tfrac25 B_{1/2}+B_{4/5},\\
 J&=4H-5K,\qquad S=\mathbf1_I\sin t .
 \end{aligned}                                                       \tag{3}
$$
Both $H,K$ vanish on the complement of $I$ by substitution.
Direct integration gives
$$
 [B_a]_0=\pi^2(1-a)^2/2,\qquad
 [B_a]_n=\frac{(-1)^n-\cos(n a\pi)}{n^2}\quad(n>0).
$$
Consequently $[H]_0=\pi^2/24$, $[K]_0=\pi^2/60$, $[J]_0=\pi^2/12$.
For $n>0$, $n^2[H]_n$ and $n^2[K]_n$ are rational and unchanged
when $n$ is multiplied by any integer coprime to $120$. For the
eighth roots the two cosine terms sum to $2(-1)^{n/4}$ if $4\mid n$
and zero otherwise. For the fifth roots the sum is $2$ if $5\mid n$
and $-1/2$ otherwise. The fourth and sixth roots are immediate.

For $S$, changing variable to $y=2\cos t$ gives Lebesgue measure
divided by two on
$$
                        E=[-2,-\sqrt2]\cup[0,\sqrt2].
$$
Thus $[S]_0=1$. For $n>0$, $2\cos(nt)$ is an integral monic
polynomial of degree $n$ in $y$ by the cosine recurrence. In
particular $[S]_n$ is rational since both conjugate endpoints
are upper limits. Its denominator divides $4D(n+1)$ where
$D(x)=\operatorname{lcm}_{1\le j\le x}j$. At each odd prime $p$,
$$
                         p[S]_{p-1}\equiv1/2\pmod p                   \tag{4}
$$
from the leading monomial, as $(\sqrt2)^p+(-\sqrt2)^p-(-2)^p=2^p$.

Take $b\in\mathbb Q$ and either $\sigma=1$ or $-1$. The weight
$$
            w=\rho-2\sigma H+(12b+\sigma)J+qS                          \tag{5}
$$
has mass $G+b\pi^2+q$. It is positive on both interiors for
$q=32+2|12b+\sigma|$. In fact $H\ge0$ and $0\le J\le2S$.
To see the latter, $J/\pi$ on the first arc takes the values
$0,1/3,2/5,0$ at the successive knots. On the second it takes the
values $0,1/5,0$ and $J\le\pi-t$. Use $\sin t\ge1/\sqrt2$ on
the first arc and $\sin t\ge2(\pi-t)/\pi$ on the second.
Also $2H\le\pi/2$. Up to $\pi-1/16$ on $I$ we have
$32\sin t>\pi/2$, for example by $\sin(1/16)\ge1/16-1/(6\cdot16^3)$.
Closer to $\pi$, $\rho\ge(3/8)\log128>\pi/2$. This proves positivity.
Smaller $q$ are allowed when positivity is checked.

## Prime powers

More generally fix rational $r,s,q$, and set
$w=\rho+rH+sK+qS$. For $\epsilon=\pm1$ put
$$
 v_{\epsilon,j}=\epsilon m_j+r[H]_j+s[K]_j\quad(j>0),
 \qquad v_{\epsilon,0}=0 .
$$
Fix $p>5$ outside the denominators of $r,s,q$, $h\ge1$ and
$1\le j<p$. Then
$$
        p^{2h}[w]_{j p^h}\equiv v_{\chi(p)^h,j}\pmod p.                 \tag{6}
$$
Through degree $(p-1)p^h$ all positive-index moments cost at most
$2h$ powers, and strictly fewer at indices not divisible by $p^h$.
Indeed $D_{l p^h}=\chi(p)^h D_l/p^h$. In (2) only the terms
divisible in index by $p^h$ survive after scaling the right side
by $p^h$, and the parity weights are unchanged. The cosine formulas
in (3) treat the other two terms. The $S$ term costs at most $h$.
For all primes at all indices through $N$ a fixed multiple of
$D(N+1)^2$ clears all the nonconstant moments.

Write $k_\epsilon$ for the first positive $j$ with
$v_{\epsilon,j}\ne0$. The [classification](companions.md) shows
$k_\epsilon\le3$. Outside finitely many primes depending only on
the fixed parameters, the first occurrence of denominator cost
$2h$ is exactly $k_{\chi(p)^h}p^h$, for every $h\ge1$. The first
cost at least one occurs between $p-1$ and $p+2$. For $q\ne0$ use
(4). When $q=0$, the term $D_p$ alone at index $p+2$ in (2)
gives $p[w]_{p+2}\equiv-\chi(p)\pmod p$. Earlier costs are allowed
within the stated range.

Let $\mathcal D_N$ be the least common multiple of the reduced
denominators of $[w]_1,\ldots,[w]_N$. Splitting the primes above
$\sqrt{N+1}$ by class and using the [prime number theorem](scope.md)
gives
$$
        \frac{\log\mathcal D_N}{N}
            \longrightarrow 1+\frac1{2k_+}+\frac1{2k_-}.             \tag{7}
$$
Indeed the first cost uses the whole prime range up to a bounded
endpoint change, and the second uses the two ranges just computed.
Smaller primes cost $O(\sqrt N\log N)$ in all, by the multiplier.
The finitely many excluded primes contribute $O(\log N)$.
