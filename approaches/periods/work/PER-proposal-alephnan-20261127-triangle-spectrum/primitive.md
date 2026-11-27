# Primitive height and the resultant for total shifts larger than the matrix order

Use $m=h+k$, the monic $M$ and the positive-leading primitive $P=AM$ in [equation (1)](spectrum.md). Fix $n\ge1$ and nonnegative integers $h,k$. For an odd prime $p$, write $\epsilon=\chi_{-4}(p)=(-1)^{(p-1)/2}$ and use $v_p(p)=1$.

## 1. A prime interval for unequal shifts

**Lemma.** Set $l=\min(h,k)$ and $v=\max(h,k)$. At every prime $p>11$ satisfying

$$
 \max\{v+n,2(l+n)\}<p<m,
 \tag{8}
$$

we have $v_p(A)=2n$. More precisely, with $j=1$ when $k=v$ and $j=0$ otherwise,

$$
 p^{2n}M(Y/p^2)\equiv
 \big(Y-(1-2j)\,5\epsilon/6\big)^n\pmod p .
 \tag{9}
$$

The interval is empty at equal shifts. The larger exponent is strictly between $p/2$ and $p-n$, the smaller is less than $p/2-n$, and $p<m\le m+2n-2<2p$. In the beta product for $\det V$, the mass $(1/2)_h(1/2)_k/m!$ is a unit at $p$. Exactly one half-factorial contributes one power of $p$, and $m!$ contributes one. All factors $i!$, $(h+1/2)_i$, $(k+1/2)_i$ for $0\le i<n$ are units and the factors in $(m+1)_{n+i-1}$ lie strictly between $p$ and $2p$. Thus $\det V$ is a unit. [Beta determinant, equation (5)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)

Put $N_p=(p-1)/2$. The two-digit congruence of #42, equations (1)–(2) with $Q=1$, gives

$$
 \sum_{i<2p}(p^2a_i+b_iY)z^i
 \equiv(1-z)^{N_p}\big(\epsilon a_0+b_0Y+
                (\epsilon a_1+b_1Y)z^p\big)\pmod{p,z^{2p}} .
$$

Multiply by $(1-z)^k$. Since $k+N_p=jp+e$ with $0\le e<p$, the right side has the factor $(1-z)^e(1-z^p)^j$ in place of $(1-z)^{N_p}$. A weighted matrix entry, up to the common sign $(-1)^k$, is the coefficient of $z^{m+i+i'}$, where $0\le i,i'<n$. All these degrees lie in $[p,2p)$. Each entry is therefore a scalar multiple modulo $p$ of

$$
 \epsilon(a_1-ja_0)+(b_1-jb_0)Y=-5\epsilon/12+(1/2-j)Y.
$$

Zero scalars are allowed. The determinant of the slope matrix is the unit $\det V$, so dividing by it gives the monic power (9). The scaled coefficients are integral at $p$, and the scaled constant coefficient is a unit. Hence the constant coefficient of $M$ has valuation $-2n$ and every coefficient has valuation at least $-2n$. Clearing the coefficients of a monic polynomial gives its primitive leading coefficient. This proves the lemma. [Two-digit congruence and its hypotheses, §1](../PER-proposal-heavy-diagonal-crossed-pencil/block-strips.md)

## 2. Three disjoint contributions to $A$

Assume $m\to\infty$, $n=o(m)$, and $h/m\to x\in[0,1]$. Write $u=\min(x,1-x)$, $y_+=\max(y,0)$ and

$$
 B(x)=2\left[\min(u,1-2u)+\frac{(5u-2)_+}{3}
                       +(2x-4/3)_+\right].
$$

Then
$$
                 \liminf\frac{\log A}{nm}\ge B(x).          \tag{10}
$$

The following three prime intervals contribute $2n$ to $v_p(A)$ per prime. The endpoints in the middle column are divided by $m$ and indicate the limits. An interval of nonpositive width contributes zero.

| Finite interval | Limiting interval | Justification |
| --- | --- | --- |
| $\max(v+n,2(l+n))<p<m$ | $(\max(1-u,2u),1)$ | Equation (9) for $p>11$. |
| $2(v+n)/3<p<l$ | $(2(1-u)/3,u)$ | The [bulk-strip lemma of #42, equations (1)–(2)](../PER-proposal-heavy-diagonal-crossed-pencil/bulk-strip.md), for $p>131$. Its finite statement allows unequal shifts. |
| $4(m+2n)/3<p<2h$ | $(4/3,2x)$ | In [#30, equations (3)–(5)](../PER-proposal-triangle-terminal-residue/proof.md), $r=n$, $s=0$ and the plateau multiplicity is $n$ since $\lfloor3p/4\rfloor\ge m+2n$. Apply the full-valuation case for $p\ge7$. |

The second interval is below $l$, the first above $v$, and the third above $m$. For each positive-width interval take fixed proportional interior endpoints and use the prime number theorem $\sum_{p\le z}\log p=z+o(z)$. Let the interior endpoints tend to the limiting ones. This works when $n$ is fixed as well as when it grows. It proves (10) without a prime number theorem in shrinking relative intervals. [Prime number theorem, Tao, Theorem 1 and partial summation](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/)

## 3. Consequence for the quadratic test and the actual conjugates

**Theorem 3.** For every sequence with $m\to\infty$, $n=o(m)$, and every fixed integer $d\ge2$,

$$
 \big(P(G)\|P\|_1^{\,d-1}\big)^{1/n}\ \longrightarrow\ +\infty .
 \tag{11}
$$

For $x>0$ along a convergent slope, [Theorem 2](spectrum.md) gives $\log M(G)/(nm)\to-I(x)$ because $M(G)=\prod_i\lambda_i$. As $\|P\|_1\ge A\ge1$, the lower logarithmic rate for the score is $dB(x)-I(x)$. For $0<x<1/4$ this is at least $2dx>0$. For $1/4\le x\le1$ one has the uniform margin

$$
                       2B(x)-I(x)>1/2 .                    \tag{12}
$$

Indeed $I$ is convex on this interval, and $B$ is linear between the breakpoints in the table. Thus a lower bound on each piece follows from its two endpoints. The last row gives rational lower bounds using natural logarithms, rounded down at three decimal places. The exact log series and remainder are checked in the [replay](replay.py).

| $x$ | $1/4$ | $1/3$ | $2/5$ | $1/2$ | $3/5$ | $2/3$ | $1$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lower bound for $2B-I$ | $1$ | $1.315$ | $0.745$ | $0.522$ | $0.526$ | $0.949$ | $1.280$ |

If $x=0$, $k/(h+n)\to\infty$ and (5) makes $P(G)^{1/n}$ tend to infinity before the norm is included. Every subsequence of slopes has a convergent further subsequence. These cases prove (11) even for oscillating shifts.

**Actual resultant.** Suppose conditionally that $G$ has degree $d\ge2$ over $\mathbb Q$. Let $T(X)=c\prod_{i=1}^d(X-\alpha_i)$ be its primitive minimal polynomial with $c>0$ and $\alpha_1=G$. Since $P(G)>0$ and $T$ is irreducible, $\operatorname{Res}(T,P)\ne0$. Its absolute value is $c^n\prod_i|P(\alpha_i)|$.

* For $1/4\le x\le1$ all roots of $M$ tend to $G$. Every $\alpha_i\ne G$ then satisfies $|M(\alpha_i)|^{1/n}\to|\alpha_i-G|>0$. The real factor contributes the exact rate $-I(x)$, including zero at the boundary. Consequently $\log|\operatorname{Res}(T,P)|/(nm)=d\log A/(nm)-I(x)+o(1)$, with lower limit greater than $1/2$ by (12).
* For $0<x<1/4$ all roots tend to $G-F(x)$. If this point differs from every conjugate, the monic factors have nonzero finite $n$th-root limits. The lower resultant rate is then at least $dB(x)>0$.
* For $x=0$ every fixed conjugate is in a compact set to which (5) applies. The $n$th root of the absolute resultant tends to infinity.

Thus for any given hypothetical $T$, the only limiting slopes in the superlinear weight regime at which cancellation at another conjugate could defeat these estimates solve $F(x)=G-\alpha_i$ for a real $\alpha_i<G$. By strict monotonicity and the range of $F$ there is exactly one such $x\in(0,1/4)$ per distinct smaller real conjugate. The exceptional set has size at most $d-1$, at most one for degree two. This is a necessary condition for this attack. The speed of approximation at any exceptional conjugate, and hence its signed contribution, remains open. [Fixed-degree resultant framework, DET-0001](../../../determinants/README.md)

The remaining slope and the size of the required cancellation are explicit. For such an $\alpha$ set $c_\alpha=\operatorname{sech}^2(2(G-\alpha)/\pi)$. Solving (2) of the [density proof](spectrum.md) gives

$$
 x_\alpha=\left(\frac{\sqrt{c_\alpha^2+8c_\alpha}-c_\alpha}{4}\right)^2 .
$$

If $h/m\to x_\alpha$, every conjugate other than $\alpha$ stays a fixed positive distance from the limiting roots. Thus the logarithm of the absolute resultant divided by $nm$ equals

$$
 d\,\frac{\log A}{nm}+
 \frac1{nm}\sum_{i=1}^n\log|\lambda_i-F(x_\alpha)|+o(1).
$$

For this rate to tend to zero along a subsequence, the upper limit of the sum term on that subsequence must be at most $-dB(x_\alpha)=-2d x_\alpha$. Root convergence in (6) alone gives no such exponential estimate.
