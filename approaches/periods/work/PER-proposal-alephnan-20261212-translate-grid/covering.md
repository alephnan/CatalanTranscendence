# The two marked points on the universal cover

## Rate and scope

The two-center comparison in [the pullback argument](pullback.md) needs a
negative direction for the cost minus the analytic gain. Here the
off-diagonal entry is the negative logarithm of the separation on the
disk, up to sign. **Proved here.** Even with the full universal covering
derivative available at both marks, the matrix exceeds $\tfrac18 I$ under
the following explicit hypotheses. This estimate concerns one chosen
lift of each mark, including every choice of that pair.

Write $H=a/b$ in lowest terms with $a\ge0$, $b\ge1$, and put
$$
 h(x)=\frac{(1+H)x}{1+Hx},\qquad w(x)=x h(x).
$$
For $U\ge51$, suppose a finite set $S$ on the sphere contains the
preimages under **both** $h$ and $w$ of
$$
                 \{\pm i/U,\ \pm i,\ \pm iU\}.
$$
Take $0,1\notin S$. These inclusions are the only information about
the singularities used here. See [the pole calculation](poles.md)
and [the unit bound](pullback.md) for this application. In particular,
the proof works when $H=0$ and $h$ is the identity.
Let $\pi_S:\mathbb D\to\mathbb P^1\setminus S$
be a universal cover, and $\pi_S(z_j)=j$ for $j=0,1$. Set
$$
 R_j=(1-|z_j|^2)|\pi_S'(z_j)|,\qquad
 g=-\log\left|\frac{z_1-z_0}{1-\overline{z_0}z_1}\right|.
$$
Use only the following lower bounds on finite costs, in log units
per Taylor order,
$$
 D_0\ge-\log2,\qquad
 D_1\ge\max\big\{\tfrac12\log18,\log(a+b)\big\}.
$$
Then
$$
 R_0<\frac{9}{2U(H+1)},\qquad
 R_1<\frac92\frac{H+1}{H+2},\qquad
 g<\frac15, \tag{C1}
$$
$$
 C_0:=D_0-\log R_0>\frac{17}{10},\qquad
 C_1:=D_1-\log R_1>\frac4{25},\qquad
 \begin{pmatrix}C_0&-g\\-g&C_1\end{pmatrix}\succ\tfrac18 I. \tag{C2}
$$
The last inequality means positive definiteness after subtracting
$\tfrac18 I$. It is unchanged by reversing the sign of the cross term.

## Omitted values and the two derivatives

We use the following classical Landau inequality, in its sharp
Schottky form. For a holomorphic $f:\mathbb D\to\mathbb C\setminus\{0,1\}$,
$$
 (1-|z|^2)\frac{|f'(z)|}{|f(z)|}
       \le 2\big(C+|\log|f(z)||\big),\qquad
 C=\frac{\Gamma(1/4)^4}{4\pi^2}<\frac{89}{20}. \tag{C3}
$$
**Source statement checked.** [Kim, Ma and Ma (2015), pp. 875–876,
(1.2), (1.3) and the next display](https://www.acadsci.fi/mathematica/Vol40/vol40pp875-887.pdf#page=2)
give this consequence of the Hempel–Jenkins estimate with disk
density $2/(1-|z|^2)$ and curvature $-1$. We use no injectivity
assumption on $f$. The numerical upper bound is checked below.

Put $r=U^{-2}$ and $q=(1+r)/(1-r)$. The map
$$
 W(y)=q\,\frac{y-i/U}{y+i/U}
$$
takes $i/U,-i/U,iU$ to $0,\infty,1$ respectively. Thus (C3) applies
to $W\circ h\circ\pi_S$, including at points where $h\circ\pi_S$ has
a pole, by composition on the sphere. We have $W(0)=-q$,
$|W'(0)/W(0)|=2U$ and $h'(0)=1+H$. At $z_0$ this gives
$$
                 R_0\le \frac{C+\log q}{U(1+H)}.
$$
For the other derivative consider
$$
 P(y)=\frac{y-r}{1-ry},\qquad
 V(x)=P\big(-w(x)^2\big).
$$
The forbidden values for $-w^2$ include $r,1,1/r$. Their images under
$P$ are $0,1,\infty$. Hence $V\circ\pi_S$ also satisfies (C3).
At $1$ we have $V(1)=-1$, $P'(-1)=1/q$ and
$w'(1)=(H+2)/(H+1)$. Consequently
$$
                 R_1\le Cq\,\frac{H+1}{H+2}.
$$
Since $q-1\le 1/1300$, both $C+\log q$ and $Cq$ are below $9/2$.

## The fourth-order zero and separation of lifts

Precompose $\pi_S$ by a disk automorphism so the chosen lifts are
$0,\zeta$ with $|\zeta|=e^{-g}$. Write $\Pi$ for a universal disk
cover of $\mathbb C\setminus\{0,1\}$ normalized by $\Pi(0)=-r$.
Lift $V\circ\pi_S$ through $\Pi$ to a holomorphic map
$\psi:\mathbb D\to\mathbb D$ with $\psi(0)=0$, possible by simple
connectivity of the source. The expansion
$$
  V(x)+r=-\frac{(1-r^2)w(x)^2}{1+rw(x)^2},\qquad
  w(x)=(1+H)x^2+O(x^3)
$$
and local invertibility of the two covers show that $\psi$ has order
four at $0$. The Schwarz lemma gives $s=|\psi(\zeta)|\le|\zeta|^4$.

Along the radial segment $t e^{i\theta}$ from $0$ to $\psi(\zeta)$,
write $L(t)=\log|\Pi(t e^{i\theta})|$. The endpoints are
$L(0)=-2\log U$ and $L(s)=0$. Use (C3) on $\Pi$ to obtain
$$
 \log\left(1+\frac{2\log U}{C}\right)
 \le\int_0^s\frac{|L'(t)|}{C+|L(t)|}\,dt
 \le\int_0^s\frac{2\,dt}{1-t^2}
 =\log\frac{1+s}{1-s}.
$$
The first inequality is integration of the absolute change of
$\operatorname{sgn}(L)\log(1+|L|/C)$, so it needs no monotonicity.
It follows that
$$
 e^{-4g}\ge s\ge\frac{\log U}{C+\log U},\qquad
 g\le\frac14\log\left(1+\frac{C}{\log U}\right)<\frac15.
$$
Indeed $\log 51>15/4$ and $\exp(4/5)>11/5$, giving (C1).

## Uniform arithmetic comparison

By (C1), $\exp C_0>51/9$. With $m=a+b$,
$(H+1)/(H+2)=m/(m+b)\le m/(m+1)$. Therefore
$$
 e^{C_1}>\frac29\frac{m+1}{m}\max\{\sqrt{18},m\}
 \ \ge\ \min\left\{\frac{5\sqrt{18}}{18},\frac43\right\},
$$
using $m\le4$ and $m\ge5$ respectively. In particular $H=1$ gives
the sharper $R_1<3$ and $C_1>\tfrac12\log2$. The log bounds in (C2)
follow by the checks below. Finally
$$
  \left(\frac{17}{10}-\frac18\right)
  \left(\frac4{25}-\frac18\right)-\frac1{25}
         =\frac{121}{8000}>0 .
$$
This proves (C2) for all the specified pairs of lifts.

## Rational checks

Run `python3 -B covering.py` in this directory. The checker uses
exact fractions for the following inequalities and for the controls
$H=0,1,3,10^7$.

* Substitution in the gamma integral gives
  $\Gamma(1/4)=4\int_0^\infty e^{-t^4}\,dt$. On $[0,2]$ bound
  $e^{-t^4}$ from above by its degree-$48$ Taylor sum in $t^4$,
  by the sign of the remainder. On the tail use
  $t^4\ge16+32(t-2)$ and $e>2$. This gives
  $$
   \Gamma(1/4)\le 8\sum_{k=0}^{48}\frac{(-16)^k}{k!(4k+1)}
           +\frac{1}{8\cdot 2^{16}} <\frac{363}{100}.
  $$
  With $\pi>157/50$ this gives the bound in (C3). For the lower
  bound on $\pi$, use
  $\pi/4=4\arctan(1/5)-\arctan(1/239)$ by the tangent addition
  law with the right hand side in $(0,\pi/2)$. Keep two terms of
  the first alternating series and one of the second.
* The series of $\exp(1)$ through degree four and its geometric tail
  bound give $e<11/4$. Thus $\exp(15/4)<(11/4)^4/(5/4)<51$.
  Four terms of the positive series suffice for $\exp(4/5)>11/5$.
* For $x>1$ put $v=(x-1)/(x+1)$. Keeping four terms of
  $\log x=2\sum_{j\ge0}v^{2j+1}/(2j+1)$ at $x=51/9$ and one
  at $x=5(106/25)/18$ and $4/3$ gives the two strict lower bounds
  in (C2), using $(106/25)^2<18$.
