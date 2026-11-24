# A quadratic argument survives the lower contact ratios

For each of the three $(p,\lambda)$ in the [lower-contact criterion](low-contact.md), put
$$
 Y=\sqrt{p/(p-1)},\qquad K=\mathbb Q(Y),\qquad u_-=1-Y<0,
 \qquad v_- = \frac{1-\sqrt{1-u_-/2}}{1+\sqrt{1-u_-/2}}<0.
$$
The point $y=-Y$ is integral at every prime over $p$ and reduces to zero, since $(p-1)Y^2=p$. Its other real conjugate is $Y>1$. Define
$$
 A(v)=\frac{x(1+v)^2}{(1-xv)^2},\qquad
 \Gamma=\lambda\log(1/|v_-|)+\log A(v_-)-\log Y-\log(p-1),
 \qquad x=3-\sqrt8 .
$$
In each case $\Gamma>1/20$. The [rational replay](replay_low_contact.py) encloses the radicals and proves this strict lower bound by integer powers.

| $p$ | $\lambda$ | $\Gamma$, approximately |
|---:|---:|---:|
| 41 | $7/8$ | $0.19431$ |
| 5 | $4/5$ | $0.10168$ |
| 5 | $19/24$ | $0.06630$ |

## A further necessary consequence of a short mixed lift

Write $m=2\cdot3^{j-1}$ and let the entire integral form $P$ have bidegree at most $(n,m)$, contact at least $M=\lfloor\lambda n\rfloor$ and endpoint reduction $S_j$. If $\beta=f(u_-)\in K$, every sequence of such forms with $m\to\infty$ and $m=o(n)$ has
$$
 \liminf \frac{\log H(P)}n\ge \frac{\Gamma}{2}.                            \tag{1}
$$
Thus a successful diagonal would also establish $f(1-Y)\notin K$. At $p=5$ this excludes membership in $\mathbb Q(\sqrt5)$ of a specific expression in $\pi$ and $\log((1+\sqrt5)/2)$. [Golden-ratio evaluation](golden-period.md)

For nonvanishing, reduce $P(-Y,X)$ at a prime $\mathfrak p$ over $p$. Every coefficient is integral there and the reduction is precisely $S_j$, of full degree $m$. If $\beta$ is integral there, its residue lies in a field of degree at most two over $\mathbb F_p$, while $S_j$ is irreducible of degree $m>2$ eventually. If $v_{\mathfrak p}(\beta)<0$, the leading coefficient is a unit and dominates all lower terms at $\beta$. This proves $P(-Y,\beta)\ne0$ for all sufficiently large $m$.

Choose a fixed positive integer $B$ for which $B\beta$ is an algebraic integer. Put $D_n=(p-1)^{\lceil n/2\rceil}$. Then $D_n B^mP(-Y,\beta)$ is an algebraic integer, since $D_n Y^i$ is integral for $0\le i\le n$, by splitting into even and odd powers and using $(p-1)Y=\sqrt{p(p-1)}$. Write $\beta'$ for the conjugate under $Y\mapsto-Y$. At the conjugate of $-Y$, the elementary height bound is
$$
 |P(Y,\beta')|\le(n+1)(m+1)H(P)Y^n\max(1,|\beta'|)^m.
$$
At the matched argument the [disk estimate](cyclotomic.md) gives
$$
 |P(-Y,\beta)|\le(n+1)(m+1)H(P)(4/3)^m A(v_-)^{-n}|v_-|^M.
$$
The positive absolute norm is at least one. Multiplying these inequalities and $D_n^2B^{2m}$ gives $0\le2\log H(P)-\Gamma n+O_{p,\beta}(m+\log(n+1))$, proving (1). The Taylor estimate uses the analytic value of $f$ only at $u_-$. The other estimate bounds the ordinary polynomial value at its algebraic conjugate.

## A short dual vector of quadratic recurrence type

There is an explicit comparison germ with rational Taylor coefficients, the same two starting coefficients as $f$, a transcendental value at $u=1$, and $g(u_-)=0$. It exhibits a dual that lies beyond the rational recurrences excluded by the [free-column test](low-contact.md). In the variable $u=8v/(1+v)^2$ put
$$
 D(v)=1-6v+v^2,\quad E_p(v)=(p-1)D(v)^2-p(1+v)^4,
 \quad c_p=158/9-16p.
$$
Use
$$
 g(u(v))=-E_p(v)\,[D(v)(1+c_p v)+v^2\log(1-v/2)].
$$
It is bounded on the conformal disk by a constant depending only on $p$, which contributes $e^{o(n)}$ when raised to $m=o(n)$. The identities $E_p(0)=-1$, $E_p'(0)=12-16p$ give $g(0)=1$ and $g'(0)=-1/18$ in the $u$ coordinate. The polynomial $E_p(v)$ is $(1+v)^4[(p-1)(u-1)^2-p]$, so $g(u_-)=0$. At $v=x$ we have $D(x)=0$, $E_p(x)=-p(1+x)^4$, hence $g(1)$ is a nonzero algebraic multiple of $\log(1-x/2)$ and is transcendental by Lindemann's theorem. All endpoint residues are attainable for this germ through the universal free columns.

In $K$ the positive unit $e=2p-1+2\sqrt{p(p-1)}$ has conjugate $e^{-1}$. With $D_n$ as above and a nonnegative integer $h$, define
$$
 J_{i,0}=D_n\operatorname{Tr}_{K/\mathbb Q}\big(e^h(-Y)^i\big),\qquad
 J_{i,a}=0\ (a>0).
$$
These entries are integers. In the residue field above $p$, both $e,e^{-1}$ equal $-1$ and both $Y,-Y$ vanish. Thus each $J_{i,0}$ for $i>0$ is zero modulo $p$ and $J_{0,0}\equiv2D_n(-1)^h\not\equiv0\pmod p$. The endpoint character pairs with $S_j(0)=1$. The column obeys the quadratic recurrence $(p-1)J_{i+2,0}=pJ_{i,0}$.

For any real unit vector of coefficients in the comparison matching kernel, the pairing with $J$ is $D_n[e^hP(-Y,0)+e^{-h}P(Y,0)]$. The two evaluations satisfy the same upper estimates as above with $H(P)\le1$ and $4/3$ replaced by the fixed disk bound for $g$. Choose the nearest integer $h$ to $n[\lambda\log(1/|v_-|)+\log A(v_-)+\log Y]/(2\log e)$. Taking a supremum over the kernel gives
$$
 \operatorname{dist}(J,\operatorname{im} A_g^{\mathsf T})
 \le \exp[-\Gamma n/2+o(n)].
$$
Thus $J/p$ is an exponentially short representative of an endpoint character despite the transcendental endpoint and the exclusion of all the rational recurrence supports above. This actual dual is for the comparison matrix $A_g$. The membership of $f(1-Y)$ in $K$ for the Catalan germ remains undecided here. Algebraic-integer arguments of higher degree yield an obstruction at every fixed prime and positive contact ratio. [Eisenstein arguments](eisenstein-centers.md)
