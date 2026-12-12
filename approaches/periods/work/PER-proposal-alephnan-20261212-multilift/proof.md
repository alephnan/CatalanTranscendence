# Six arctangent integrals with a common denominator

## 1. Rate check and statements

Put $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$.
For M2 one needs irrationality of $G-\kappa\pi^2$ for every
$\kappa\in\mathbb Q$. A nonzero integer linear form in $1$ and
that value tending to zero along any unbounded sequence suffices,
since under rationality a single fixed denominator clears it.

For $N\ge1$ take $n=10N$, $b=N$, $d=n+2b=12N$ and set
$$
 S(y)=y(1-y),\qquad
 P(y)=\frac1{n!}\left(\frac{d}{dy}\right)^n S(y)^{n+b},\qquad
 f(y)=\frac{\pi+4\arctan y}{1+y^2}.
$$
For $0\le j\le5$ take
$$
 \mathcal L_j=\int_0^1 y^j P(y) f(y)\,dy
      =u_j\cdot(G,\pi^2,\pi,\log2,1)^{\mathsf T},\qquad
       u_j\in\mathbb Q^5.                                      \tag{1}
$$
Here $u_j$ are the **formal** coefficients given by the reduction
in §2. We treat all five slots as independent during arithmetic
operations. There is no assumption of independence of the five
real numbers.

**Theorem 1 (proved here).** Form the matrix $U$ of the six rows
$u_j$. There is an explicit positive rational $D_N$ in §3 such
that $D_N U$ has integer entries. Simultaneously for all six rows,
$$
 \begin{split}
 \limsup_{N\to\infty}d^{-1}\log D_N &<1.269,\\
 \liminf_{N\to\infty}-d^{-1}\log\max_j|\mathcal L_j| &>1.386,\\
 \limsup_{N\to\infty} d^{-1}\log\|D_N U\|_{\max}&<2.912 .
 \end{split}                                                     \tag{2}
$$
The first two columns have rank two already on the first two
rows, and $U$ has rank five for every $N$. In particular at least
one real value in (1) is nonzero for each $N$. We use one common
scalar for all six rows. Further common integer
content can be removed without changing either rank.

The decay of the cleared forms beats $e^{-.117 d}$. They still
involve two unwanted logarithmic terms, $\pi$ and $\log 2$.
The following rank and size conclusion measures the freedom to
eliminate them. Its proof is in [the rank calculation](rank.md).

**Theorem 2 (proved here).** Let $c\in\mathbb Z^6$ and denote the
coordinates of $c^{\mathsf T}U$ by $g,h,p,l,r$ in that order.
For all sufficiently large $N$, every nonzero $c$ with
$g=h=p=l=0$ satisfies
$$
               \log\|c\|_\infty > .353 d .                         \tag{3}
$$
In particular, fix any rational $\kappa$ and impose
$$
                p=l=h+\kappa g=0,\qquad
                0<\|c\|_\infty\le e^{.117 d}.                      \tag{4}
$$
Any such vector has $g\ne0$, and all such vectors at the same
$N$ lie on at most one rational line. These assertions hold for
all sufficiently large $N$, uniformly in $\kappa$.

**Decision.** Equation (4) is a rank-three rational system before
the height restriction, by Theorem 1. If it has solutions with
changing rational quotients $-r/g$ at unbounded $N$ for a fixed
$\kappa$, then $G-\kappa\pi^2$ is irrational. Indeed the integer
forms
$$
                D_N\big(g(G-\kappa\pi^2)+r\big)
$$
tend to zero by (2) with strict slack. Under rationality they
would eventually vanish, forcing $-r/g$ to be one fixed number.
Equivalently it would suffice to prove nonvanishing of the real
forms at unbounded indices satisfying (4). Neither existence of
these short vectors nor this nonvanishing is proved. The distinction
between a nonzero coefficient and a nonzero value is essential.

For comparison, imposing the three equations by four-column
minors of the cleared matrix gives a nonzero integer vector of
size at most $\exp((3\cdot2.912+o(1))d)$ for fixed $\kappa$.
Indeed clear the fixed denominator of $\kappa$, select three
independent columns of the constraint matrix and add a fourth.
The three other free positions can be treated one at a time,
giving a basis over $\mathbb Q$. This estimate leaves a large
gap to the threshold in (4). In particular obtaining two
independent vectors there at the same index is ruled out.
No irrationality or degree exclusion is claimed. Rung **none**.

[Theorem 3](shifts.md) allows $0\le j\le J$ with
$5\le J\le d/100$. Modulo specified polynomial relations the
same conclusions about short combinations hold with $.102$ in
place of $.117$. The three further controls are in
[the replay notes](checks.md).

**Three controls.** The [replay](replay.py) forms the exact
rational matrix before clearing, divides the full cleared matrix
by its common gcd and checks the ranks and the Wronskian. It
reports the primitive log multiplier, raw decay
$-\log\max_j|\mathcal L_j|$, their difference, and primitive log
height, each divided by $d$. The logarithm of the multiplier
is taken after removing content. The table rounds the certified
intervals in [the replay notes](checks.md). The proof of (2)
below is independent of the finite controls.

| $N$ | $d$ | Multiplier | Raw decay | Net decay | Height |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 96 | 1.130755 | 1.389774 | .259018 | 2.529002 |
| 16 | 192 | 1.216583 | 1.389080 | .172498 | 2.618234 |
| 32 | 384 | 1.260600 | 1.388442 | .127841 | 2.665234 |

## 2. Reduction of the integrals

The arctangent branch is the real one on $[0,1]$. Directly,
$$
       \int_0^1 f(y)\,dy=\frac{3\pi^2}{8},\qquad
       \int_0^1 y f(y)\,dy=2G.                                  \tag{5}
$$
Use $y=\tan\theta$ in both. For the second, integration by parts
gives $2\pi\log\sqrt2+4\int_0^{\pi/4}\log\cos\theta\,d\theta$.
For completeness, substituting $t=\tan\theta$ gives
$\int_0^{\pi/4}\log\tan\theta\,d\theta=-G$, by integrating
$\log t/(1+t^2)$ termwise with absolutely summable integral norms.
Also $\int_0^{\pi/2}\log\sin\theta\,d\theta=-(\pi/2)\log2$
by reflection and the double-angle identity. Applying the latter
identity on $[0,\pi/4]$ to the sum of the logs of sine and cosine
gives $\int_0^{\pi/4}\log\cos\theta\,d\theta=G/2-(\pi/4)\log2$.
This proves (5).

For any rational polynomial $M$ put $A+iB=M(i)$, $A,B\in\mathbb Q$,
and take $V(0)=0$ with
$$
 V'=\frac{M-A-By}{1+y^2},\qquad C+iE=V(i),\qquad C,E\in\mathbb Q.
$$
The exact coefficient rule in (1), with $M=y^jP$, is
$$
       \int_0^1 M f
        =2BG+\tfrac38 A\pi^2+(2V(1)-C)\pi-2E\log2
                   -4\int_0^1\frac{V-C-Ey}{1+y^2}\,dy.           \tag{6}
$$
This follows by parts using (5). The final integrand is a
polynomial. In particular the two leading columns retain the
direction of the Gaussian integer $M(i)$. Multiplication by $y$
rotates this direction by a right angle.

## 3. Clearing and removing common factors

Write $d_s=\operatorname{lcm}(1,\ldots,s)$ with $d_0=1$.
If $M\in\mathbb Z[y]$ has degree at most $m$, the five coefficients
in (6) are cleared by
$$
                       8 d_m d_{\lfloor m/2\rfloor}.               \tag{7}
$$
The polynomial divisions by $1+y^2$ preserve integer coefficients.
Each integration in $V$ contributes a denominator $j\le m-1$ on
a monomial $y^j$. In the final integral, the terms this monomial
supplies have denominators $j k$ with $1\le k<j$. Indeed the
remainder subtraction and division have degree at most $j-2$
when applied to that term alone. For any prime the two different
indices cannot both be multiples of a prime power exceeding $m/2$.
The product divides $d_m d_{\lfloor m/2\rfloor}$, by comparing
the larger and smaller valuations separately.

Use the expansion
$$
 P(y)=\sum_{j=0}^{n+b}(-1)^j
             \binom{n+b}j\binom{n+b+j}n y^{b+j}.                \tag{8}
$$
Let $B_N$ be the product of the primes $p$ with $x=N/p$ in
the following disjoint intervals, using left-closed and right-open
endpoints,
$$
 t+\frac a{11}\ \le\ x\ <\
 t+\min\left(\frac a{10},\frac{a+1}{12}\right),
       \qquad 0\le t<16,\quad 1\le a\le10,\quad t,a\in\mathbb Z.   \tag{9}
$$
Then $B_N$ divides every coefficient in (8). In fact (9) gives
$\{n/p\}+\{b/p\}\ge1$ and
$\{n/p\}+2\{b/p\}<2$, where braces denote fractional parts.
For the first binomial in (8) to be a unit at $p$ requires
$\{j/p\}\le\{(n+b)/p\}$. This follows by counting factors of $p$
in the factorials at the first power alone, since the higher-power
contributions are nonnegative. Hence
$\{b/p\}+\{j/p\}<1$ and
$\{n/p\}+\{(b+j)/p\}\ge1$. The second binomial is then divisible
by $p$.

Thus a common positive multiplier is
$$
              D_N=\frac{8d_{d+5}d_{\lfloor(d+5)/2\rfloor}}{B_N}.   \tag{10}
$$
By the prime number theorem $\sum_{p\le s}\log p=s+o(s)$.
See [Selberg, (1.1)–(1.2)][pnt], **source statement checked**.
Thus $\log d_s=s+o(s)$ since higher prime powers contribute
at most $O(\sqrt s\,\log^2 s)$.
Applying the latter estimate to the fixed finite list (9) gives
$$
 \lim_{N\to\infty}\frac{\log B_N}{N}
    =\sum_{t=0}^{15}\sum_{a=1}^{10}
       \left(\frac1{t+a/11}-
       \frac1{t+\min(a/10,(a+1)/12)}\right)>2.772 .
$$
The last comparison uses rational arithmetic. This gives the first
bound of (2), since $1.5-2.772/12=1.269$.

For the height, by (8)
$$
 \|P\|_1=[X^n]\big((1+X)(2+X)\big)^{n+b}\le 6^{11N}.
$$
Each monomial in (6) supplies a polynomial number of rational terms
of bounded absolute value by the explicit geometric divisions.
The raw height is thus at most $6^{11N}$ times a polynomial in $N$.
Now $1.269+(11/12)\log6<2.912$, giving the last inequality of (2).

## 4. Decay by a contour through the two half-planes

Write
$$
                  I(z)=\int_0^1\frac{P(y)}{y-z}\,dy.
$$
For $z$ off $[0,1]$, $n$ integrations by parts have no endpoint
terms and give
$$
           I(z)=\int_0^1\frac{S(y)^{n+b}}{(y-z)^{n+1}}\,dy.        \tag{11}
$$
Use $q=\sqrt{1-1/z}$ with positive real part. Deform the segment
by taking $y=r/(q+r)$, $0\le r<\infty$. This path joins 0 and 1
and avoids $z$ since $y-z=-zq(1+qr)/(q+r)$. It lies in the
half-plane opposite to $z$ for nonreal $z$, so the deformation
is valid. For real $z$ outside the segment the same parametrization
runs on the segment.

The two required bounds along this path are
$$
 \left|\frac{S(y)}{y-z}\right|
     \le\frac1{|z|\,|1+q|^2},\qquad
 |S(y)|\le\frac1{2+2\cos(\arg q)} .
$$
Indeed the reciprocal of the first modulus is
$|zq|\,|r+r^{-1}+q+q^{-1}|$, minimized at $r=1$ because
$\Re(q+q^{-1})>0$. The second follows from
$r/|q|+|q|/r\ge2$. On each compact subset of the complement of
the segment the integral of $|dy|/|y-z|$ is bounded uniformly
by the parametrization. Thus (11) has the bound
$$
 |I(z)|\le C_{\rm compact}
          \big(|z|\,|1+q|^2\big)^{-n}
          \big(2+2\cos(\arg q)\big)^{-b}.                         \tag{12}
$$

Take the branch of $f$ on the plane cut along
$i[1,\infty)$ and $-i[1,\infty)$. At $z=\pm i v$, $v\ge1$,
we have $|\arg q|\le\pi/8$ and
$$
 |z|\,|1+q|^2
   =v+\sqrt{v^2+1}+\sqrt{2v(v+\sqrt{v^2+1})}
   \ \ge\ \rho:=1+\sqrt2+\sqrt{2+2\sqrt2}.
$$
These bounds hold with arbitrarily small losses on the boundary
of a large disk from which narrow closed neighborhoods of the
two cuts have been excised. In detail, first choose the outer
circle so large that both estimates hold there, using $q\to1$.
The relevant parts of the cuts are now compact. Continuity of
the two bases in (12) then allows any fixed small losses by
taking sufficiently narrow neighborhoods, disjoint from $[0,1]$.
Fix this contour before taking $N\to\infty$. Cauchy's formula and
interchanging integrals bound (1) by the maximum of $|I(z)|$ on
it times a fixed constant, since $z^j f(z)$ is bounded there for
all six shifts. Finally let the losses decrease to zero. We obtain
$$
 \liminf_{N\to\infty}\frac{-\log\max_j|\mathcal L_j|}{d}
   \ge \frac{10\log\rho+\log(2+2\cos(\pi/8))}{12}
   >1.386 .                                                       \tag{13}
$$
This proves the decay claim in (2).

For scale, using $b=0$, $d=n$ omits the coefficient saving in (9)
and gives clearing rate $1.5$ from (7) and decay at least
$\log\rho>1.528$. The simultaneous endpoint zeroes in (8)
provide additional arithmetic slack for the elimination problem.
The next step of the proof is [the rank and height calculation](rank.md).

[pnt]: https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2
