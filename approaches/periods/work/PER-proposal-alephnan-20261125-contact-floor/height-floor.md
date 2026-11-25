# Every nonzero endpoint has a growing-degree height cost

Keep the hypotheses and notation of [the singular fiber theorem](singular-fiber.md): $M=o(n)$, $R=M^2/n\to\infty$, $m=\max(1,\deg_X P)$, $H=H(P)\ge1$, $b=1+\log H$, $L=1+\log(m+1)$ and $W=P(0,X)\ne0$. The coefficients of $P$ are integers in the $y^iX^a$ basis. There is no restriction on the residues, repeated factors or degrees of the endpoints and no algebraicity assumption on $G$.

**Theorem.** Uniformly over such forms there is an absolute constant $C$ with
$$
                       R\le C m^2 L^2 (1+\log H)                              \tag{1}
$$
at all sufficiently large indices. Thus for each fixed auxiliary degree every nonzero-endpoint sequence has $\liminf (\log H)/R>0$. A bounded-height sequence must have $m(1+\log(m+1))\gg\sqrt R$, in particular $m\gg\sqrt R/\log(2+R)$. This also applies when $R=o(\log n)$. The second logarithmic factor in (1) allows arbitrarily repeated endpoint factors; the previous theorem gives a sharper bound when the fiber has no singularity. The statement makes no claim of optimality for the dependence on $m$.

## Distance to the nearest root at its own multiplicity

By formula (3) of [the center jet estimate](singular-fiber.md), the genuine $E(y)=P(y,f(1+y))$ has
$$
 |[y^k]E(y)|\le H\exp[-R/3+C_0(m+k+1)]\quad(k\ge0).                       \tag{2}
$$
A nonzero constant $W$ already gives (1) by $|W(G)|\ge1$. Otherwise choose a nearest complex root $\alpha$ of $W$ to $G$ and let $\delta=|G-\alpha|$. If $\delta\ge1/128$ then $|W(G)|\ge128^{-m}$ by its leading integer coefficient and the product over roots; this also suffices. Henceforth $\delta<1/128$. In particular $0<|\alpha|<31/32$ since $8/9<G<15/16$.

Let $A\in\mathbb Z[X]$ be the primitive minimal polynomial of this moving $\alpha$, $d=\deg A$, and $e=\operatorname{ord}_\alpha W$. By separability $A^e\mid W$ and $de\le m$. Write $h=b+L$. The Mahler measure argument in the preceding theorem yields $\log\mathcal M(A)\le h/e$. There is also a bound independent of $m$,
$$
                                  e\ll b.                                    \tag{3}
$$
Indeed strip the exact power of $X$ in $W$ to obtain $W_0$ with $|W_0(0)|\ge1$. At $r=63/64$, the maximum of $|W_0|$ on $|X|=r$ is at most $H/(1-r)$. Divide out the $e$ disk Blaschke factors at $\alpha$. At zero each has modulus $|\alpha|/r\le62/63$. The maximum principle gives $1\le (62/63)^e H/(1-r)$, proving (3) also for a nonreal $\alpha$.

For every other root $\beta\ne\alpha$ counted with multiplicity, $|G-\beta|\ge|\alpha-\beta|/2$ by the nearest-root choice and the triangle inequality. It follows that
$$
 |W(G)|\ge 2^{-m}\delta^e|W^{[e]}(\alpha)|,
 \qquad W^{[e]}=W^{(e)}/e!.
$$
Here $W^{[e]}(\alpha)\ne0$. The integer resultant $\operatorname{Res}(A,W^{[e]})$ is nonzero. Since $W^{[e]}$ has length at most $(m+1)H\binom me$ and degree at most $m$, its other conjugate values and leading-coefficient power give
$$
 -\log |W^{[e]}(\alpha)|\le (m/e+d)h+C_1deL.
$$
For example this follows by bounding $\max(1,|\sigma\alpha|)^m$ in the resultant product and using $\binom me\le m^e$. Together with (2), $de\le m$ and $h=b+L$ this gives
$$
 e\log \delta\le -R/3+C_2 U,\qquad U=(m/e+d+1)h+mL .                        \tag{4}
$$
We use $\log0=-\infty$ if $\alpha=G$.

## The first nonzero tangent at a moving algebraic root

Write $P_i(X)=[y^i]P(y,X)$. Take the least total order $j$ of a nonzero coefficient of $P(y,\alpha+Z)$ at $(y,Z)=(0,0)$. Then $1\le j\le e$ because $P_0=W$. The polynomial
$$
 B_j(X,T)=\sum_{a=0}^j 4^{j-a}P_{j-a}^{[a]}(X)(T-4X)^a
 \quad\in\mathbb Z[X,T]                                                       \tag{5}
$$
has $X$-degree at most $m$ and $T$-degree at most $j$. The specialization $B_j(\alpha,T)$ is nonzero because the powers of $T-4\alpha$ are independent and at least one corresponding partial coefficient survives. Thus $C_j(T)=\operatorname{Res}_X(A,B_j)\in\mathbb Z[T]$ is nonzero of degree at most $dj\le de\le m$.

For $Z_0=(m/e+d)h+djL$ one has, with absolute constants,
$$
 \log\max(16,H(C_j))\le C_3 Z_0,\qquad
 \log |C_j(\pi)|\le \log|B_j(\alpha,\pi)|+ C_3 Z_0.                           \tag{6}
$$
To see this take arbitrary complex $x$ and $|T|\le4$. Termwise in (5), $|P_{j-a}^{[a]}(x)|\le(m+1)H\,m^a\max(1,|x|)^{m-a}$, omitting identically zero derivatives. Also $|T-4x|\le8\max(1,|x|)$. Consequently $|B_j(x,T)|\le\exp[h+C_4jL]\max(1,|x|)^m$. Use the root formula for $C_j$: its leading-coefficient power is at most $|\operatorname{lc} A|^m$, and the Mahler factor costs at most $mh/e$. Bound all $d$ conjugates for the first bound, using Cauchy on $|T|=1$ for coefficient height; retain the distinguished value for the second. Waldschmidt's polynomial measure for $\pi$ as quoted in the preceding theorem, with degree bound $\max(2,dj)$, now gives
$$
                    -\log |B_j(\alpha,\pi)|\le C_5 dj L Z_0.                  \tag{7}
$$
Indeed the additive term $(dj)\log(dj+1)$ in that measure is absorbed by $Z_0$. In particular (7) applies at moving degrees and moving coefficient fields.

To bound the same quantity from above, use the complex germ
$$
 f_\alpha(y)=f(1+y)+(\alpha-G)(1-y).
$$
Its value and derivative at zero are $\alpha$ and $\pi/4-\alpha$. The choice of $j$ means that the $j$th Taylor coefficient of $P(y,f_\alpha(y))$ is exactly $4^{-j}B_j(\alpha,\pi)$: terms of lower total order vanish, and at order $j$ only the tangent enters. Fix $0<r_0\le1/32$ small enough that $|f(1+y)|\le31/32$ on $|y|\le r_0$, possible since $G<15/16$. As $\delta<1/128$, both germs then have modulus less than one. Factoring the difference of each positive power in $P$ and summing gives
$$
 \sup_{|y|\le r_0}|P(y,f_\alpha(y))-P(y,f(1+y))|\le C_6 m^2 H\delta.
$$
The scalar $y$-powers sum to at most $(1-r_0)^{-1}$. Cauchy's inequality and (2), with $j\le e\le m$, give
$$
 |B_j(\alpha,\pi)|\le \exp\{C_7(b+m)\}\,(e^{-R/3}+\delta)
            \le \exp[-R/(3e)+C_8(b+m+U/e)]                                \tag{8}
$$
by (4). This estimate does not require the nearest root to be real or distinct from $G$.

Combining (7) and (8) yields $R\ll e(b+m)+U+e\,djL((m/e+d)h+djL)$. Since $de\le m$ and $dj\le m$, its last term is at most $2m^2Lh+em^2L^2$. Now $h=b+L\le2bL$ and (3) bounds $e$ by an absolute multiple of $b$. These inequalities also control $e(b+m)+U$ and prove (1).
