# Algebraic coordinates for the reflected Legendre equation

## Rate check and theorem

Can an algebraic change of variable help the basic complex holonomy test of [Calegari, Dimitrov and Tang, Theorem 2.1](https://arxiv.org/html/2510.04156v1#S2.SS1) (CDT)? In [#99](../PER-proposal-alephnan-20261128-reflected-legendre/holonomy.md) and [#114](../PER-proposal-alephnan-20261208-holonomy-audit/bridge.md) the original conic coordinate must be holomorphic on the template. A new variable could make that coordinate meromorphic or multivalued, remove an omitted point, or change the arithmetic cost. We allow all algebraic Puiseux substitutions at the starting cusp, including coefficients in $\mathbb C$. The decisive test is whether any resulting row can contribute more conformal growth than its denominator cost.

Put $G=L(2,\chi_{-4})$, $g=G/2$, $\kappa=\pi^2/16$. Fix $a,b\in\mathbb Q^\times$, $q\in\mathbb Q$ and write $\delta=q-a\kappa-bg$. The mixed relation tested in #99 would give $\delta=0$. We allow every rational $q$. Use
$$
 w=4z/(1+4z^2),\quad v=(1-4z^2)/(1+4z^2),\quad t=w^2=1-v^2,\quad
 F(t)={}_2F_1(1/2,1/2;1;t),\quad E=F(t),\quad C=F(1-t).
$$
Our germ is $f(z)=a h(w)+b h(v)+\delta E$, using the positive real path $0<z<1/2$ and
$$
 h(u)=\kappa F(u^2)-\tfrac u4\sum_{j\ge0}e_j u^{2j},\qquad
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2 .
$$
Its Taylor series at zero has rational coefficients. Here $h$ uses the signed square root of the argument of #99's $h$.

**Theorem (obstructed).** Let $Z(x)$ be a nonconstant algebraic Puiseux germ over $\mathbb C(x)$ with positive order $r$, and set $Y=f(Z(x))$. Suppose $T\in\mathbb Q[[x]]$ is transcendental over $\mathbb C(x)$, algebraic over $\mathbb C(x,Y,Y')$, and has an ordinary denominator row (2.1) of CDT. Primes denote differentiation in the current base variable. Let $\varphi$ be holomorphic near the closed unit disk, fixing zero with nonzero derivative, such that $T\circ\varphi$ is meromorphic on the open disk. Then $Z\in x\mathbb Z[[x]]$, $r$ is a positive integer, and
$$
 \sigma_T\ge 2/r,\qquad
 L:=\log|\varphi'(0)|\le \frac{\log D}{r},\qquad
 D=\begin{cases}
 D_0=\pi F(1/2)^2/2 & a^2\ne b^2,\\
 D_1=\sqrt 2\,\pi F(2-\sqrt2)F(\sqrt2-1) & a^2=b^2.
 \end{cases}                                                     \tag{1}
$$
Here $\sigma_T$ is the sum of the lcm widths. The cost uses reduced rational coefficients, allowing a fixed scalar. Two widths at least $1/r$ are mandatory even with bounded endpoint shifts and an extra fixed $n^k$ at index $n$. The rank statement below uses CDT's ordinary nested rows.

The [exact replay](replay.py) bounds $D_0$ between $2.188439615226$ and $2.188439615227$, and $D_1$ between $6.226467476411$ and $6.226467476412$. The larger cap covers the exchange $w\leftrightarrow v$, which can preserve a row even if it moves the conic coordinate. The table gives outward bounds in three ramification sizes. As a separate reduced-coefficient control, for $P(z)=wv/4$, $Z=P^{-1}(x^r)$ on the branch at zero and $q=a=1,b=-1$, the prefix log denominator of $Y$ divided by the cutoff at $32r,64r,128r$ is respectively $1.821118\ldots/r,1.818073\ldots/r,1.907490\ldots/r$. These finite checks use the rational expansion and assume no identity between real periods.

| $r$ | minimum required row cost | upper bound on $L$ for $a^2\ne b^2$ | upper bound on $L$ for $a^2=b^2$ | worst lower bound on $\sigma_T-L$ |
|---:|---:|---:|---:|---:|
|1|2|0.783189|1.828810|0.171190|
|2|1|0.391595|0.914405|0.085595|
|4|0.5|0.195798|0.457203|0.042797|

**Decision.** Stop the basic rank test on this class. For an $m$-tuple satisfying the holonomicity, independence, nesting, integrality and template conditions of CDT, remove any nonempty set $S$ of rows of the displayed type, allowing different substitutions and orders $r_i$. The other $h=m-|S|$ rows can be arbitrary. Write $I$ for the boundary double integral in (2.2), and $\tau_m=m^{-2}\sum_i(2i-1)\sigma_i$ in inherited nondecreasing order. If $L>\tau_m$ then $h>0$ and
$$
 I-m(L-\tau_m)\ \ge\ \sum_{i\in S}(2-\log D_i)/r_i>0,               \tag{2}
$$
where $D_i$ is the cap for the $i$th removed row. This follows by applying CDT **only to the retained rows**. Thus the removed rows cannot turn the bound for the others into a rank contradiction. This result concerns M2. It proves no affine relation, no independence and no degree exclusion.

For (2), $h=0$ would imply $\tau_m\ge\min_i\sigma_i>L$. When $h>0$ let $A,R$ count retained and removed costs below a running level $u>0$ and put $s=m-h$. The difference $m\tau_m-h\tau_h$ is the integral of
$$
 s+A^2/h-(A+R)^2/m\ \ge\ s-R^2/s\ \ge\ s-R.
$$
The identity follows by summing the weights up to each count. The inequalities use Cauchy–Schwarz and $0\le R\le s$. Thus deleting rows saves at least the sum of their individual costs. In particular $h(L-\tau_h)>0$ and $I\ge h(L-\tau_h)$ by CDT on the retained subtuple, whose columns are still nested. This proves (2).

## Proof plan

1. [The two signed solutions](#the-two-signed-solutions) give independent translations on analytic continuation and a squared logarithm at the two poles. [Rigidity of the algebraic parameter](rigidity.md) uses those poles to distinguish actual parameter symmetries from more general modular correspondences. It recovers the rational function $wv/4$ of $Z$ from the differential field of $T$.
2. [Finite places](finite.md) prevent even an algebraic coordinate from introducing a scaling denominator. They give the growing-prime poles of the reduced row.
3. [The complex disk](#the-complex-disk) resolves the possible sign ambiguity and treats the exchange symmetry by a second covering map. Neither the old affine-plane restriction nor local regularity at just one endpoint suffices for this part.

## The two signed solutions

Write $S=(E,iC)^{\mathsf t}$ and use
$$
 \mathcal L=\frac d{dt}t(1-t)\frac d{dt}-\tfrac14,\qquad
 H_1=h(w),\quad H_2=h(v).
$$
The hypergeometric recursions give $\mathcal L E=\mathcal L C=0$, $\mathcal L H_1=-1/(16w)$, $\mathcal L H_2=-1/(16v)$. These formulas use the symmetry $t\leftrightarrow 1-t$. At $t=0$ on the chosen path,
$$
 H_2=gE+V(t),\qquad \mathcal L V=-1/(16\sqrt{1-t}),\quad V(0)=0,   \tag{3}
$$
where $V$ is the unique analytic solution with that initial value and has rational Taylor coefficients. Indeed $\sqrt{e_j}=\int_0^1(1-y^2)^j\,dy$ by integration by parts. Sum the two integrals geometrically, substitute $y=\cos\theta$ in one, and integrate the other by arctangent. With the binomial integral for $F$, this gives
$$
 h(u)=\tfrac14\int_0^{\pi/2}
 \frac{\arccos(u\sin\theta)}{\sqrt{1-u^2\sin^2\theta}}\,d\theta\qquad (0<u<1).
$$
The quotient is bounded by $\pi/2$ by concavity of sine. At $u=1$ the limiting integral is $\tfrac14\int_0^{\pi/2}\theta/\sin\theta\,d\theta=g$, by integration by parts and $-\int_0^1\log y/(1+y^2)\,dy=G$. A second homogeneous solution has a logarithm at zero, so boundedness gives (3). This also proves regularity of $h(u)$ at $u=1$ and the rational expansion
$$
 f=qE-\tfrac a4 w\sum e_j w^{2j}+bV(t).
$$

At $t=0,1$ the positive simple loops on $S$ act by
$$
 M_0=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
 M_1=\begin{pmatrix}1&-2\\0&1\end{pmatrix}.
$$
These follow from the opposite solution's logarithmic coefficient $-1/\pi$ times the regular one ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10)). Both matrices are integral and reduce to the identity modulo 2. The loops at $z=0,1/2$ on the distinguished paths fix both $H_j$ and have homogeneous parts $M_0^2,M_1^2$. Their powers generate a Zariski dense subgroup of $\mathrm{SL}_2$, since each supplies one full elementary subgroup in the closure.

We record the translations carefully. On **every** loop of the conic punctured at $0,\pm1/2,\pm i/2,\infty$,
$$
 H_1\longmapsto H_1+4\kappa n S,\qquad
 H_2\longmapsto H_2+4i\kappa m S,\qquad n,m\in\mathbb Z^{1\times2}.       \tag{4}
$$
For $H_1$ work on the signed $w$-sphere punctured at $0,\pm1,\infty$. The first two finite loops at $0,1$ fix the solution. Reach $-1$ by passing around zero, so that on the negative interval $h(w)=2\kappa E-h(-w)$. The last term is regular there, and $E$ is unchanged by crossing near zero. The increment is $2\kappa$ times that of $E$, hence in $4\kappa\mathbb Z^2 S$. The three finite loops generate, proving the first assertion. The same argument in $v$ uses $2\kappa C$ and proves the second. Each transport of a row acts by an integral matrix congruent to $I$ modulo 2.

### Orienting the two real cusps

We may and do choose the sign of $a$ so that $\delta/(2a\kappa)$ is **not** a ratio of two odd integers. Indeed changing $a$ to $-a$ changes this ratio $u$ to $-1-u$. If $u$ has an odd numerator and denominator, the new numerator is even. Change $Z$ to $-Z$ at the same time. This preserves $Y$ by its rational expansion and leaves the assertions about $Z$ invariant. No such change is needed for the hypothetical mixed relation.

On any path the extra term $\delta E$ contributes $\delta(\mu_1 E+i\mu_2 C)$ in the endpoint reference basis, with $\mu_1$ odd and $\mu_2$ even because the homogeneous matrices are the identity modulo 2. At $z=-1/2$ the reference path through zero has $H_1=2\kappa E$ plus a regular germ and $H_2$ regular. The coefficient of $E$ on any path for $f$ has real part $2a\kappa(1+2n_1)+\delta\mu_1$, never zero by the orientation. At $z=\infty$ the reference through $1/2$ gives $H_2=2\kappa C$ plus a regular germ and $H_1$ regular. The coefficient of $C$ on any path has real part $2b\kappa(1-2m_2)$. Thus both points force a logarithm regardless of path. The two reference loops also move one $H_j$ at a time by a nonzero homogeneous solution. Removing their homogeneous parts with the copy of $\mathrm{SL}_2$ above and conjugating the resulting translations gives two independent copies of $\mathbb C^2$ in the Zariski closure. These arguments still work after any finite algebraic base change since powers of the indicated loops lift.

At $z=\pm i/2$ put $s=1/w$, $\theta=s\,d/ds$. Here $v/w\to\pm i$, and
$$
 \mathcal L=-\tfrac14(1-\theta)^2+\tfrac14s^2\theta^2,\qquad
 \mathcal L f=-\tfrac1{16}(a/w+b/v)=d s+O(s^3),\quad d\ne0.          \tag{5}
$$
Over any algebraically closed characteristic-zero field this precludes a formal Puiseux solution. A lowest exponent below one is impossible, and at one the indicial factor vanishes. Over $\mathbb C$ the regular singular expansion has a leading squared-log term $-2ds(\log s)^2$, unchanged by adding a homogeneous solution. For example the recurrence gives a homogeneous unit times $s$ and reduction of order then gives two integrations of Laurent series for a particular solution. The second finite difference under a local loop is nonzero. At each of the other four cusps that second difference is zero.

## The complex disk

Use [differential recovery](rigidity.md#differential-recovery) and [integrality](finite.md#from-meromorphy-to-integrality). Put $Z=c x^r+\cdots$ with $c$ a nonzero integer. On the template disk $x=\varphi(\xi)$, the function $W=P(Z)$ is meromorphic, since $T$ is and $d/dx$ becomes $(1/\varphi')d/d\xi$. The recovered $Y$ is meromorphic after adjoining a branch of $Z$ over $W$. The formal argument with (5) excludes poles of $W$, so it is holomorphic. The branches of $(w,v)$ over $W=wv/4$ are obtained by simultaneous negation and interchange, since $w^2+v^2=1$.

For path arguments remove the discrete preimages of the critical values and cusp images of $P$, and work from a point near zero. The recovering expression continues $Y=f(Z)$ along each lift, as a meromorphic function wherever the lift is regular. Any isolated denominator zeros can be bypassed, and ordinary solutions have no pole at ordinary points of the $z$-equation. On returning to the starting neighborhood, a simultaneous negative sign with or without interchange would lead over $\xi=0$ to $z=\infty$ or $-1/2$. This contradicts the logarithms proved after (4), since the recovered solution would be Puiseux there. Thus
$$
                s=w+v,\qquad U=(s-1)/4
$$
return unchanged. They are holomorphic throughout the disk since $s^2=1+8W$, and $s=-1$ is impossible by the same logarithms. In particular $U=c\varphi'(0)^r\xi^r+O(\xi^{r+1})$.

If $a^2\ne b^2$, even the interchange is impossible. A loop interchanging the two coordinates gives two value-derivative pairs over the common transcendental $T$, hence algebraic dependence as in Lemma 2, contrary to (6). For this argument one can take an ordinary point with $\varphi'\ne0$ and use $x$ as local variable. The polynomial dependence of $T$ on each continued pair follows by continuing the original identity, and $T$ stays transcendental since continuation back would preserve algebraicity. The interchanged coordinates are algebraic over $\mathbb C(x)$ as before. Consequently $Z=w/(2(1+v))$ is holomorphic throughout and omits $\pm i/2$. Single-valuedness gives meromorphy across the isolated exceptional points by the algebraic relation over $W$, and no pole is possible by the logarithm at infinity.

### What happens at the negative diagonal

Suppose $a^2=b^2$ and put $\epsilon=b/a=\pm1$. Every zero of $s+\sqrt2$ must have even multiplicity. Otherwise a small loop there interchanges $w,v$ since $(w-v)^2=2-s^2$. The two values approach $-1/\sqrt2$ at an ordinary point of the original equation. To test the arriving branch put $t=w^2$ near $1/2$ and use the reference functions at positive square roots. To reach this branch, start at the positive diagonal and follow a loop in the $t$-sphere punctured at $0,1,\infty$. The initial segment from the starting cusp uses the positive reference path. One can finish at the diagonal itself since it is ordinary for the equation in $t$. The loop winds oddly about both $0$ and $1$ because both signed square roots change sign.

Here the translations at the **two** negative square roots must be compared along the **same** path. Continue the column
$$
    (E,iC,H_1/(2\kappa),H_2/(2i\kappa))^{\mathsf t}.
$$
The two positive generators act by $M_0,M_1$ in the top block. The generator at zero replaces the third entry by the first minus the third, fixing the fourth. The generator at one replaces the fourth by minus the second minus the fourth, fixing the third. These follow from $h(-u)=2\kappa F(u^2)-h(u)$ near $u=0$.

Write the last two rows of any word as $(p,q_*,\pm1,0)$ and $(u_*,d,0,\pm1)$. The entries $q_*,u_*$ are even. Appending the generator at zero or its inverse on the right toggles the parity of $p$ and adds $d$ modulo 2 to $u_*/2$, leaving $d,q_*$ unchanged. Appending the generator at one or its inverse toggles the parity of $d$ and adds $p$ modulo 2 to $q_*/2$, leaving $p,u_*$ unchanged. It follows by induction that
$$
               (q_*-u_*)/2\equiv pd\pmod2 .
$$
At the negative diagonal both signs are minus and $p,d$ are odd. Write $p=1+2n_1$, $q_*=2n_2$, $u_*=2m_1$, $d=-1+2m_2$. Thus $n_2-m_1$ is odd.

The arriving branch is
$$
\begin{aligned}
   Y_-&=-a h(\sqrt t)-b h(\sqrt{1-t})+A E+B C,\\
   A&=2a\kappa(1+2n_1)+4i b\kappa m_1+\delta\mu_1,\\
   B&=2b\kappa(1-2m_2)+4i a\kappa n_2+i\delta\mu_2,
\end{aligned}                                                     \tag{14}
$$
where $(\mu_1,\mu_2)$ is the top row of the transported homogeneous matrix, with $\mu_1$ odd and $\mu_2$ even. The interchanged germ $Y_+$ has $t$ replaced by $1-t$ in (14), since the small loop stays near this ordinary point. In particular $Y_+-\epsilon Y_-$ is homogeneous. If its $E$ coefficient $B-\epsilon A$ vanished, the real and imaginary parts would give $\delta\mu_1=-4a\kappa(n_1+m_2)$ and $\delta\mu_2=-4a\kappa(n_2-m_1)$. This would equate the even number $\mu_2(n_1+m_2)$ and the odd number $\mu_1(n_2-m_1)$. Thus the difference is nonzero even when the two real parts cancel.

The two pairs of values and derivatives are now algebraically independent over $\mathbb C(x)$. The affine group of the first particular solution moves the nonzero homogeneous difference and its derivative freely on the nonzero vectors by $\mathrm{SL}_2$, and then the translations move the first pair arbitrarily. This survives the algebraic parameter change, as in [Lemma 1](rigidity.md#the-translation-comparison). It contradicts the common transcendental $T$ on both branches. This proves the even multiplicities.

### Schwarz estimates

For a holomorphic disk map $X$ omitting $0,1$ with $X(0)=x_0\in(0,1)$ and $X-x_0$ of order $r$, lift to $\tau(X)=iF(1-X)/F(X)$ as in [Lemma 1](rigidity.md#from-common-monodromy-to-the-parameter). Abel's identity with the logarithm at zero gives $|\tau'(x_0)|=1/(\pi x_0(1-x_0) F(x_0)^2)$. Send the initial lift to zero in the disk and apply Schwarz's lemma with multiplicity $r$, obtaining
$$
 |[\xi^r] X|\le 2\pi x_0(1-x_0)F(x_0)F(1-x_0).                       \tag{15}
$$
In the first case take $X=1/2+iZ$. This yields $|c\varphi'(0)^r|\le D_0$. In the exchange case the even multiplicities give a holomorphic square root
$$
 R=\sqrt{(s+\sqrt2)/(1+\sqrt2)},\quad R(0)=1 .
$$
It omits both signs of $d=\sqrt2-1$, since $s\ne-1$. Now $X=2d/(R+d)$ omits $0,1$, with $x_0=2-\sqrt2$ and $(dX/dU)(0)=-x_0^2$. Equation (15) gives $|c\varphi'(0)^r|\le D_1$. Since $|c|\ge1$, this completes (1).

## Scope, sources and assignment

The theorem treats a row algebraic over one reflected particular solution and its derivative at an arbitrary algebraic substitution. It allows rational functions and algebraic twists, including those with a singular initial implicit equation. A row mixing genuinely distinct pullbacks without being algebraic over any single pair, an independent differential system or a stronger rank criterion would need another test. The result does not decide whether $\delta=0$ is possible.

Rafael Guevara directed the research. The provisional periods scope is this directory, on base `fe3b5abcf1024f6a8de7fff023a392ad07505226`. The first-round budget was 45 minutes for the changed-coordinate test and 15 for checks. The stopping condition was a positive rank margin or a proof covering all algebraic changes of the reflected parameter. A negative rate for a single Möbius map would have ended that example locally. The [independent review receipt from #123](../PER-proposal-alephnan-20261211-independent-review/README.md) awaits Rafael's admission decision. None of its five results is used here.

The [#81 real connection](../PER-proposal-alephnan-20261125-calegari-real/real.md) (3)–(4), [#99 construction](../PER-proposal-alephnan-20261128-reflected-legendre/construction.md) (1)–(4), its [first-block argument](../PER-proposal-alephnan-20261128-reflected-legendre/arithmetic.md), [#105 recovery](../PER-proposal-alephnan-20261128-adelic-descent/recovery.md) Lemma 2, its [signed winding calculation](../PER-proposal-alephnan-20261128-adelic-descent/quotient.md), and the [#114 explicit rank-two audit](../PER-proposal-alephnan-20261208-holonomy-audit/bridge.md) are predecessors on this base. They are unreviewed for this use, apart from advisory readings. The present proofs derive the needed assertions directly. #99 covers arbitrary auxiliary rows from its specified field in the fixed conic coordinate. #105 addresses the different hypothesis of algebraic $G$ and its pure column. The derivative gap in (1) includes the exchange quotient and does not follow from the original two-point cap.

The external theorem statements used are linked at their applications. CDT v1 Theorem 2.1 gives the qualitative bound on the retained tuple. Example 5.1.12 of the earlier CDT paper gives the Legendre covering, Singer's Theorem 1.3.9 gives Picard–Vessiot correspondence, and DLMF 15.8.10 gives the zero-balanced logarithm. The ordinary prime number theorem is used only as $\log\operatorname{lcm}(1,\ldots,n)=n+o(n)$.
