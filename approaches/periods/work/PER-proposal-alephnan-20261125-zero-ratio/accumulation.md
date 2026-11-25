# Every dyadic number is a subsequential limit of the ordinary cutoffs

Use the rational $r_n=C_n/A_n$, $F_j$, $S$, $E$, $K$, $T_{j,k}$ and
the valuation $v=v_2$ of [Theorem 2](dyadic.md). Write $v(0)=+\infty$.
All limits in this note, except the stated real limit, are dyadic.

**Theorem.** For every $z\in\mathbb Q_2$ there is a strictly increasing
sequence of positive integers $n_m$ with $r_{n_m}\to z$ in $\mathbb Q_2$
and $r_{n_m}\to G$ over $\mathbb R$. There is also a sequence on which
$|r_{n_m}|_2\to\infty$. These are the original cutoffs; their numerator
and denominator are evaluated at the same index.

## Expansion along the positive integers near a negative odd index

All unspecified constants below are absolute. Take an odd integer $d\ge5$
and write $x_0=-d$, $y=2^t u$, $1\le u<2^L$ odd, $t,L\ge1$,
$n=x_0+y\ge0$. There are constants $A_d\in\mathbb Q\setminus\{0\}$ and
$B_d\in\mathbb Q_2$ depending only on $d$ such that
\[
 \begin{split}
 v(A_d)&\ge d-2-\lceil\log_2(d+1)\rceil,\qquad
 v(B_d)\ge-C\log_2(d+2),\\
 v\left(r_n-A_d/y-B_d\right)
   &\ge\lfloor t/2\rfloor-L-C\log_2(d+2).
 \end{split}                                                     \tag{A}
\]
We prove this on the indicated integers without assuming any global
meromorphic extension.

Extend the harmonic sums $H_j$ to negative integers by
$H_l=-\sum_{i=l+1}^{0}(2i+1)^{-1}$ for $l<0$. A sum from 1 to such an
$l$ in the formulas below has this reversed-sum convention. They are
all dyadic integers. With
$\dot H_l=-2-\sum_{i=1}^l 2/(2i+1)^2$ one has, uniformly in $l\in\mathbb Z$,
\[
 v(H_{l+y}-H_l-y\dot H_l)\ge t+\lfloor t/2\rfloor .              \tag{B}
\]
In fact the paired identity for $H_y/y$ in Theorem 2 implies
$v(H_y/y+2)\ge\lfloor t/2\rfloor$. Modulo $2^h$ for
$h=\lfloor t/2\rfloor$, the paired reciprocal sum consists of
$y/2^h$ identical blocks, a multiple of $2^h$. At $l$ the change in
the divided difference is the signed sum of
$-2/((2i+1)(2i+2y+1))$, differing from the corresponding summand in
$\dot H_l+2$ by a multiple of $2^t$. This proves (B), in particular
$v(H_{l+y}-H_l)\ge t$.

Regard $E(n)$ as a sum of $-F_j(n)$, the two terms from
$F_j(n)s(n+j)H_{n+j}$, and $-F_j(n)T_{j,k}(n)$; the last sum uses
$j\ge1,k\ge0$. Every denominator that can vanish at $x_0$ is a single
factor $x+\rho$. In the harmonic terms $\rho=j,j+1$, with an extra
constant factor $1/2$ in the first; in $T_{j,k}$ it is $\rho=j+k+2$.
For $\rho\ne d$,
\[
 v(\rho-d)\le\log_2(d+\rho+1),\qquad
 v(y+\rho-d)\le L+1+\log_2(d+\rho+1).
\]
Indeed if $|\rho-d|<2^t$ its valuation is unchanged by adding $y$;
otherwise $|y+\rho-d|\le(2^L+1)|\rho-d|$, using ordinary absolute
values here. The integer $y+\rho-d=n+\rho$ is positive.

Here are uniform bounds permitting subtraction and summation on all
these terms. Put $l_j=\lceil\log_2(j+2)\rceil$. At both integer
endpoints $x=x_0,x_0+y$, the consecutive numerator factors give
$v(F_j(x))\ge j-1-l_j$. Their divided difference has valuation
$\ge j-2-2l_j$ exactly as in (6) of Theorem 2: after one factor is
differenced, the two residual consecutive intervals are integer
multiples of the factorials of their lengths, also at negative
integers. All factors with odd denominator are integral and have
integral divided differences. Consequently the numerator
$U(x)=F_j(x)T_{j,k}(x)(x+\rho)$ has
\[
 v(U(x))\ge j+k-l_j,\quad
 v((U(x_0+y)-U(x_0))/y)\ge j+k-1-2l_j.
\]
For the harmonic numerator $U(x)=F_j(x)H_{x+j}$ the same bounds with
$k=0$ hold with one extra unit of loss, by (B).

For a regular term $U(x)/(x+\rho)$, the divided difference is the sum
of the divided numerator over $y+\rho-d$ and
$-U(x_0)/((\rho-d)(y+\rho-d))$. Its valuation is thus at least
\[
 j+k-C_1\log_2(j+k+3)-C_1\log_2(d+2)-L
\]
for an absolute $C_1$, also for both harmonic terms with $k=0$ after
absorbing the factor $1/2$. The values at $x_0$ have the corresponding
bound without $L$. The terms $-F_j$ obey stronger bounds.
These estimates tend to infinity with $j+k$ for each $d,L$, and their
infima are at least $-C_2\log_2(d+2)-L$ and
$-C_2\log_2(d+2)$, respectively. Thus the regular terms have a
convergent sum at $x_0$; replacing $x_0$ by $x_0+y$ changes this sum by
a quantity of valuation $\ge t-L-C_2\log_2(d+2)$.

For a term with $\rho=d$, divide the numerator's Taylor expansion by
$y$. Every rational numerator formed from integral factors and
reciprocals of odd factors has integral Taylor coefficients at $x_0$.
It contributes its value at $x_0$ divided by $y$, a fixed integral
constant, and an error of valuation at least $t$. For the harmonic
numerator use (B) and the same expansion for $F_j$. Its error after
division by $y$ has valuation at least $\lfloor t/2\rfloor$; the
extra $1/2$ costs at most one. There are finitely many such terms.
This proves
\[
 E(n)=R_d/y+W_d+\text{an error of valuation at least }
       \lfloor t/2\rfloor-L-C_3\log_2(d+2),
 \quad v(W_d)\ge-C_3\log_2(d+2).
\]

The rational residue can be calculated explicitly. The harmonic term
at $j=d$ has zero residue since $H_0=0$; the one at $j=d-1$ has
residue $-F_{d-1}(-d)$ since $H_{-1}=-1$. For $m=d-j\ge2$ only
$k=m-2$ in the backward series has a pole. The residue of $-T_{j,k}$
is
\[
 \kappa_m=\frac{2^{m-1}(m-2)!}{(2m-3)!!}.
\]
The term with $m=2$ cancels $-F_{d-1}(-d)$, because
$F_{d-1}(-d)=2F_{d-2}(-d)$ and $\kappa_2=2$. Hence
\[
 R_d=\sum_{j=1}^{d-3}F_j(-d)\kappa_{d-j}>0 .
\]
All factors in this last sum are positive real rationals: the
numerator and denominator of each individual linear factor of
$F_j(-d)$ are both negative. Since $v(\kappa_m)\ge m-1$, the stated
lower bound on $v(A_d)$ already holds for $R_d$.

Finally $S(x_0)=\sum F_j(x_0)$ is a rational unit. The sum stops after
$j=d$, and all terms following $j=1$ are even because $x_0$ is odd.
Each rational $F_j$ has integral Taylor coefficients around $x_0$;
the derivatives there have valuation $\ge j-2-2l_j$ by the same
product argument. Summing the convergent values and derivatives shows
$S(n)=S(x_0)+y S'(x_0)+y^2 z_y$ with $z_y\in\mathbb Z_2$: each
individual second remainder belongs to the closed subgroup
$y^2\mathbb Z_2$. Its reciprocal has the corresponding expansion and
integral coefficients through first order. Since $r_n=1+E(n)/S(n)$,
this proves (A) with $A_d=R_d/S(-d)$.

## Reaching the prescribed residue

Fix $z\in\mathbb Q_2$ and an integer $m\ge1$. Let $d$ range over
arbitrarily large odd integers. If $v(z-B_d)\ge m$, take
$t=\lfloor v(A_d)/2\rfloor$ and $u=1$. Then the pole term and the
error in (A) both have valuation at least $m$ for sufficiently large
$d$.

Otherwise let $v_0=v(z-B_d)<m$. This is bounded below by
$-C\log_2(d+2)-C_z$ using (A). Set $t=v(A_d)-v_0$ and choose a
positive odd $u<2^{m-v_0}$ congruent to
$A_d/(2^t(z-B_d))$ modulo $2^{m-v_0}$. This is a unit residue.
Then $A_d/(2^t u)$ differs from $z-B_d$ by a quantity of valuation at
least $m$. We can take $L=m-v_0\le m+C\log_2(d+2)+C_z$, whereas
$t\ge d-O(\log(d+2))-m$. For sufficiently large $d$ the error in
(A) has valuation at least $m$ as well.

In both cases $n=u2^t-d$ is positive and grows without bound as
$d\to\infty$. Choosing $n$ increasingly as $m\to\infty$ proves the
claim. With any single odd $d\ge5$, $u=1$ and $t\to\infty$, the
nonzero pole term in (A) has valuation tending to $-\infty$.
The real convergence throughout follows from Proposition 1. The
construction controls each fixed residue; it gives no linear lower
bound in $n$ for its dyadic precision and no algebraic-degree
exclusion for $G$.

## Quantitative precision on the same cutoffs

The pole residue has the shorter formula
\[
 R_d=\frac{(d-1)!}{(2d-5)!!}\sum_{m=3}^{d-1}\frac{2^{m-1}}{m(m-1)}.
\]
Indeed at $j=d-m$ the product $F_j(-d)$ equals
$(d-1)!(2m-3)!!/[m!(2d-5)!!]$. The denominators $m(m-1)$ divide
$\operatorname{lcm}(1,\ldots,d)$, since $m,m-1$ are coprime.
The positive real sum is at most $2^d$, and the logarithm of this lcm
is $O(d)$ (the elementary Chebyshev bound suffices). Its numerator after
clearing denominators therefore has at most $O(d)$ binary digits.
Together with $v((d-1)!)<d$ and the unit $S(-d)$ this gives
$d-O(\log d)\le h_d:=v(A_d)\le O(d)$. For each sufficiently large
precision $m$ the preceding construction can now use the first odd
$d\ge7m$: if $v_0<m$, then $t\ge d-m-O(\log d)$ and
$L\le m+O_z(\log d)$; in the other case $t\ge d/2-O(\log d)$ and
$L=1$. Equation (A) reaches precision $m$ in either case, with
$0<n\le 2^{O_z(m)}$.

In fact the achieved precision can be at least
$\tfrac12\log_2 n-O_z(\log\log n)$ on an increasing subsequence for
each fixed $z$. First, the right side of (B) can be improved to $2t$.
Modulo $2^t$ the paired sum for $H_y/y$ equals
$-\sum_{i=0}^{y-1}(2i+1)^{-2}$. Inversion permutes the odd residues
and each occurs equally often, so this sum without the minus sign is
congruent to $\sum_{i=0}^{y-1}(2i+1)^2=y(4y^2-1)/3\equiv0$.
The constant term $-2/(1+2y)$ differs from $-2$ by a multiple of
$2^t$. The signed shift to $l$ in (B) preserves the improved bound.
Second, if $t\ge d/3$, $L\le2t$ and $d$ is sufficiently large,
the error in (A) has valuation $\ge t-C\log(d+2)$.
For a regular term with $|\rho-d|<2^t$ the two denominator valuations
agree, so its difference quotient loses no $L$ in the earlier bound.
Otherwise $j+k\ge2^t-2$ since $d<2^t$, and the bound growing linearly
in $j+k$ absorbs $L\le2t$. The singular terms use the stronger (B).

To apply this, let $d$ increase through the odd integers, put $h=h_d$,
$v_0=v(z-B_d)$, and take an integer $D$ equal to a sufficiently large
constant times $\log_2(d+2)$ rounded up. If $v_0\ge\lfloor h/2\rfloor-D$,
take $t=\lfloor h/2\rfloor$ and $u=1$. This gives precision
$\ge t-O(D)$ with $\log_2 n\le t$. Otherwise take $t=h-v_0$ and
prescribe $m=t-D>v_0$. The unit congruence above then uses
$L=m-v_0\le t+O_z(\log d)\le2t$. The strengthened error bound gives
precision $m$, and $\log_2 n\le t+L\le2t+O_z(\log d)$.
In either case $t\ge d/3$ eventually and $n\ge2^t-d$, giving the
asserted precision in terms of $n$.
