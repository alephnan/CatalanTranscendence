# Transcendental torsion specializations and an independent pair of real Catalan-germ values

For each even weight $2s\ge2$, put
$$
f_{2s}(u)=\sum_{m\ge0}\frac{(-u/(2-u))^m}{(2m+1)^{2s}},
\qquad f=f_2,\qquad f(1)=G.
$$
The series converges absolutely when $|u/(2-u)|\le1$. We obtain individual transcendental values at an infinite family of algebraic arguments converging to $1$. At two real arguments in $\mathbb Q(\sqrt5)$, the ratio of the actual weight-two values is transcendental.

## Torsion arguments

Take a root of unity $z\ne\pm1$ and write $z=e^{2\pi i a/N}$ with $-N/2<a<N/2$, $a\ne0$ and $\gcd(a,N)=1$. Set
$$
u=\frac{2z}{1+z},\qquad
q=i e^{\pi i a/N},\qquad
\theta=\frac{\pi}{2}+\frac{\pi a}{N}.
$$
Then $f(u)$ is transcendental. More precisely,
$$
\operatorname{Re}(qf(u))=-\frac{a}{4N}\pi^2,\qquad
\pi^2=-\frac{2N}{a}\big(qf(u)+\bar q f(\bar u)\big).
\tag{1}
$$
Thus the two conjugate values span $\pi^2$ over $\overline{\mathbb Q}$. For example, $N=3$, $a=1$ give $u=1+i\sqrt3$, $q=(-\sqrt3+i)/2$ and
$$
\sqrt3\,\operatorname{Re}f(1+i\sqrt3)+\operatorname{Im}f(1+i\sqrt3)=\frac{\pi^2}{6}.
$$

Indeed, $q^2=-z$ and $z=u/(2-u)$, so the absolutely convergent series gives
$$
qf_{2s}(u)=\sum_{n\ge1,\ n\ {\rm odd}}\frac{q^n}{n^{2s}}.
$$
Let $C_s(\theta)$ be the real part of the right side. The classical Fourier series of $B_2(x)=x^2-x+1/6$ gives $\sum_{n\ge1}\cos(2\pi nx)/n^2=\pi^2 B_2(x)$ on $[0,1]$. Subtracting the even terms at $x=\theta/(2\pi)$ yields $C_1(\theta)=\pi^2/8-\pi\theta/4$ for $0\le\theta\le\pi$. Since $q$ is algebraic, (1) and the transcendence of $\pi$ prove the assertion. The Fourier identity is classical. Its evaluation at these algebraic arguments gives the assertion for the Catalan germ. [NIST DLMF, Eq. 24.8.1](https://dlmf.nist.gov/24.8.E1)

For each odd prime $p$ take $a=1$, $N=p^r$, $r\ge1$. The centered argument $y=u-1=(z-1)/(z+1)$ is an algebraic integer reducing to zero at every prime above $p$. Indeed, $\Phi_{p^r}(-1)=1$ makes $1+z$ a unit, and a $p$-power root of unity reduces to $1$ in characteristic $p$. In the complex embedding, $u=1+i\tan(\pi/p^r)\to1$. Absolute uniform convergence of the series on the closed $z$-disk gives $f(u)\to G$. These centers give infinitely many distinct transcendental values: if they gave finitely many, an infinite subsequence would have a common value, contradicting the identity theorem for the nonconstant germ at $u=1$. For example, its local analyticity follows from the integral $f(u)=\int_0^1(-\log v)/(1+zv^2)\,dv$ around $z=1$.

The unique zero of $C_1$ on $[0,\pi]$ is $\theta=\pi/2$. Here $z=1$, $u=1$ and $qf(u)=iG$. The real-part identity vanishes exactly at the desired Catalan specialization. The other excluded $z$, namely $-1$, corresponds to a pole of the coordinate map $z\mapsto u$.

## All even weights

For the same $z\ne\pm1$, each $f_{2s}(u)$ is transcendental. For every $M\ge1$, the numbers $1,qf_2(u),\ldots,qf_{2M}(u)$ are linearly independent over the real algebraic numbers. Their span $V_M$ over $\overline{\mathbb Q}$ satisfies
$$
\dim_{\overline{\mathbb Q}}V_M\ \ge\ \left\lceil\frac{M+2}{2}\right\rceil.
\tag{2}
$$
In particular, the even-weight values at each fixed one of these centers have infinite linear dimension over $\overline{\mathbb Q}$.

To see the nonvanishing at all weights, write $C_s(\pi x)=\pi^{2s}P_s(x)$ on $0\le x\le1$. We have $P_1(x)=1/8-x/4$. For $s\ge2$ the twice differentiated series converges absolutely and uniformly, and the odd modes vanish at $x=1/2$. Thus
$$
P_s''=-P_{s-1},\qquad P_s'(0)=0,\qquad P_s(1/2)=0.
$$
Induction gives $P_s\in\mathbb Q[x]$. Also $P_s(1-x)=-P_s(x)$ by the odd modes. If $P_{s-1}>0$ on $[0,1/2)$, the derivative of $P_s$ is strictly negative on $(0,1/2]$, so $P_s>0$ on $[0,1/2)$. Hence $P_s$ has its only zero in $[0,1]$ at $1/2$. Taking real parts at rational $x=1/2+a/N$ now gives nonzero rational multiples of $\pi^{2s}$, proving individual transcendence and the assertion over real algebraic coefficients. Finally $V_M+\bar V_M$ contains $1,\pi^2,\ldots,\pi^{2M}$, linearly independent over $\overline{\mathbb Q}$, and $V_M\cap\bar V_M$ contains $1$. The dimension formula gives (2).


## The primitive third-root centers recover the Dirichlet beta values

Let $u_-=1-i\sqrt3$, $u_+=1+i\sqrt3$, $q_-=e^{i\pi/6}$ and $q_+=e^{5i\pi/6}$. Write $\beta(2s)=\sum_{n\ge1,\ n\ {\rm odd}}\chi_4(n)/n^{2s}$ with $\chi_4(n)=(-1)^{(n-1)/2}$. Then
$$
q_- f_{2s}(u_-)=P_s(1/6)\pi^{2s}+i\frac{1+3^{1-2s}}2\,\beta(2s),
\qquad
q_+ f_{2s}(u_+)=-P_s(1/6)\pi^{2s}+i\frac{1+3^{1-2s}}2\,\beta(2s).
\tag{3}
$$
Indeed, on the odd residue classes modulo $12$, $\sin(n\pi/6)=\chi_4(n)/2$ when $3\nmid n$ and $-\chi_4(n)$ when $3\mid n$. The multiples of three contribute $-3^{-2s}\beta(2s)$ to the defining beta series. This gives the imaginary coefficient in (3). Also $q_+=-\bar q_-$, and the defining powers are odd. Consequently
$$
\overline{\mathbb Q}\big(f_{2s}(u_-),f_{2s}(u_+)\big)
=\overline{\mathbb Q}\big(\pi^{2s},\beta(2s)\big).
$$
In particular $q_- f(u_-)=\pi^2/12+(2i/3)G$. The real projection already proves transcendence at each third-root center, even if the arithmetic nature of the imaginary component $G$ is unknown.


## The span on a primitive cyclotomic orbit

More generally fix an odd $N>1$, a primitive $N$th root $\zeta=e^{2\pi i/N}$, $q_a=i\zeta^a$ and $u_a=2\zeta^{2a}/(1+\zeta^{2a})$ for $a\in U_N=(\mathbb Z/N\mathbb Z)^\times$. Write $T(m)=\chi_4(m)m^{1-2s}$ for positive odd $m$. Every individual $f_{2s}(u_a)$ is transcendental by the torsion theorem. Their $\overline{\mathbb Q}$-span also contains $\beta(2s)$ and $\pi^{2s}$. In fact it has the exact description
$$
\operatorname{span}_{\overline{\mathbb Q}}\{f_{2s}(u_a):a\in U_N\}
=\operatorname{span}_{\overline{\mathbb Q}}\{L(2s,\chi_4\chi^*):\chi\in\widehat{U_N}\},
\tag{4}
$$
where $\chi^*$ is the primitive character inducing $\chi$ and $L(k,\psi)=\sum_{m\ge1}\psi(m)/m^k$. The conductor-one character takes the value $1$ on every integer.

In particular, when $N=p^r$,
$$
\sum_{a\in U_N}q_a f_{2s}(u_a)
=iT(p)^{r-1}(T(p)-1)\beta(2s).
\tag{5}
$$
To see (5) directly, sum first over every residue class. Since $i^n=i\chi_4(n)$ for odd $n$, the inner root-of-unity sum selects the multiples of $p^r$ and yields $iT(p)^r\beta(2s)$. Removing the nonunits subtracts the complete sum at level $p^{r-1}$, including level $1$ when $r=1$. The coefficient in (5) is nonzero. In weight two it expresses $G$ as an algebraic linear combination of the transcendental values at *every* such primitive level. The containment of $\pi^{2s}$ follows from the nonzero real-part formula and the pair of indices $a,-a$.

For (4), take any $\chi\in\widehat{U_N}$, set $d=\operatorname{cond}\chi^*$, $h=N/d$ and $Q=\prod_{p\mid N,\,p\nmid d}p$. We have
$$
\sum_{a\in U_N}\overline{\chi(a)}\,q_af_{2s}(u_a)
=i\,\tau(\overline{\chi^*})T(h)
\prod_{p\mid Q}\left(1-\frac{\overline{\chi^*(p)}}{T(p)}\right)
L(2s,\chi_4\chi^*).
\tag{6}
$$
Indeed, in the additive sum $\sum_{a\in U_N}\overline{\chi(a)}e^{2\pi i an/N}$ use $\sum_{e\mid (a,Q)}\mu(e)$ for the coprimality conditions away from $d$. At $a=eb$, the sum over $b\bmod N/e$ splits into lifts modulo $d$. It vanishes unless $h/e\mid n$. With $n=(h/e)m$ it equals $(h/e)\tau(\overline{\chi^*})\chi^*(m)$ before the inclusion–exclusion coefficient $\mu(e)\overline{\chi^*(e)}$. Summation against $i\chi_4(n)/n^{2s}$ therefore gives (6). Here $\tau(\overline{\chi^*})=\sum_{b\bmod d}\overline{\chi^*(b)}e^{2\pi i b/d}$ is nonzero by the primitive Gauss-sum identity, with value $1$ at $d=1$. Each Euler factor in (6) is nonzero since $|T(p)|<1=|\chi^*(p)|$. The character table of $U_N$ is invertible over $\overline{\mathbb Q}$, and multiplication by each $q_a$ preserves the span. This proves (4). [Montgomery and Vaughan, *Multiplicative Number Theory I*, Theorem 9.7](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf)

## Two real quadratic arguments

Set $\varphi=(1+\sqrt5)/2$, $b=\varphi^{-1}$, $c=\varphi^{-3}$ and $L=\log\varphi$. The ratio
$$
\frac{f(1-\sqrt5)}{f(1-\sqrt5/2)}
$$
is transcendental. Thus the two actual real values are linearly independent over $\overline{\mathbb Q}$ and at least one is transcendental.

In fact, put $D(t)=\sum_{m\ge0}t^{2m+1}/(2m+1)^2$. For $0<t<1$ the substitution $u=-2t^2/(1-t^2)$ gives $D(t)=t f(u)$. At $t=b,c$ these arguments are $1-\sqrt5$ and $1-\sqrt5/2$, respectively. The classical golden-ratio dilogarithm evaluations give
$$
D(b)=\frac{\pi^2}{12}-\frac{3L^2}{4},\qquad
D(c)=\frac{\pi^2}{24}-\frac{3L^2}{4}.
$$
For completeness, put $A=\operatorname{Li}_2(b)$, $B=\operatorname{Li}_2(b^2)$ and $C=\operatorname{Li}_2(-b)$. Reflection, even-term extraction and the Landen identity give $A+B=\pi^2/6-2L^2$, $A+C=B/2$ and $C+B=-L^2/2$. These yield $D(b)=(A-C)/2$. Also $D(t)+D((1-t)/(1+t))+\tfrac12\log(t)\log((1-t)/(1+t))=\pi^2/8$, by differentiation and its limit at $t=0$. Substituting $t=b$ gives $D(c)$. [NIST DLMF, §25.12(i)](https://dlmf.nist.gov/25.12#i)

The ratio $i\pi/L$ is transcendental by Gelʹfond–Schneider. It is nonreal, and if it were algebraic then $\varphi^{i\pi/L}=e^{i\pi}=-1$ would be transcendental. Hence $R=\pi^2/L^2$ is transcendental as well. The quotient $D(b)/D(c)=(2R-18)/(R-18)$ is a nonconstant rational linear fractional function of $R$. Both $D$-values are positive, so the denominator is nonzero. Multiplying this quotient by the nonzero algebraic number $c/b$ proves the claim. This proves a joint arithmetic assertion and leaves the individual field membership of $\pi^2-18L^2$, and the transcendence of $G$, undecided. [Waldschmidt, Theorem 2.43](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture2.pdf)
