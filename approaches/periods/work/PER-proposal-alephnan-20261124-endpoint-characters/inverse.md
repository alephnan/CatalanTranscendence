# Endpoint approximation and obstructions from other evaluation points

Let $n_k=(5^k-1)/2$, $m=2\cdot3^{j-1}$, $s=m+1$ and $S_j=1+X^{m/2}+X^m$. The [moving-degree criterion](cyclotomic.md) requires a short bivariate polynomial with Taylor contact and this endpoint residue. If only the small endpoint value and the residue are prescribed, the resulting condition characterizes transcendence for every real number. The Taylor equations also control evaluations at other rational arguments of the Catalan germ. Seven such arguments in the open centered interval give further quadratic exclusions. An explicit comparison function has a transcendental endpoint and a persistent dual obstruction arising from one of these arguments.

## Approximation with a prescribed monic residue

Fix a transcendental real $\alpha$, a positive real $L$ and one of the above degrees $m$. Set $h_m=5L/(5+m/2)$. There are unbounded selected indices $n=n_k$ such that **every** monic residue of degree $m$ over $\mathbb F_5$ has a monic integral representative $W$ satisfying
$$
 \log H(W)\le (h_m+o(1))n,\qquad
 \log |W(\alpha)|\le -(L-h_m-o(1))n.                                      \tag{1}
$$
Here $H(W)$ is the maximum absolute coefficient, including the leading 1. The indices are common to all the residues at the given $m$.

Write $w=(1,\alpha,\ldots,\alpha^{m-1})$. Let the symmetric map $T_n$ act by $e^{Ln}$ on $\mathbb Rw$ and by 1 on its orthogonal complement. For each $h_m<h<L$ we claim
$$
 \lambda_1(T_n^{-1}\mathbb Z^m)\ge e^{-hn}
 \quad\text{at unbounded selected indices}.                                \tag{2}
$$
If this failed, at each sufficiently large selected index a nonzero integer vector $J$ would have $\|T_n^{-1}J\|_2<e^{-hn}$. Its perpendicular component has norm $<e^{-hn}$ and its parallel component has norm $<e^{(L-h)n}$. Writing $q=J_0$ and using $w_0=1$ gives, with constants depending on $w$,
$$
 0<|q|\ll e^{(L-h)n},\qquad
 \max_{1\le i<m}|q\alpha^i-J_i|\ll e^{-hn}.
$$
Indeed $q=0$ would make the parallel component's coefficient $O(e^{-hn})$ and hence the entire integral vector zero. For every sufficiently large $Q$, choose $k$ with $C e^{(L-h)n_k}\le Q<C e^{(L-h)n_{k+1}}$, where $C$ bounds the denominator constant. As $n_{k+1}=5n_k+2$, this gives $0<|q|\le Q$ and maximum error $\ll Q^{-h/(5(L-h))}$. The uniform simultaneous exponent for $\alpha,\ldots,\alpha^{m-1}$ would be at least $h/(5(L-h))$. Its upper bound for transcendental $\alpha$ is $1/\lceil(m-1)/2\rceil=2/m$, contradicting $h>h_m$. This proves (2). [Schleischitz, *On uniform approximation to successive powers of a real number*, equation (15), following Davenport, Schmidt and Laurent](https://arxiv.org/abs/1603.09236)

Apply Euclidean covering transference to $5T_n\mathbb Z^m$, whose dual is $T_n^{-1}\mathbb Z^m/5$. Equation (2) bounds its covering radius by $C_m e^{hn}$, also for every translate. Given any prescribed lower coefficients modulo five, choose an integral representative $z$ of this coset with $\|T_n(z-z_*)\|_2\le C_m e^{hn}$, where $z_*=-\alpha^m w/\|w\|_2^2$. Then $W=X^m+\sum_{i<m}z_i X^i$ has height at most $1+\|z_*\|_2+C_m e^{hn}$, and $|W(\alpha)|=|\langle z-z_*,w\rangle|\le C_m\|w\|_2 e^{-(L-h)n}$. Letting $h$ decrease to $h_m$ and successively choosing larger good indices proves (1). [Euclidean covering-radius transference, Theorem 2.1](https://www.cs.princeton.edu/courses/archive/spr08/cos598D/scribe12.pdf)

Consequently, for any fixed $L>0$, a real $\alpha$ is transcendental **if and only if** there are $m\to\infty$, $n=n_k\to\infty$, $m=o(n)$, and monic $W\equiv S_j\pmod5$ of degree $m$ with $\log H(W)=o(n)$ and $\limsup n^{-1}\log|W(\alpha)|\le-L$. In the forward direction choose $n$ sufficiently large at each successive $m$ in (1). Conversely $S_j$ is irreducible over $\mathbb F_5$, so every such monic $W$ is irreducible over $\mathbb Q$. A fixed minimal polynomial $A$ of $\alpha$ of degree $d<m$ would have a nonzero integral resultant with $W$. Writing $\mathcal M(A)$ for its Mahler measure, the conjugate product gives
$$
 1\le |\operatorname{Res}(A,W)|
 \le (m+1)^{d-1}H(W)^{d-1}\mathcal M(A)^m |W(\alpha)|=o(1).
$$
The forward implication supplies endpoint polynomials assuming transcendence. Extending them to short integral bivariate forms with exact Taylor contact is a further requirement of the [Catalan criterion](cyclotomic.md).

## Rational evaluations of the actual Catalan germ

Use $\lambda=19/12$, $M=\lfloor\lambda n\rfloor$, $f(u)=F(u/(2-u))$, $F(z)=\sum_{r\ge0}(-z)^r/(2r+1)^2$, $y=u-1$ and $x=3-\sqrt8$. For $0<u<2$ put
$$
 v=\frac{1-\sqrt{1-u/2}}{1+\sqrt{1-u/2}},\qquad
 A(v)=\frac{x(1+v)^2}{(1-xv)^2},\qquad
 \mathcal L(u)=\lambda\log(1/v)+\log A(v).
$$
Let $P$ be any matched form of bidegree at most $(n,s)$, with centered height $H$ and $P(0,X)\equiv S_j\pmod5$. Take any reduced rational $y=a/b\in(-1,1)$, $b>0$, $5\mid a$. Then $5\nmid b$, and
$$
 V(X)=b^nP(a/b,X)\in\mathbb Z[X],\qquad
 V\equiv b^n S_j\pmod5,\qquad H(V)\le(n+1)b^n H.                         \tag{3}
$$
At $u=1+a/b$, the disk estimate gives
$$
 |V(f(u))|\le (n+1)(s+1)H(4/3)^s b^n A(v)^{-n}v^M.                       \tag{4}
$$
Indeed the bounded holomorphic function $A(v)^nP(u(v)-1,f(u(v)))$ has a zero of order $M$ at zero. The same maximum-principle proof works at every $0<v<1$. [Uniform disk bound](cyclotomic.md)

Suppose $f(u)$ is algebraic of degree $d\ge2$ and $m>d$. The modular degree-loss argument gives $V(f(u))\ne0$, since $V$ has degree at most $m+1$ and its reduction is an irreducible of degree $m$ times a unit. A factor of degree $d<m$ would have to reduce to a constant, losing more degrees than $V$ loses. The same nonvanishing holds for a rational $f(u)$ of reduced denominator prime to 5, by evaluating (3) in $\mathbb F_5$. If the **whole** form has $X$-degree at most $m$, (3) forces $V$ to retain degree and covers every rational value. Imposing an equation only on the top coefficient at $y=0$ does not impose that equation at $y=a/b$.

For any such nonvanishing case, the resultant bound with (3) and (4) implies along $s=o(n)$, $m\to\infty$,
$$
 \liminf\frac{\log H}{n}\ \ge\ \frac{\mathcal L(1+a/b)}d-\log b.           \tag{5}
$$
Specifically, its logarithm gives $0\le d\log H+[d\log b-\mathcal L(1+a/b)]n+O_{a,b,f(u)}(s+\log(n+1))$. Thus the proposed subexponential-height diagonal would also exclude quadratic values of $F(1/(2b-1))$ for
$$
 b=6,11,16,21,26,31,36.                                                      \tag{6}
$$
These are exactly the additional rational centers in the indicated open interval with a positive quadratic margin in (5).

For completeness, write $c=b+a\ge1$. A nonzero eligible $a$ forces $b\ge6$. The function $\mathcal L(u)$ decreases with $v$ and hence with $u$, since its derivative with respect to $\log v$ is
$$
 -\lambda+\frac{2v}{1+v}+\frac{2xv}{1-xv}
 < -\lambda+\sqrt2<0.
$$
For real $B\ge1$ put $\Delta(B)=\mathcal L(1/B)-2\log B$. Substituting $B=(1+v)^2/(8v)$ gives the derivative of $\Delta$ with respect to $\log v$ as
$$
 (2-\lambda)-\frac{2v}{1+v}+\frac{2xv}{1-xv}>0 \quad(0<v\le x<1/5).
$$
Thus $\Delta$ decreases with $B$. If $c\ge2$, the quadratic margin is at most $\Delta(b/2)-2\log2\le\Delta(3)-2\log2<0$. If $c=1$, then $b\equiv1\pmod5$ and the margin is $\Delta(b)$. The inequalities $\Delta(36)>0>\Delta(41)$ prove (6). For $d\ge3$ no eligible nonzero center has a positive margin, since $\Delta(6)-\log6<0$. For degree one, the same progression $b\equiv1\pmod5$ has $v(1/b)\sim1/(8b)$, whence $\mathcal L(1/b)-\log b=(\lambda-1)\log b+O(1)>0$ for all sufficiently large $b$. The diagonal would exclude rational values of reduced denominator prime to 5 at each of those arguments. These are conditional consequences of lifting. The [rational replay](replay_inverse.py) certifies the strict comparisons by enclosing the square roots and raising to the twelfth power.

## A comparison with a transcendental endpoint and an exponentially short dual vector

The local lifting argument and the explicit disk bound $4/3$ allow an explicit comparison germ $g$ with an obstruction at $y=-5/6$. Write $u(v)=8v/(1+v)^2$, and put
$$
 D(v)=1-6v+v^2,\quad E(v)=1-46v+v^2,\quad
 h(v)=\frac{1-64v/63}{1-4v/7},\quad c=-\frac{98}{253161},\quad \eta=2^{-16}.
$$
Define its branch analytic at zero by
$$
 g(u(v))=h(v)+cv^2+\eta E(v)
 \left[D(v)\left(f(u(v))-1+\tfrac49v\right)+v^2\log(1-v/2)\right].       \tag{7}
$$
It has rational Taylor coefficients, $g(0)=1$ and $g'(0)=-1/18$. Indeed $u'(0)=8$ in the $v$-coordinate, $h'(0)=-4/9$, and the expression in brackets vanishes to order two. The ratio $|h|^2$ on $|v|=1$ is fractional-linear in $\Re v$, so its maximum occurs at one of $v=\pm1$ and $|h|\le127/99$. On the disk, $|D|\le8$, $|E|\le48$, $|\log(1-v/2)|\le\log2<1$ and $|f|<4/3$. These bounds give
$$
 |g|\le 127/99+|c|+48\eta\,[8(4/3+1+4/9)+1]<4/3.
$$

At the endpoint $v=x$ we have $D(x)=0$, $E(x)=-40x\ne0$. Hence $g(1)$ is algebraic plus a nonzero algebraic multiple of the real $\log(1-x/2)$. It is transcendental by Lindemann's theorem. [Theorem statement](https://encyclopediaofmath.org/wiki/Lindemann_theorem)

At $u=1/6$, the corresponding $v$ has $E(v)=0$. In $\mathbb Q[v]/(E)$ the image of $h$ is $10895/11007+(196/11007)v$. As $v^2=46v-1$, the chosen $c$ gives the rational value
$$
 \beta=g(1/6)=83561/84387,\qquad \beta\equiv3\pmod5.
$$

The same unrestricted residue lifts as in the [one-contact construction](trace.md) exist at every selected index for $g$. To see this, $v$ satisfies $v=(u/8)(1+v)^2$, so $v(u)\in u\mathbb Z[1/2][[u]]$. All terms contributing to (7) except the original $f$ and the logarithm have coefficients integral at 5. More explicitly, write $g=\eta E D f+R+\eta E v^2\log(1-v/2)$ with $R$ a 5-integral series. Through degrees $r<M<5^k$, the denominators from the logarithm contribute at most $5^{k-1}$ since its power-series coefficients are $-1/(j2^j)$, $j\ge1$. Thus $5^{2k}g$ is integral at 5 through the required rows, and its first nonzero reduction occurs at exactly $u^{n_k}$, since $5^{2k}f$ has this property and $\eta E D$ has unit constant term. The triangular one-contact pivots therefore apply unchanged. They give a matched form of $X$-degree one with constant endpoint congruent to 1. Multiplying by any degree-$m$ polynomial preserves contact and supplies the requested endpoint residue in degree $s=m+1$, also with the exact top endpoint equation.

Nevertheless, put $B=84387$. For every matched $P$ with the prescribed residue, the number $6^n B^sP(-5/6,\beta)$ is an integer congruent to $6^nB^s S_j(3)\ne0\pmod5$. Applying (4) to $g$ at this center forces every sequence with $s=o(n)$ to satisfy
$$
 \liminf\frac{\log H(P)}n\ge\mathcal L(1/6)-\log6>5/2.                     \tag{8}
$$
The same obstruction has a direct representative in the [transposed jet test](trace.md). Let $A_g$ be the rational value-matching matrix in the centered monomials $y^iX^a$ and form the integer vector
$$
 J_{i,a}=6^n(-5/6)^i B^s\beta^a,\qquad 0\le i\le n,\ 0\le a\le s .
$$
Its reduction is supported on the endpoint row and pairs nontrivially with $S_j$. For every real unit coefficient vector in $\ker A_g$, evaluation at $(-5/6,\beta)$ obeys (4) with $H\le1$, including the indicated $6^n$ clearing factor. Taking the supremum and including $B^s$ gives
$$
 \operatorname{dist}(J,\operatorname{im} A_g^{\mathsf T})
 \le \exp\big[-(\mathcal L(1/6)-\log6)n+o(n)\big]\quad (s=o(n)).
$$
Dividing by 5 gives an admissible representative of a nontrivial dual character. Thus these shared local and analytic properties, including full unrestricted attainability of $S_j$, permit persistent obstructions even at a transcendental endpoint. Any inverse argument for the actual Catalan matching matrix must use further information about its germ. The height of a short Taylor lift on the Catalan diagonal remains open.

## Preserving an arbitrary finite Taylor prefix

For any $R\ge1$ and $\varepsilon>0$, the comparison germ can also satisfy $g-f=O(u^R)$ and $\|g(u(v))-f(u(v))\|_{|v|\le1}<\varepsilon$, while retaining the properties used in (8). The rational value at $u=1/6$ may depend on $R$ and $\varepsilon$. In particular a finite list of exact Taylor coefficients and arbitrarily accurate uniform control of the function on the disk still allow the obstruction.

Write $f_*(v)=f(u(v))$ and let $T$ be its Taylor polynomial through degree $R-1$. The [boundary formula](cyclotomic.md) gives continuity on the closed disk, including the limits at $v=1,-1$. The same 100 interval estimates and its bound for larger radii give $\|f_*\|\le1331/1000<4/3$, using the stricter squared bound checked in the [replay](replay_inverse.py). We may increase $R$ to at least two, preserving both starting coefficients. Choose the approximation tolerance below this explicit gap and below $\varepsilon$. The function $(f_*-T)/v^R$ extends continuously to the closed disk and is holomorphic inside. It can be uniformly approximated by a polynomial with coefficients in $\mathbb Z_{(5)}$. To obtain one, dilate $v$ to $rv$, $r<1$ close to 1, truncate its convergent Taylor series, then approximate the finitely many real coefficients by dyadic rationals. Thus $p=T+v^R p_0$, with $p_0\in\mathbb Z_{(5)}[v]$, can approximate $f_*$ as closely as desired.

Let $w=23-4\sqrt{33}$, the root of $E$ in $(0,1)$, and $w'=w^{-1}>1$ its conjugate. Choose a rational $\beta\equiv3\pmod5$ arbitrarily close to $p(w)$ by using $3+5\mathbb Z[1/2]$. For $N>R$ let $a_N,b_N$ be the unique solution of
$$
 a_N w^R+b_N w^N=\beta-p(w),\qquad
 a_N (w')^R+b_N (w')^N=\beta-p(w').
$$
Galois symmetry gives $a_N,b_N\in\mathbb Q$. As $N\to\infty$, $a_N\to(\beta-p(w))/w^R$ and $b_N\to0$, by eliminating $b_N$ and using $w/w'<1$. First choose $\beta$ so that this first limit is arbitrarily small, then take $N-R\equiv1\pmod6$ sufficiently large. This makes both corrections arbitrarily small on the disk, irrespective of the size of $p(w')$.

There is simultaneous control at 5. In the integral basis $1,v$ of the order $\mathbb Z[v]/(E)$, multiplication by $v$ has determinant 1. Modulo 5, $v^2-v+1=0$ gives $v^3=-1$ and $v^6=1$. Hence the columns $v^R,v^N$ have determinant 1 modulo 5, by removing the common factor $v^R$ and using $v^{N-R}=v$ modulo 5. Applying their inverse matrix to the remainder of $\beta-p$ shows that the 5-adic valuations of $a_N,b_N$ are bounded below by the minimum of 0 and the coefficient valuations of $T$.

For a sufficiently small positive dyadic unit $\eta$ at 5, put
$$
 g(u(v))=p(v)+a_N v^R+b_N v^N
       +\eta E(v)\big[D(v)(f_*(v)-T(v))+v^R\log(1-v/2)\big].
$$
The last bracket is bounded on the closed disk. The successive choices above give the required uniform accuracy, bound $4/3$ and Taylor prefix. The endpoint is again algebraic plus a nonzero algebraic multiple of $\log(1-x/2)$. At $u=1/6$ the value is exactly the rational $\beta$, with nonzero pairing with every $S_j$. The proof of (8) applies with the reduced denominator of this $\beta$ in place of 84387.

Finally fix $k$. Composition between the local coordinates $u$ and $v$ uses 5-integral power series with unit linear coefficients, so it preserves the order of the first nonzero coefficient modulo 5 and integrality of a scaled prefix. If $n_k\ge R$, every coefficient of $5^{2k}T$ is divisible by 5. The determinant bound shows the same for $5^{2k}a_N$ and $5^{2k}b_N$. The first surviving term in the scaled germ therefore comes from the unit multiple $\eta E D f_*$ at order $n_k$, exactly as in (7). If $n_k<R$, the first surviving term agrees with that of $f_*$ by exact prefix matching. When $R\ge M$ this also gives integrality of every required scaled row. When $n_k<R<M$, $5^{2k}T$ is integral through its whole degree, so the corrections are integral after the same scaling. The logarithm has the previously proved denominator bound in all cases. This proves unrestricted attainability at every selected index for each comparison germ.

Run the exact checks from the repository root with `python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_inverse.py`.
