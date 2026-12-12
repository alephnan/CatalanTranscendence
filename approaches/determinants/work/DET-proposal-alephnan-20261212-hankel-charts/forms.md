# A rational determinant in six representations

We derive the scalar formulas of [#186](scope.md) in the range used
below. The determinant identity in §4 keeps its formal variable,
so we need no irrationality assumption at either place.

## 1. The two evaluations

Let $c_k=4^{-k}\binom{2k}{k}=(1/2)_k/k!$. Throughout, $(x)_k$
is the rising factorial. Set
$$
 G=\sum_{k\ge0}\frac{(-1)^k}{(2k+1)^2}=L(2,\chi_{-4}),\qquad
 \eta=\frac12\sum_{k\ge0}\frac{1}{c_k(2k+1)^2}\quad\text{in }\mathbb Q_2.
$$
Here $\chi_{-4}$ is zero on even integers and $(-1)^{(n-1)/2}$
on odd $n$. Write $Z=G$ or $\eta$ at the real or dyadic place. Put
$$
 T(z)=\sum_{k\ge0}\frac1{c_k}
       \left(\frac1{2k+1}-\frac1{2k+1+2z}\right).
$$
For real $z\ge0$ this converges locally uniformly with its derivative
since $1/c_k=O(\sqrt{k+1})$. At two, $\nu_2(1/c_k)=k+\nu_2(k!)$,
and the second reciprocal expands geometrically on $|z|_2\le1$.
This gives convergence there, including termwise differentiation.
In both cases
$$
 (2z+1)T(z+1)=(2z+2)(T(z)+1/(2z+1)).
$$
In fact the summand of $(2z+1)T(z+1)-(2z+2)T(z)$ equals
$(2z+2)(1/(c_k(2k+1+2z))-1/(c_{k+1}(2k+3+2z)))$,
and the last term tends to zero.

We have $T(0)=0$ and $T'(0)=4Z$. For the real derivative, use
$\int_0^1(1-t^2)^k\,dt=1/((2k+1)c_k)$ by integration by parts.
Multiply by $u^{2k}$ and sum. Integrating the geometric sum in
$t$ gives $\arcsin(u)/(u\sqrt{1-u^2})$ for $0<u<1$.
Integrate in $u$ by positivity and set $u=\sin\theta$. Thus
$$
 T'(0)/2=\int_0^{\pi/2}\frac{\theta}{\sin\theta}\,d\theta
 =-2\int_0^{\pi/4}\log\tan v\,dv=2G.
$$
The second equality is by parts, the third by $t=\tan v$ and
the geometric sum against $-\log t$ on $[0,1]$, with remainder
bounded by $\int_0^1t^{2n}(-\log t)dt=(2n+1)^{-2}$.

Consequently $P_j=c_jT(j)$ and $Q_j=c_jT'(j)-4Z$ are the same
rational numbers at both places. Differentiating the recurrence gives
$$
 \begin{aligned}
 P_0&=Q_0=0,\qquad P_{j+1}-P_j=c_j/(2j+1),\\
 Q_{j+1}-Q_j
 &=-\frac{2P_j}{(2j+1)(2j+2)}
   -\frac{2c_j}{(2j+1)^2(2j+2)}
   -\frac{2c_j}{(2j+1)^2}.
 \end{aligned}                                                       \tag{F1}
$$

## 2. Polynomial moments

For integers $p=(a,b,m,d,e)$ assume $0\le m\le\min(a,b,d,e)$,
$s=d+e-a-b-m\ge0$. Write
$$
 A=a-m,\quad B=b-m,\quad D=d-m,\quad E=e-m,\qquad
 R_p(k)=\frac{s!(k-m+1)_m(k+1)_A(k+1)_B}
 {(k+1/2)_{D+1}(k+1/2)_{E+1}} .
$$
Interchanging $a,b$ or $d,e$ does not change the function.
For any polynomial $f$ of degree at most $s$, the degree at
infinity of $R_p(k)f(k-m)$ is at most $-2$. For such $f$ we
construct $\mathcal L_{p,X}(f)$ linear in $X$ over the coefficient
field of $f$ such that
$$
 \mathcal L_{p,Z}(f)
 =\sum_{k\ge0}\frac{R_p(k)}{c_k}f(k-m)
 =\sum_{u\ge0} V_u f(u),\qquad
 V_u=\frac{s!(u+a)!(u+b)!\,O_{u+m}}{u!\,O_{u+d+1}O_{u+e+1}} .        \tag{F2}
$$
Here $O_n=(1/2)_n$ and $O_{-n}=(-1)^n/O_n$ for $n\ge0$.
The second equality uses the zeros for $k<m$ and $u=k-m$.
The series converges by the degree estimate and the preceding
bounds on $1/c_k$.

Take $D\le E$ by symmetry. Write $H_i=\sum_{k=1}^i 1/k$ for
$i\ge0$, $H^*_i=\sum_{k=0}^{|i|-1}2/(2k+1)$ for any integer $i$.
Put $t_j=-m-j-1/2$ and
$$
 \begin{aligned}
 U_j&=\frac{(-1)^m s!O_{A-j}O_{B-j}O_{m+j}}{j!(E-j)!}
 \begin{cases}
     1/(D-j)!,&0\le j\le D,\\
     (-1)^{j+D+1}(j-D-1)!,&D<j\le E ,
 \end{cases}\\
 h_j&=H^*_{A-j}+H^*_{B-j}-H^*_{m+j}-H^*_j+2H_j-H_{D-j}-H_{E-j}
       \qquad (0\le j\le D).
 \end{aligned}                                                       \tag{F3}
$$
The polar part of $R_p$ in $z_j=k+j+1/2$ is
$c_jU_j(z_j^{-2}+h_j z_j^{-1})$ for $j\le D$, and
$c_jU_j z_j^{-1}$ for $j>D$. Indeed the numerator at the pole
is $s!O_{A-j}O_{B-j}/(O_{-m-j}O_{-j})$. The longer denominator
after removing its zero gives $(-1)^j j!(E-j)!$. The shorter
one gives the analogous factor for $j\le D$, and
$(-1)^{D+1}j!/(j-D-1)!$ otherwise. At a double pole take the
logarithmic derivative after cancelling both zeros. Negative
half-integer sums have sign reversed, giving $h_j$ in (F3).

Multiplication by $f(k-m)$ brings in $f'(t_j)$ at each double
pole. Since the simple residues sum to zero, subtract $z_0^{-1}$
from each simple kernel. The resulting simple sums are $-2T(j)$,
and the double sums are $2T'(j)$. This proves (F2) with
$$
 \begin{aligned}
 \mathcal L_{p,X}(f)
  &=2\sum_{j=0}^D U_j\big[(4X+Q_j-P_jh_j) f(t_j)-P_j f'(t_j)\big]
        -2\sum_{j=D+1}^E U_j P_j f(t_j),\\
 x_p(f)&=[X]\mathcal L_{p,X}(f)=8\sum_{j=0}^D U_j f(t_j).
 \end{aligned}                                                       \tag{F4}
$$
In particular, identities between the rational functions
$R_p(k)f(k-m)$ imply the corresponding identities for the
polynomials in $X$, by the linear rule on partial fractions.

For $s\ge2r$ use $B_i(u)=\binom ui$ and set
$$
 \Delta_{p,r}(X)=
 \det\big(\mathcal L_{p,X}(B_iB_j)\big)_{0\le i,j\le r}
 \ \in\mathbb Q[X],\qquad \deg\Delta_{p,r}\le r+1.                  \tag{F5}
$$
For any $X$ in the chosen completion its moments come from positive
integer labels $u\ge0$ of weight $V_u$, and the extra labels $t_j$,
$0\le j\le\min(D,E)$, of weight $8(X-Z)U_j$ by (F2) and (F4).
The term “positive” refers to the side of the line including zero.

## 3. Scalar Euler identity

Use $d,e$ in either order. For the step
$$
 p'=(a,d-m,d-b,d,d+e-b-m)
$$
assume $d\ge b,\ e\ge a$ and both tuples satisfy the hypotheses
of §2. Then
$$
 \mathcal L_{p,X}(1)=
 \frac{s!\,b!\,O_m O_s}{(e-a)!\,D!\,O_{d-b}O_{e-a}}\,
       \mathcal L_{p',X}(1).                                        \tag{F6}
$$
Set $F(l,h;q;z)=\sum_{n\ge0}(l)_n(h)_n z^n/((q)_n n!)$, with
$q$ never a nonpositive integer. Euler's identity
$$
 F(l,h;q;z)=(1-z)^{q-l-h}F(q-l,q-h;q;z)
$$
holds as formal series and for $0\le z<1$. Indeed the coefficient
recurrence uniquely determines the solution of
$z(1-z)f''+[q-(1+l+h)z]f'-lhf=0$ with constant coefficient one.
Substitution verifies the same equation on the right.

First consider the value at $G$. Integrating the series termwise
by positivity in a beta integral gives
$$
 \mathcal L_{p,G}(1)=\frac{s!\,b!\,O_m}{O_{e-a}O_{d+1}}
 \int_0^1 z^a(1-z)^{e-a-1/2} F(b+1,m+1/2;d+3/2;z)\,dz .
$$
Euler's identity adds $d-b-m$ to the exponent of $1-z$ and gives
the primed integral, with $s'=e-a$. Comparing prefactors gives
(F6) at $G$.

To verify the coefficient as well, let $l=1/2-A,\ h=1/2-B$.
For $0\le j\le\min(D,E)$, (F3) gives
$$
 U_j/U_0=\frac{(-D)_j(-E)_j(m+1/2)_j}
 {j!\,(l)_j(h)_j}.
$$
By binomial expansion,
$$
 \frac{x_p(1)}{8U_0}
   =\frac{(-1)^E E!}{(l)_E}
       [z^E]\,(1-z)^{l+E-1} F(-D,m+1/2;h;z).
$$
The same expression works for $D>E$ since only double poles
occur in $x_p$. Here $D'=b,\ E'=E,\ B'=B$. Euler's identity
replaces the two upper parameters by $m'+1/2,-b$ and increases
the exponent of $1-z$ by $m'-m$, giving the primed coefficient
extraction. Thus the multiplier on $x_{p'}(1)$ is
$(U_0/U'_0)(1/2-A')_E/(1/2-A)_E$. Using
$(1/2-A)_E=(-1)^A O_A O_{E-A}$ and $E-A'=s$
gives exactly the multiplier in (F6). Together with the value
at $G$ this proves the polynomial identity.

## 4. Euler identity for the full determinant

Suppose $s\ge2r,\ d-b\ge r,\ e-a\ge r,\ d-b-r\le a$ in addition
to §2. Define
$$
 \begin{aligned}
 p^\dagger &=(a,d-m-r,d-b-r,d,d+e-b-m-r),\\
 \Gamma(p)&=\prod_{i=0}^r
 \frac{s!\,(b+i)!\,O_{m+i}O_{s-2r+i}}
 {(e-a+r)!\,(D-r+i)!\,O_{d-b-r+i}O_{e-a-r+i}} .
 \end{aligned}
$$
Then $s^\dagger=e-a+r\ge2r$ and
$$
         \Delta_{p,r}(X)=\Gamma(p)\,\Delta_{p^\dagger,r}(X).         \tag{F7}
$$

Use as row and column polynomials, respectively,
$$
 C_i(u)=(u+a+1)_i (u+e-r+i+3/2)_{r-i},
 \qquad
 D_j(u)=(u+b+1)_j (u+d-r+j+3/2)_{r-j}.
$$
Over the monomials, the determinant of the row basis is
$\prod_{i=0}^r(e-a-r+1/2)_i$. Indeed, evaluate at $u=-a-1-k$
for $0\le k\le r$. The diagonal is
$(-1)^i i!(e-a-r+1/2)_{r-i}$, and the Vandermonde is
$(-1)^{r(r+1)/2}\prod_i i!$. The analogous column factor uses
$d-b-r$ instead of $e-a-r$.

For $p_{ij}=(a+i,b+j,m,d-r+j,e-r+i)$ the rational functions give
$$
 \mathcal L_{p,X}(C_iD_j)
      =\frac{s!}{(s-2r)!}\mathcal L_{p_{ij},X}(1).
$$
Under (F6) the tuple $p_{ij}$ goes to
$(a+i,D-r+j,d-b-r,d-r+j,d+e-b-m-2r+i)$.
This is exactly the same row and column shift of $p^\dagger$.
The inequalities above guarantee $d-r+j\ge b+j$ and
$e-r+i\ge a+i$, and the transformed $m$ is between zero and
all four transformed parameters. The multiplier of (F6) depends
only on $j$. Taking determinants therefore multiplies by its
product over $j$ and by $(s!\,(s^\dagger-2r)!/
((s-2r)!\,s^\dagger!))^{r+1}$. Converting the bases back gives
the extra product
$$
 \prod_{i=0}^r
 \frac{(s-2r+1/2)_i(m+1/2)_i}
      {(e-a-r+1/2)_i(d-b-r+1/2)_i}.
$$
The binomial-to-monomial factors cancel. Simplifying gives (F7).
