# Small ordinary derivatives from branches through the Catalan point

Let $G=L(2,\chi_{-4})=\sum_{\nu\ge0}(-1)^\nu/(2\nu+1)^2$ for the nontrivial Dirichlet character modulo four. Set
$$
 F(z)=\sum_{\nu\ge0}{(-z)^\nu\over(2\nu+1)^2},\qquad
 f(u)=F\!\left({u\over2-u}\right),\qquad
 y=u-1.
$$
Fix nonnegative integers $k,s$, real $h>0$ and $\lambda>0$. Write $M=\lfloor\lambda n\rfloor$. Consider *every* integer polynomial $P(y,X)$ with partial degrees at most $n,s$, maximum coefficient at most $e^{hn}$, and $P(u-1,f(u))=O(u^M)$ at zero. Write $W(X)=P(0,X)$. All constants below can depend on the fixed parameters. The limits are in the positive integer $n$.

**Theorem 1.** With $N_k=32+352k$ and $\eta_k=2^{1-N_k}\log4$, one has
$$
 \max_{a+b\le k}|\partial_y^a\partial_X^b P(0,G)|
 \le \exp\big((h+\log40-\eta_k\lambda)n+O_{s,k,\lambda}(\log(n+2))\big).        \tag{1}
$$
The maximum includes ordinary derivatives of $W$ through order $k$. The estimate holds at the actual real number $G$ without arithmetic assumptions. The constants serve to make each choice finite. Grouping windings in logarithmic coordinates gives [a polynomial dependence on $k$](many-loops.md).

### Loops and their additive constants

Use the parameter $r$ with $u=2r^2/(1+r^2)$, $y=(r^2-1)/(1+r^2)$. Write $J(r)=\arctan r$, $T(r)=rF(r^2)$. Their initial germs satisfy $J'=1/(1+r^2)$, $T'=J/r$ and $J(0)=T(0)=0$. At $r=1$ the values of $J,T$ on the real path from zero are $\pi/4,G$. The defining series proves the differential identities. Equivalently $J=(\log(1+ir)-\log(1-ir))/(2i)$ near zero. [NIST DLMF §4.23(iv), logarithmic forms](https://dlmf.nist.gov/4.23#iv)

Put $\omega=dr/(1+r^2)$. Let $L$ be the branch of $\log r$ with $L(1)=0$ on the plane cut along the nonpositive real axis. In this domain run a loop $\gamma_+$ from $1$ once positively about $i$ and zero times about $-i$, giving it no other windings. The conjugate path $\gamma_-$ runs clockwise about $-i$. Both loops lie in the cut plane. Direct integration and integration by parts along either path give the period increments
$$
 \Delta J=\oint_\gamma\omega,\qquad
 \Delta T=\int_\gamma J\,dL=-\oint_\gamma L\,\omega .
$$
The boundary term $[JL]$ vanishes because $L=0$ at both ends, even though $J$ changes branch. The residues of $\omega$ at $i$ and $-i$ are $1/(2i)$ and $-1/(2i)$, and $L(\pm i)=\pm i\pi/2$. Consequently
$$
 (\Delta J,\Delta T)(\gamma_+)=(\pi,-i\pi^2/2),\qquad
 (\Delta J,\Delta T)(\gamma_-)=(\pi,+i\pi^2/2).                           \tag{2}
$$
Starting on a different sheet adds a constant to $J$. Its integral against $dL$ vanishes around each of these loops, so the increments add in the indicated order. Starting at the real branch and repeating the pair $m$ times gives near $1$
$$
 J_m=J+2m\pi,\qquad T_m=T+2m\pi L,\qquad g_m(r)=T_m(r)/r.
$$
In particular,
$$
 y(1)=0,\quad y'(1)=1,\quad g_m(1)=G,\quad g'_m(1)=\pi/4-G+2m\pi.        \tag{3}
$$
A single upper loop changes the value of $T$ at the endpoint. The paired orientations in (2) are essential to (3).

### Explicit propagation of the Taylor zero

Take $\rho=1/32$. First follow the real interval from 0 to 1. To realize $\gamma_+$, follow the straight segments from 1 to $1+i$ to $1/4+i$. From there follow the boundary of the square centered at $i$ with real and imaginary half-width $1/4$, initially going upward, until returning to $1/4+i$. Retrace the stem. Reflect the entire loop across the real axis for $\gamma_-$. The real path has length 1. Each loop has length $2(1+3/4)+2=11/2$. Subdividing all segments into pieces of length $\rho$ gives $N_m=32+352m$ steps for a path ending after $m$ pairs. All path centers have distance at least $1/4$ from $i$ and $-i$. On their closed disks of radius $4\rho$ one has $|r|<2$ and $|r-i|,|r+i|\ge1/8$. At least one of the last two distances is at least 1 by their separation. Hence $|y|\le40$.

Each disk carries the branch $g$ obtained by continuation along the indicated path up to its center. The initial branch is regular at $r=0$. All loop disks avoid $0,i,-i$, including on repeated passes. Consecutive branches agree on their common path-neighborhood and hence on the intersection of their disks. For $m\le k$ there are finitely many such closed disks and sheets. They extend holomorphically to slightly larger disks, so $|g|\le K_k$ there for some fixed $K_k\ge1$. Each local continuation $S(r)=P(y(r),g(r))$ then has the common bound
$$
 \Lambda_n=(n+1)(s+1)K_k^s\,40^n e^{hn}
$$
on radius $4\rho$. On the first disk $u(r)$ has a zero of order two at zero. The Taylor hypothesis and the maximum principle applied to $S(r)/r^{2M}$ give $\sup_{|r|\le\rho}|S(r)|\le\Lambda_n4^{-2M}$.

If one disk has bound $\Lambda_n e^{-b}$ on its radius $\rho$, its bound on radius $2\rho$ is $\Lambda_n e^{-b/2}$. This is the three-circle inequality for the radii $\rho,2\rho,4\rho$, obtained by comparing $\log|S|$ on the annulus with a harmonic function affine in $\log|r-r_{\rm center}|$. The disk of radius $\rho$ at the next center lies in that radius $2\rho$. After $N_m$ steps Cauchy's derivative inequality gives, for $j\le k$,
$$
 |S_m^{(j)}(1)|\le j!\rho^{-j}\Lambda_n\exp(-2^{1-N_m}M\log4).           \tag{4}
$$
The floor in $M$ costs a bounded factor. The bound with $N_k$ is uniform in $0\le m\le k$ and in $P$.

### Recovering every mixed partial

The case $j=0$ of (1) follows from (4). At order $j$, repeated differentiation of $P(y(r),g_m(r))$ gives
$$
 S_m^{(j)}(1)
 =\sum_{b=0}^j {j\choose b}\big(g'_m(1)\big)^b
             (\partial_y^{j-b}\partial_X^bP)(0,G)+E_{j,m}.
$$
The coefficients of $E_{j,m}$ depend only on derivatives of $y,g_m$ of orders $\le j$. Every partial of $P$ occurring in it has total order less than $j$. This is the chain rule with $y'(1)=1$. Induction bounds all the remainders by the right side of (1) with a parameter-dependent prefactor. For $m=0,\ldots,j$, (3) gives $j+1$ distinct real slopes in this system. Its determinant is
$$
 \left(\prod_{b=0}^j{j\choose b}\right)
 (2\pi)^{j(j+1)/2}\prod_{v=1}^j v!\ \ne0 .
$$
Its inverse is independent of $n$ and $P$. This proves (1).

### Short forms and the consequence for algebraicity

Theorem 1 itself is an estimate for a supplied $P$. Existence with $W\ne0$ uses Theorem 1 of PER-proposal-alephnan-20261124-high-power-forms at commit `613150f7726e91d3f242bc85a508582f6f5ef471`. Its hypotheses are $1<\lambda<s+1$ and
$$
 h>c_s(\lambda)={2H_s\lambda^2+\lambda\log2\over s+1-\lambda},
 \qquad H_s=\sum_{a=1}^s1/a .
$$
At every sufficiently large $n$ it supplies an integral $P$ with all the stated bounds and a nonzero endpoint. The proof counts integer solutions to the Taylor equations in the coefficient basis $y^iX^a$, then removes their common power of $y$. For fixed $\lambda$, $c_s(\lambda)\to0$ as $s\to\infty$. The published predecessor at commit 1a9d79e75ff466367fc2e6b30490efa346dba136 has the same Git tree. Its proof has an advisory check and awaits maintainer admission. [Predecessor, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md)

For any fixed integer $k\ge0$ and any $h>0$, and any prescribed $T>0$, first choose real $\lambda>1$ so $\eta_k\lambda>\log40+(1+T)h$, then an integer $s\ge k$ satisfying both existence inequalities. This supplies nonzero integral $W$ with $\|W\|_\infty\le e^{hn}$ and all $|W^{(b)}(G)|\le e^{-Thn}$ for $0\le b\le k$ and all sufficiently large $n$. We keep $s$ fixed while taking $n\to\infty$.

Suppose now $G=\alpha$ has degree $d$ over $\mathbb Q$. Let $A\in\mathbb Z[X]$ be its primitive minimal polynomial with positive leading coefficient $a_0$. Each partial in (1) equals $B(\alpha)$ for an integer polynomial $B$ of degree at most $s$ and height $O_{s,k}(e^{hn})$, because differentiation at $y=0$ selects a single coefficient row. Since $a_0\alpha$ is an algebraic integer, $a_0^s B(\alpha)$ is integral. If nonzero its field norm has absolute value at least 1. Each of the $d-1$ other factors is bounded above by $C_{\alpha,s,k}e^{hn}$, giving $|B(\alpha)|\ge C'_{\alpha,s,k}e^{-(d-1)hn}$. Thus the strict inequality
$$
 \eta_k\lambda>\log40+dh                                                     \tag{5}
$$
forces all these partials to vanish at $(0,\alpha)$ for large $n$. In the expansion $P=\sum_i y^iP_i(X)$, the rows $i\le k$ consequently vanish at $\alpha$ to order $\ge k+1-i$. Characteristic zero and conjugation give $A^{k+1-i}\mid P_i$ over $\mathbb Q$ for these rows. In particular $P\in(y,A(X))^{k+1}\mathbb Q[y,X]$ and $A^{k+1}\mid W$. This proof only uses the nonzero spacing $2\pi$ between slopes and the elementary number-field norm. Under (5), ruling out a common squared quadratic for $k=1,d=2$ along infinitely many indices would exclude exact degree two.

### A lower bound on short squarefree endpoints

Set $\delta=\eta_k\lambda-h-\log40>0$ and take $k\ge1$. If $W$ is squarefree of degree $m\ge2$, the Sylvester matrix of $W,W'$ has size $2m-1$ and nonzero integer determinant. Its adjugate produces $U,V\in\mathbb Z[X]$ of degrees $\le m-2,m-1$ with
$$
 U W+V W'=\operatorname{Res}(W,W').
$$
Every entry used from the adjugate is a determinant of size $2m-2$ with entries $\le mH$ in absolute value for $H=\|W\|_\infty$. Since $0<G<1$, evaluating gives
$$
 1\le C_s H^{2m-2}\max\{|W(G)|,|W'(G)|\}.
$$
Combining this with (1) shows $\log H\ge\delta n/(2m-2)-O_{s,k,\lambda}(\log(n+2))$. A nonzero constant or linear squarefree endpoint is impossible for large $n$ since, respectively, its value or its derivative is a nonzero integer. Thus fixed affine targets of squarefree type, or targets whose heights are subexponential in $n$, cannot give the desired infinite sequence in this regime. A squarefree target of sufficiently large exponential height remains possible. The norm test and this lower bound do not prove one exists.

The displayed propagation constants also limit the range of this particular sufficient test. Even taking $h$ arbitrarily small, (5) requires $\lambda>\log40/\eta_k$, which grows exponentially in $k$, whereas existence requires $\lambda<s+1$. At the terminal $k=\lfloor s/2\rfloor$ these displayed inequalities are incompatible. The stronger logarithmic-coordinate estimate still gives sublinear orders in $s$. An additional estimate would be needed for a quadratic exclusion.
