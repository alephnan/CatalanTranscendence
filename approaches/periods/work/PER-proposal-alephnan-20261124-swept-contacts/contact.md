# Linear Taylor contact along a whole endpoint family

Let $F(z)=\sum_{m\ge0}(-z)^m/(2m+1)^2$ and $J_0(z)=\sum_{m\ge0}(-z)^m/(2m+1)$. Put
$$
 y=u-1,\quad z=u/(2-u),\quad f(u)=F(z),\quad j(u)=J_0(z),\quad
 k(u)=\log(1+u(1-u)/64).
$$
The branches are real on $[0,1]$ with $k(0)=k(1)=0$. At $u=1$ the first two values are the real Catalan constant $G=L(2,\chi_{-4})$ and $\pi/4$. Consider $P(y,X,Z,K)\in\mathbb Z[y,X,Z,K]$, of $y$-degree at most $n$ and **total** degree at most $s$ in $(X,Z,K)$. Its height is the maximum coefficient in these variables. A form is matched if $P(u-1,f(u),j(u),k(u))=O(u^{8n})$. Write $W=P(0,X,Z,K)$.

Take $H_s=\sum_{a=1}^s1/a$, $N_s=\binom{s+3}{3}>8$ and
$$
 B_s=64(2H_s+\tfrac12\log64)+8\log2,\qquad h_s=2 B_s/(N_s-8).
$$

**Existence.** For each fixed such $s$, and all sufficiently large $n$, there is a matched form with $W\ne0$ and $H(P)\le e^{h_s n}$. Every nonzero form defines a nonzero scalar analytic germ.

**Conditional contact theorem.** Suppose $G=\alpha$ is algebraic of exact degree $d$. Define
$$
 E_D=2^{41}(D+1)(1+\log(D+1)),\quad U_s=d(1+E_{ds}),\quad
 V_s=\log192+2H_s,\quad
 \tau_s=\frac{1}{4(U_s V_s+\log20)}.
$$
First fix $s$ sufficiently large that $U_s h_s<1/4$. Then, for all large $n$, **every** matched form with $H(P)\le e^{h_s n}$ obeys the following simultaneous polynomial identity through order $\lfloor\tau_s n\rfloor$.

Use $r=\sqrt z$ near $1$, $v=(r-1)/(r+1)$, $y=2v/(1+v^2)$, $b(v)=(1-v)/(1+v)$. Set
$$
 A(v)=\arctan v,\quad L(v)=\log((1+v)/(1-v)),\quad
 I(v)=2\int_0^v\frac{A(t)}{1-t^2}\,dt.
$$
Then in $\mathbb Q(\alpha)[Y][[v]]$ one has
$$
 P\big(y,\ b(\alpha+Y L+I),\ b(Y+A),\ k(1+y)\big)
       =O\big(v^{\lfloor\tau_s n\rfloor+1}\big).                     \tag{1}
$$
The two displayed variable slots use the same indeterminate $Y$. For fixed $d$,
$$
 h_s\asymp \log(s)/s^3,\qquad
 \tau_s\asymp_d1/(s\log^2 s),\qquad
 \tau_s/h_s\asymp_d s^2/\log^3 s .
$$
The theorem gives contact at one particular analytic family of initial data. The [arithmetic return argument](return.md) describes how its coefficients constrain the endpoint.

## The arithmetic at the Taylor origin

At row index $w$ clear the coefficients of every $(u-1)^if^aj^b k^c$, $a+b+c\le s$, by
$$
 D_s^0(w)=64^w\prod_{l=1}^s
   \operatorname{lcm}\big(1,\ldots,\lfloor(2w+s)/l\rfloor\big)^2 .
$$
Use lcm 1 on an empty list. Expand $f,j$ first in $z$, whose coefficient of $u^e$ has denominator dividing $2^e$, and expand the logarithm in $u(1-u)/64$. A product term has at most $s$ denominator bases $2m+1$ from $f,j$ and $m$ from $k$ with sum at most $2w+s$. Sorting these bases bounds the $l$-th largest by $(2w+s)/l$. The largest exponent attached to a base is two. The $2$-power from variable changes and the logarithm's scale divides $64^w$, since the consumed Taylor orders add. Integral translation in $y$ preserves the clearing. For fixed $s$, the prime number theorem gives $\log D_s^0(w)=(\log64+4H_s)w+o_s(w)$.

All three functions are holomorphic on $|u|\le3/2$. For $f,j$ use the positive real integral representations of the odd-square and odd-denominator generating series on $\mathbb C\setminus(-\infty,-1]$, or the continuations $rF(r^2)=\int_0^r\arctan(t)\,dt/t$ and $r J_0(r^2)=\arctan r$. In the $u$ variable the real cut is $[2,\infty)$. For the logarithm $|u(1-u)/64|<1$ on the stated disk. Cauchy on $|u|=1$ bounds the unscaled row entries by $C_s2^n$. Use integer inputs in $[0,\lfloor e^{h_0n}\rfloor]^{N_s(n+1)}$, with $B_s/(N_s-8)<h_0<h_s$. Each of the $8n$ cleared row outputs takes at most $1+C_s N_s(n+1)e^{h_0n}2^nD_s^0(w)$ integer values. The logarithm of the ratio between input count and possible outputs is at least $((N_s-8)h_0-B_s+o_s(1))n^2>0$. A difference in one fiber is a nonzero matched integer polynomial. Remove its common power of $y$; $y=-1$ at the Taylor origin, so the order and height bounds persist and its endpoint polynomial is nonzero. No full-rank assertion is needed for this counting proof. This uses the column normalization and row-counting idea of [PR #50, direct matching](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md).

For functional nonvanishing work over $\mathbb C(r)$ with $J=\arctan r$ and $T=rF(r^2)$. A loop around $i$ adds $\pi$ to $J$ and $\pi\log r$ plus a constant to $T$, by $dT=J\,dr/r$. A loop around 0 fixes the original $J,T$ and shifts $\log r$ by $2\pi i$. Their commutator fixes $J$ and adds a nonzero constant $\pm2\pi^2 i$ to $T$. A polynomial identity in $T$ over $\mathbb C(r,J)$ would have infinitely many translates as roots, so $T$ is transcendental there. The translations of $J$ similarly show that it is transcendental over $\mathbb C(r)$. A small based loop about any simple zero of $1+u(1-u)/64$ shifts $k$ by $2\pi i$ and fixes both other germs. Such zeros in $u$ are different from 0 and 2 and pull back to simple points away from $r=0,\pm i,\infty$. There is therefore no polynomial relation involving $k$ either. Scaling by $r$ and substituting the rational parameter preserves the stated independence. [PR #50, explicit monodromy of $T,J$](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/continuation.md)

## Smallness of the real series

At $Y=\pi/4$ the series in (1) is the actual continuation of the matched remainder. Indeed $J=\pi/4+A(v)$ by the tangent addition formula and $dT=J\,dL$, with $T(1)=G$. The two divisions by $r$ give the factors $b$.

The scalar holomorphic remainder on $|u|\le3/2$ has supremum at most $C_s(n+1) H(P)(5/2)^n$. The Taylor order $8n$ gives on $|u|\le10/9$ a further factor $(20/27)^{8n}$ by the maximum principle. For $|v|\le1/20$, $|y|\le40/399<1/9$. Since $(27/20)^8/(5/2)>3>e$, the supremum in this latter $v$ disk is at most $C_s(n+1)H(P)e^{-n}$. Cauchy gives
$$
 |[v^w]P(y,f,j,k)|\le C_s(n+1)H(P)e^{-n}20^w                         \tag{2}
$$
on the actual branch. No numerical approximation to $G$ enters.

## The arithmetic of a growing number of endpoint coefficients

Let $b_w(Y)$ denote the coefficient of $v^w$ on the left of (1). Its degree in $Y$ is at most $s$, independent of $w$, by the affine solution formulas. A single positive integer $T_{\alpha,s}$ clears the algebraic denominators of $1,\alpha,\ldots,\alpha^s$. Define
$$
 D_s^1(w)=64^w\prod_{l=1}^s
          \operatorname{lcm}(1,\ldots,\lfloor w/l\rfloor)^2 .
$$
Then $T_{\alpha,s}D_s^1(w)b_w$ has algebraic-integer coefficients. The functions $b(v),y(v)$ are integral formal series. At a positive order $e$, $A$ and $L$ use a single denominator at most $e$, and $I$ uses products of at most two integers at most $e$ since its differential is $2A(v)/(1-v^2)$. At this endpoint $k$ is a logarithm composed with an integral series of zero constant term divided by 64. It costs at most $64^e$ times one denominator at most $e$. For the at most $s$ nonconstant factors, sort their consumed orders $e_l$ with sum $\le w$. The two bases of the factor in position $l$ both divide the corresponding lcm. This proves the claim. Uniformly for $0\le w\le\tau_s n$ at fixed $s$,
$$
 \log D_s^1(w)\le (\log64+2H_s)w+o_s(n).
$$
This is the prime number theorem followed by bounding the maximum error on a prefix; it also covers bounded $w$.

For each embedding of $\mathbb Q(\alpha)$, on $|v|=1/3$, $|Y|=1$, every germ appearing in (1) stays bounded and $|y|\le3/4$. Cauchy in both variables therefore bounds the coefficient height of each conjugate of $b_w$ by $C_{\alpha,s}(n+1)H(P)3^w$. If $b_w\ne0$, the norm polynomial
$$
 Q_w(t)=4^{ds}\!\prod_{\sigma:\mathbb Q(\alpha)\hookrightarrow\mathbb C}
     \sigma(T_{\alpha,s}D_s^1(w)b_w)(t/4)
$$
is a **nonzero integer polynomial** of degree $\le ds$. It has log-height at most $d h_s n+dV_s w+o_{\alpha,s}(n)$. Use (2) only at the real embedding and bound the other conjugates at $Y=\pi/4$ using the coefficient bound. This gives
$$
 \log |Q_w(\pi)|\le (d h_s-1)n+(d V_s+\log20)w+o_{\alpha,s}(n).
$$

For every nonzero polynomial $Q\in\mathbb Z[t]$ of degree at most a fixed $D\ge2$, Waldschmidt's Corollary 3.2 gives $\log|Q(\pi)|\ge -E_D\log\max(16,H(Q))-O_D(1)$. Its published measure, based on earlier work of Fel’dman and Cijsouw, is $2^{40}D(\log H+D\log D)(1+\log D)$; our $E_D$ is larger. The fixed-degree terms and finite height floor are harmless here. [M. Waldschmidt, *Transcendence measures for exponentials and logarithms*, J. Austral. Math. Soc. A 25 (1978), Corollary 3.2, p. 452](https://doi.org/10.1017/S1446788700021431)

These two inequalities would imply
$$
 1\le U_s h_s+(U_s V_s+\log20)w/n+o_{\alpha,s}(1)
     <1/4+1/4+o_{\alpha,s}(1)
$$
for $w\le\lfloor\tau_s n\rfloor$. Consequently all of the $b_w$ vanish, uniformly for every allowed form and all large $n$. The asymptotic rates follow from $H_s=\log s+O(1)$ and the expressions for $N_s,E_{ds}$. This proves (1).

## A longer contact along a subsequence

A different uniform-exponent theorem removes one logarithm in $s$ at the cost of an unspecified subsequence of indices. Fix the same $d,s$ and $h_s$, put $D=ds$ and set
$$
 U_s^*=d(1+4D),\qquad \tau_s^*=1/(4(U_s^*V_s+\log20)).
$$
For every sufficiently large fixed $s$, there are unbounded $n$ along which (1) holds through $\lfloor\tau_s^*n\rfloor$ for **every** allowed form at that index. Thus $\tau_s^*\asymp_d 1/(s\log s)$ on this subsequence. Its indices may depend on $d,s$; no prescribed congruence class of $n$ is asserted.

Indeed the uniform polynomial approximation exponent of the transcendental real number $\pi$ in degree $D\ge2$ is at most $2D-1$. There are consequently unbounded heights $H$ for which no nonzero integer polynomial $Q$ of degree $\le D$ and height $\le H$ satisfies $0<|Q(\pi)|\le H^{-2D}$. [Davenport and Schmidt, *Approximation to real numbers by algebraic integers*, 1969, Theorem 2b](https://doi.org/10.4064/aa-15-4-393-416) · [Poëls, *On uniform polynomial approximation*, 2024, (1.2) and definition](https://doi.org/10.5802/jep.265)

For those heights select $n=\lfloor\log H/(2d(h_s+V_s\tau_s^*))\rfloor$. At every $w\le\tau_s^* n$ the preceding norm polynomial, if nonzero, has height $\le H^{1/2+o(1)}\le H$. Moreover the bound on its value gives
$$
 \frac{1}{n}\log\big(|Q_w(\pi)|H^{2D}\big)
 \le -1+U_s^*h_s+(U_s^*V_s+\log20)\tau_s^*+o(1)<0
$$
for $U_s^*h_s<1/4$ and large $n$. This contradicts the choice of $H$. The index selection is uniform in $w$ and in the form. It does not give an improved estimate for arbitrary large $n$.

## An unconditional height lower bound when the Catalan variable is absent

In the actual three-variable system, adjoining $X$ strictly lowers the proven attainable height exponent at large $s$. Put
$$
 T_s^0=1/[4((1+E_s)V_s+\log20)].
$$
For every sufficiently large fixed $s$ and $0<h<T_s^0/(2s)$, there is, at all sufficiently large $n$, **no nonzero matched polynomial independent of $X$** with height $\le e^{hn}$. Thus the least height among nonzero forms in $\mathbb Z[y,Z,K]$ has lower exponential rate at least $T_s^0/(2s)\asymp1/(s^2\log^2s)$, with the least height interpreted as infinity for an empty lattice. This exceeds the three-variable existence rate $h_s\asymp\log(s)/s^3$ at large $s$.

For the proof, if $P$ is independent of $X$, its endpoint-family coefficients $b_w(Y)$ are rational polynomials. The proof of (1) can take $d=1$, $U_s=1+E_s$, and $\tau_s=T_s^0$ **without any hypothesis on $G$**, since $\alpha$ never occurs. The assumed $h$ satisfies $(1+E_s)h<1/4$. Remove any common power of $y$ before invoking this argument; it preserves the origin matching and the centered height, and gives $W=P(0,Z,K)\ne0$. At primes $p\equiv1\bmod 4$ with $2s+2<p<T_s^0 n/s$, the [first return identity (R2)](return.md) at residual order zero gives
$$
 W(Y+w,cw)=0\pmod p,\qquad c=-1/32 .
$$
Only the rows of orders $ap$ for $0\le a\le s$ enter: the two new coordinate slots have $w$-degree one. A fixed $s$-dependent integer clears all denominators in this substitution. Its resulting integer coefficients have absolute values $O_s(e^{hn})$. The product of the indicated primes has log-rate $T_s^0/(2s)>h$. Each coefficient therefore vanishes over $\mathbb Q$. But $(Y,w)\mapsto(Y+w,cw)$ is invertible, contradicting $W\ne0$.

In fact a nonzero short form at the three-variable rate must involve at least two different powers of $X$. If $P=X^a Q(y,Z,K)$ then $f(0)=1$ makes matching equivalent to matching $Q$, and their coefficient heights agree. This selection result concerns dependence on $X$ **in the full form**. An endpoint can be independent of $X$ when its positive-$y$ coefficient rows involve $X$.
