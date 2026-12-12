# One rational pair in two completions

Throughout this note $a,b,m,d,e$ denote the parameters of the
hypergeometric series. They are unrelated to an input pair in
[Theorem 1](proof.md). Let them be integers with
$$
 0\le m\le\min(a,b),\qquad \max(a,b)\le\min(d,e),\qquad
 s=d+e-a-b-m\ge0.
$$
Write $A=a-m,\ B=b-m,\ D=d-m,\ E=e-m$. We allow interchanging
$a,b$ and interchanging $d,e$. The rational function
$$
 R(k)=\frac{s!(k-m+1)_m(k+1)_A(k+1)_B}
              {(k+1/2)_{D+1}(k+1/2)_{E+1}}                       \tag{6}
$$
is symmetric under both interchanges, and zero for $0\le k<m$.
Its degree at infinity is $-s-2$.

## 1. The basic recurrence

Set $c_k=4^{-k}\binom{2k}k=(1/2)_k/k!$. At the real and dyadic
places use
$$
 T(z)=\sum_{k=0}^\infty\frac1{c_k}
 \left(\frac1{2k+1}-\frac1{2k+1+2z}\right).
$$
At the real place $c_k^{-1}=O(\sqrt{k+1})$ by Stirling, giving
locally uniform convergence with the first derivative away from
poles. At two $\nu(1/c_k)=w(k)=k+\nu(k!)$ by the half-integer
product. On $|z|_2\le1$ the reciprocal of $2k+1+2z$ expands as
a geometric series, with integral coefficients and termwise
derivative. The factor $1/c_k$ gives uniform convergence with the
derivative. In both settings
$$
   (2z+1)T(z+1)=(2z+2)\left(T(z)+\frac1{2z+1}\right).               \tag{7}
$$
Indeed, subtract $(2z+2)T(z)$ from the left side. Its $k$-th
summand becomes
$$
 (2z+2)\left(\frac{1}{c_k(2k+1+2z)}
     -\frac{1}{c_{k+1}(2k+3+2z)}\right),
$$
and the terminal term vanishes in the limit.

In both cases $T(0)=0$. At two, $T'(0)=4\eta$ by the definition,
and $\nu(\eta)=-1$ by the unique first term of smallest valuation.
At the real place $\int_0^1(1-v^2)^k\,dv=1/((2k+1)c_k)$
by integration by parts. Summing after multiplication by $u^{2k}$
and integrating the geometric sum in $v$ gives
$\arcsin u/(u\sqrt{1-u^2})$ for $0<u<1$. Integrating in $u$
by positivity, then substituting $u=\sin\theta$, yields
$$
 \frac{T'(0)}2=\int_0^{\pi/2}\frac{\theta}{\sin\theta}\,d\theta
    =-2\int_0^{\pi/4}\log\tan t\,dt=2G.
$$
The middle equality follows by parts. The last follows from
$v=\tan t$ and the finite geometric expansion of $1/(1+v^2)$
against $-\log v$, with integrated remainder tending to zero.

Write $Z=G,\eta$ at the respective places. Then
$P_j=c_jT(j)$ and $Q_j=c_jT'(j)-4Z$ are rational for integers
$j\ge0$, independent of the place. Indeed $P_0=Q_0=0$, and
(7) and its derivative give
$$
 \begin{aligned}
 P_{j+1}-P_j&=\frac{c_j}{2j+1},\\
 Q_{j+1}-Q_j&=-\frac{2P_j}{(2j+1)(2j+2)}
 -\frac{2c_j}{(2j+1)^2(2j+2)}-\frac{2c_j}{(2j+1)^2}.
 \end{aligned}                                                      \tag{8}
$$

## 2. Partial fractions and dyadic precision

Take $D\le E$. Use the ordinary harmonic numbers $H_j$, with
$H_0=0$, and define
$$
 O_n=(1/2)_n,\qquad H^*_n=\sum_{i=0}^{|n|-1}\frac{2}{2i+1}
 \quad(n\in\mathbb Z),\qquad O_{-n}=(-1)^n/O_n\quad(n\ge0).
$$
For $0\le j\le E$ put
$$
 u_j=\frac{(-1)^m s! O_{A-j}O_{B-j}O_{m+j}}{j!(E-j)!}
 \begin{cases}
   1/(D-j)!,&j\le D,\\
   (-1)^{j+D+1}(j-D-1)!,&j>D.
 \end{cases}                                                        \tag{9}
$$
For $j\le D$ also put
$$
 h_j=H^*_{A-j}+H^*_{B-j}-H^*_{m+j}-H^*_j
          +2H_j-H_{D-j}-H_{E-j}.
$$
With $z_j=k+j+1/2$, the partial fraction of (6) at $z_j=0$ is
$c_j u_j(z_j^{-2}+h_j z_j^{-1})$ for $j\le D$ and
$c_j u_j z_j^{-1}$ otherwise. To check this, the numerator at the
pole is $s!O_{A-j}O_{B-j}/(O_{-m-j}O_{-j})$. Each denominator
factorial containing the pole contributes $(-1)^j j!$ times the
factorial of the remaining length after its zero is removed.
For $j>D$ the shorter denominator is $(-1)^{D+1}j!/(j-D-1)!$.
These evaluations give (9) after division by $c_j$. The logarithmic
derivative after both zeros are removed gives the stated $h_j$.
The negative half-integer sums enter through
$\sum_{i=-n}^{-1}1/(i+1/2)=-H^*_n$ for $n>0$.

The simple residues sum to zero by the degree at infinity.
Therefore, when summing $R(k)/c_k$, one may subtract $z_0^{-1}$
from each simple kernel. The resulting simple sums are $-2T(j)$
and the double ones are $2T'(j)$. Thus
$$
 \begin{aligned}
 \sum_{k\ge0}\frac{R(k)}{c_k}&=xZ-y,\\
 x&=8\sum_{j=0}^D u_j,\\
 y&=2\sum_{j=0}^D u_j(P_j h_j-Q_j)
        +2\sum_{D<j\le E}u_jP_j .
 \end{aligned}                                                      \tag{10}
$$

Write $f(k)=\nu(k!)$. In $x$ the first term has uniquely least
valuation. In fact
$$
 \frac{u_j}{u_0}
 =\frac{(-D)_j(-E)_j(m+1/2)_j}
 {j!(1/2-A)_j(1/2-B)_j}\qquad (j\le D),                               \tag{11}
$$
whose valuation is at least $j$ since $(-D)_j/j!$ is integral.
For the series in (10) the term at $k=m+n$ equals
$$
 V_n=\frac{s!(a+n)!(b+n)!O_{m+n}}
 {n! O_{d+n+1}O_{e+n+1}} .                                         \tag{12}
$$
The ratio $V_n/V_0$ has valuation at least $n$ from
$(a+1)_n/n!$ integral and the three half-integer factors. In
particular the series converges over $\mathbb Q_2$ to a nonzero
value. Applying these two least-term statements gives
$$
 \begin{aligned}
 \nu(x)&=3+f(s)-a-b+m-f(D)-f(E),\\
 \nu(x\eta-y)&=f(s)+f(a)+f(b)+d+e+2-m.
 \end{aligned}                                                       \tag{13}
$$
Subtracting proves (4) of [the main proof](proof.md).
For $(a,b,m,d,e)=(24,26,7,34,36)r$, it is positive.
In primitive normalization the leading coefficient has valuation
one and the constant coefficient valuation zero. Indeed
$\nu(y/x)=\nu(\eta)=-1$.

## 3. Coefficient equality under a change of parameters

Allow $d,e$ in either order. In (11) the sum stops at
$\min(D,E)$ by symmetry. Define the transformation
$$
 (a',b',m',d',e')=(a,D,d-b,d,d+e-b-m),\qquad
 C=\frac{s!\,b!\,O_m O_s}{(e-a)!\,D!\,O_{d-b}O_{e-a}} .             \tag{14}
$$
Use it when the two tuples satisfy the initial hypotheses.
Then $D'=b$, $E'=E$, $B'=B$, $A'=a-m'$, $s'=e-a$.
We prove $(x,y)=C(x',y')$ exactly. The proof separates the
ordinary value from its formal coefficient, so no irrationality
of $G$ is needed.

Use the power series
$$
 F(p,q;c;z)=\sum_{n\ge0}\frac{(p)_n(q)_n}{(c)_n n!}z^n .
$$
Here $c$ is never a nonpositive integer. We need Euler's identity
$$
 F(p,q;c;z)=(1-z)^{c-p-q} F(c-p,c-q;c;z).
$$
Indeed the coefficients give the equation
$z(1-z)F''+(c-(p+q+1)z)F'-pqF=0$ with constant coefficient one.
Substitution gives the same equation on the right, and the
coefficient recurrence gives uniqueness. This proves the identity
formally and on $0\le z<1$.

First sum (12) by a beta integral. The real form equals
$$
 \frac{s!\,b!\,O_m}{O_{e-a}O_{d+1}}
 \int_0^1 z^a(1-z)^{e-a-1/2} F(b+1,m+1/2;d+3/2;z)\,dz .
$$
Termwise integration follows from positivity and convergence of
(10). Euler's identity changes the power of $1-z$ by $d-b-m$
and gives the primed integrand. Comparison of prefactors proves
$xG-y=C(x'G-y')$.

For $x$, put $l=1/2-A$, $h=1/2-B$. By (11),
$$
 \frac{x}{8u_0}=
 \frac{(-1)^E E!}{(l)_E}
 [z^E]\,(1-z)^{l+E-1} F(-D,m+1/2;h;z) .
$$
This is just the binomial expansion. Euler's identity sends the
two upper parameters to $m'+1/2,-b$, and increases the exponent
of $1-z$ by $m'-m$. Thus
$$
 \frac{x}{x'}=\frac{u_0}{u'_0}\frac{(1/2-A')_E}{(1/2-A)_E}=C .
$$
For the last step use $(1/2-A)_E=(-1)^A O_A O_{E-A}$,
$E-A=e-a$, $E-A'=s$. Together the two equalities give the
claimed rational transformation, also valid at two.
