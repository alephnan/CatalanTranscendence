# Sparse matching and the integral lifting condition

Keep the centered bidegree, height, endpoint $W$, and Taylor order $M$ of the [transfer theorem](transfer.md). All forms here have integer coefficients. Write $R=M^2/n$.

## One sequence sufficient for all algebraic degrees

Assume $n\to\infty$, $M=o(n)$, and $R\to\infty$. Set $m=2\cdot3^{j-1}$ with $j\to\infty$ and $m=o(R)$. Let
$$
 S_j(X)=1+X^{m/2}+X^m.
$$
If at unbounded indices there is a Taylor-matched form of full $X$-degree at most $m$ with
$$
 W\equiv S_j\pmod5,\qquad \log H=o(R),
$$
then the real Catalan constant $G$ is transcendental. The matching order may grow arbitrarily slowly above $\sqrt n$, as long as the degree and height satisfy these limits. For example take $M=\lceil\sqrt n\,\log\log(n+3)\rceil$ and $m$ any unbounded sequence of these cyclotomic degrees with $m=o((\log\log n)^2)$. This gives a sufficient condition, with the short representatives still to be found.

Indeed $S_j=\Phi_{3^j}$ is irreducible over $\mathbb F_5$. The order of $5$ modulo $3^j$ is $2\cdot3^{j-1}$, since $v_3(5^2-1)=1$ and successive cubing increases the valuation by one. Thus $W$ keeps its full degree at reduction and its primitive part is irreducible of degree $m$ over $\mathbb Q$. Suppose $G$ has primitive minimal polynomial $A$ of degree $d$ with conjugates $G=\alpha_1,\ldots,\alpha_d$ and leading coefficient $a$. For $m>d$, the integer resultant is nonzero and satisfies
$$
 1\le|\operatorname{Res}(A,W)|\le
 \mathcal M(A)^m ((m+1)H)^{d-1}|W(G)|,\quad
 \mathcal M(A)=|a|\prod_{i=1}^d\max(1,|\alpha_i|).
$$
This uses the raw integer polynomial and bounds the other conjugate values by $(m+1)H\max(1,|\alpha_i|)^m$. The [uniform estimate (2)](transfer.md) bounds the logarithm of the right side by $-(1/2-o(1))R$. The contradiction covers $d=1$ too. [Predecessor's modular factor and norm argument, PR #55](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md)

For every $1\le M\le n$, the raw residue alone is attained, for example by $(1+y)^M S_j(X)$. Keeping this same *exact* endpoint cannot work at the height in the criterion: $1<W(G)<3$ there since $0<G<1$, whereas the analytic estimate tends to zero. The nonnegative example has degree $m$, primitive leading-positive endpoint coefficients 1 at $0,m/2,m$ and zero elsewhere, height 1 and length 3. Its bivariate height is $\binom{M}{\lfloor M/2\rfloor}$.

## Existence before prescribing a residue

Suppose $M=o(n)$, $R/\log n\to\infty$ and
$$
 \log n=o(m),\qquad m=o(R).
$$
At every sufficiently large $n$ the *same* Taylor system has a form with nonzero endpoint polynomial over $\mathbb Q$, $\log H=o(R)$ and $|W(G)|\le\exp[-(1/2-o(1))R]$. No modular condition is asserted for this form. One can choose $m$ of the required cyclotomic shape throughout, for example the least such degree at least $\sqrt{R\log n}$. The class $S_j$ is attainable separately at every index by the construction above.

For the proof put $N=(n+1)(m+1)$. The matching matrix has rows $t=0,\ldots,M-1$ with entries $[u^t]\,(u-1)^i f(u)^a$. Its rank is $M$ for $M\le n+1$ because the scalar columns with $i=0,\ldots,M-1$ have determinant one in absolute value. Let $L_o(v)$ be the lcm of the odd positive integers at most $v$. A common denominator of row $t\ge1$ is
$$
 D_t=2^t\prod_{h=1}^{\min(t,m)}
 L_o(2\lfloor t/h\rfloor+1)^2,\qquad D_0=1.
$$
In a product from $F(z)^a$ the positive indices sum to at most $t$, so the $h$th largest is at most $\lfloor t/h\rfloor$. Zero indices contribute one. The coefficient of $u^l$ in $(u/(2-u))^b$ for $l\ge b\ge1$ is $2^{-l}\binom{l-1}{b-1}$. Multiplication by the centered scalar factors preserves the denominator bound. Chebyshev's upper bound for the logarithm of $\operatorname{lcm}(1,\ldots,v)$ gives $\log D_t=O(t(1+\log(m+1)))$, with an absolute constant. [Related fixed-ratio denominator count, PR #55](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/reflected-contact.md)

On $|u|=t/n\le1/2$, one has $|u/(2-u)|\le (t/n)/(2-t/n)$ and therefore $\log|f(u)|\le O(t/n)$ from its absolutely convergent geometric majorant. Also $|u-1|^i\le e^t$. For $m\le n$, Cauchy's formula bounds every absolute entry by $\exp(O(t))(n/t)^t$. Row zero has entries of absolute value one. If input coefficients range in $\{0,\ldots,B\}^N$, the joint integral output after row clearing has at most
$$
 B^M\exp\left(O\left(M\log(2N)+M^2[1+\log(n/M)+\log(m+1)]\right)\right)
$$
possible values. For the logarithmic sum use $\sum_{t<M}t\log(n/t)=O(M^2[1+\log(n/M)])$ by writing $\log(n/t)=\log(n/M)+\log(M/t)$. Choose an integer $B\ge2$ with $\log B$ just above the exponent on the right divided by $N-M$. The box has more inputs than outputs. A nonzero difference lies in the Taylor kernel. Divide it by its largest common $y$ power to ensure $W\ne0$ over $\mathbb Q$. The matching order and height bound survive because $y=u-1$ is a unit at $u=0$. In particular
$$
 \log H=O\left(1+\frac{M\log(2N)+M^2[1+\log(n/M)+\log(m+1)]}{N-M}\right)=o(R)
$$
in the indicated regime. Apply (2) of the transfer theorem. Under algebraicity every sufficiently late such short endpoint must be divisible by the actual minimal polynomial, by the same norm argument whenever the resultant is nonzero. The construction allows this divisibility.

## The determinant scale just above square root

The distinction between $\sqrt n$ and $\sqrt{n\log n}$ in the two results has an arithmetic cause for a covolume argument. Let $\Lambda$ be the full integral kernel of the $M$ Taylor rows. For $2\le M\le n+1$, $h=\lfloor n/(M-1)\rfloor$ and $r=N-M$, its Euclidean covolume satisfies
$$
 \det\Lambda\ \ge\ h^{M(M-1)/2}.                                      \tag{3}
$$
Indeed the scalar columns $i=0,h,\ldots,(M-1)h$ give the matrix with entries $(-1)^{i-t}\binom it$. The Vandermonde determinant, after dividing by $\prod_{t=0}^{M-1}t!$, gives absolute determinant $h^{M(M-1)/2}$. The consecutive scalar columns give a second minor of absolute determinant one. The primitive integral exterior product of the row space is a multiple of the vector of all rational maximal minors by a scalar of integer absolute value, since one coordinate already equals $\pm1$. Its Euclidean norm is $\det\Lambda$. To see the last identification, take the wedge of an integral basis of the saturated row lattice. Its Hodge dual is the primitive wedge in the orthogonal complement, hence, up to sign, the wedge of a basis of the integral kernel. [Exterior-product identity, PR #50, Proposition 2](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md)

If $R=M^2/n\to\infty$ with $R=O(\log n)$, $m\to\infty$ and $m=o(R)$, (3) gives
$$
 \frac{\log((\det\Lambda)^{1/r})}{R}
 \ge (1-o(1))\frac{\log(n/M)}{2(m+1)}\longrightarrow\infty .
$$
In this range $\log(n/M)\sim (\log n)/2$. Thus even the true determinant scale in the isotropic Siegel bound exceeds the available logarithmic height by an unbounded factor. The shortest vector or a particular endpoint coset can behave differently. An upper bound based only on this determinant scale cannot certify that exceptional short lift.
