# Integer shifts and the size of the conjugate factor

Use the branch $\lambda_z$ of [Theorem 1](spectral.md), indexed by a zero $z$ of the probabilists' Hermite polynomial $H_n$. Write $q=h/m$, with $h$ integral and $0\le h\le m$. The results below are local to a fixed slope $x\in(0,1/4)$ and a fixed order $n$. Any closed interval about $x$ contained in $(0,1/4)$ can be used for $q$. On its portion away from $x$ the residual is bounded below by a positive constant for large $m$.

## 1. Algebraic slopes

**Theorem 2.** Suppose $x$ is algebraic and $[\mathbb Q(\sqrt{x},z^2):\mathbb Q]\ge3$. There exist $C>0$ and $m_0$, depending on $x,n,z$ and the interval, such that
$$
              |\lambda_z(m,h)-F(x)|\ge m^{-C}\qquad(m\ge m_0) .       \tag{5}
$$
In particular this holds for **every branch at every algebraic interior slope for every fixed even order $n\ge6$**. No effective value of $C$ is claimed.

**From a vanishing residual to an integral curve.** Failure of (5) supplies a sequence $m\to\infty$ along which the residual is smaller than every fixed inverse power. Compactness, strict monotonicity of $F$, and (1) give $q\to x$. By (3) and its successive inversions the integers $h$ agree to every fixed order with one formal Laurent series $S(v)$ over the fixed number field $K=\mathbb Q(\sqrt{x},\sqrt{x(1-x)},z)$, $v=m^{-1/2}$. Its pole order is two. In this assertion, agreement through any given power is an asymptotic estimate along the same sequence.

There exists a nonzero $R(U,V)\in\mathbb Z[U,V]$ with $R(m,h)=0$ eventually on this sequence. Indeed among polynomials of total degree at most $D$ there are $(D+1)(D+2)/2$ rational coefficients to choose. Killing the coefficients of $v^{-2D},\ldots,v^0$ in $R(v^{-2},S(v))$ imposes at most $(2D+1)[K:\mathbb Q]$ rational linear conditions. Choose a fixed large $D$, take a nonzero solution, and clear denominators. Finite-order asymptotics then give $R(m,h)=O(m^{-1/2})$. The evaluation is an integer. Some irreducible rational factor of $R$ contains infinitely many of the points. This factor is geometrically irreducible: otherwise an integral point on one geometric component belongs to its distinct conjugates, whose intersections are finite. Discard the finitely many singular points.

On the smooth projective normalization of that curve, pass to a subsequence converging to a geometric point $P$ over infinity. Such a point exists by projective compactness and has algebraic coordinates; it is a pole of $U=m$. A rational function with a finite limit along these points is regular there, and its value equals that limit. We use this also for functions whose constant coefficients are algebraic. The value of $V/U$ is $x$. If $a=-\sqrt{x(1-x)}z\ne0$, the values at $P$ of
$$
\frac{(V-xU)^2}{U},\qquad
\frac{(V-xU)^2-a^2U}{2(V-xU)}
$$
are respectively $a^2$ and $b_z(x)$, by (3). Each automorphism fixing $P$ fixes $x$ first, then $a^2$, then $b_z$. It fixes $z^2=a^2/(x(1-x))$. If $z=0$, the value of $V-xU$ is $b_z$ directly. In both cases (4) shows that the stabilizer fixes $b_0^{(1)}(x)$. As a function of $r=\sqrt{x}$, its difference at $r$ and $-r$ is
$$
\frac{r(r-1)(r+1)(7r^2+2)}{2(r-2)(r+2)(2r-1)(2r+1)} .
$$
This is nonzero for $0<r<1/2$. Hence every automorphism fixing $P$ fixes $r$. There are at least $[\mathbb Q(r,z^2):\mathbb Q]$ distinct geometric conjugates of $P$, all at infinity. Siegel's theorem permits at most two such places on an affine curve over $\mathbb Q$ with infinitely many integral points. This contradiction proves (5). The argument counts places on the normalization, including when their images in the projective plane coincide. [Bilu, Fuchs, Luca and Pintér, §4, Theorem S](https://real.mtak.hu/10012/1/dectcf50305.pdf)

For even $n=2l\ge6$, one has the coefficient identity
$$
 H_{2l}(Z)/H_{2l}(0)=
 \sum_{j=0}^{l}(-1)^j\binom lj Z^{2j}/(2j-1)!!,\qquad (-1)!!=1 .
$$
Allen–Filaseta's Theorem 1 applies with constant coefficient $1$, last numerator of absolute value $1<2l-1$, and the displayed integral intermediate numerators. It gives irreducibility over $\mathbb Q$. Thus $[\mathbb Q(z):\mathbb Q]=2l$ and $[\mathbb Q(z^2):\mathbb Q]=l$ (the latter is at most $l$ by the even polynomial and at least $l$ by the quadratic extension bound). This proves the even-order assertion. [Allen and Filaseta, *Acta Arithmetica* 114 (2004), Theorem 1](https://www.impan.pl/shop/publication/transaction/download/product/83056)

## 2. How many indices can be exceptional at an arbitrary real slope?

**Theorem 3.** For $z\ne0$ and *every* real $0<x<1/4$, at most $O_{x,n}(\sqrt M)$ integers $M\le m<2M$ admit an integer $h$ in the stated neighborhood with $|\lambda_z-F(x)|\le m^{-3/2}$. The threshold tests all integer shifts at each total.

By (3) those integers satisfy $\|mx+a\sqrt m+b_z\|_{\mathbb Z}\le C/\sqrt M$ with $a=-z\sqrt{x(1-x)}\ne0$. Choose an integer $H\asymp_C\sqrt M$ small enough that $H C/\sqrt M\le1/4$. The Fejér kernel $K_H(t)=H^{-1}|\sum_{j=0}^{H-1}\exp(2\pi ijt)|^2$ is at least $4H/\pi^2$ on this interval modulo one by the sine formula. Summing $K_H/H$ majorizes the count up to an absolute constant. The exponential sum for its frequency $1\le j<H$ has phase $j(mx+a\sqrt m+b_z)$ with second derivative of modulus comparable to $j M^{-3/2}$. The second derivative estimate bounds it by $O_a(M^{1/4}\sqrt j+M^{3/4}/\sqrt j)$. The zero frequency contributes $O(M/H)$. The others together contribute $O_a(M^{1/4}\sqrt H+M^{3/4}/\sqrt H)$. All three terms are $O_{x,n}(\sqrt M)$. [Robert, §3.1, Theorem 1, van der Corput's second derivative estimate](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

For an odd order's central branch $z=0$, (3) instead gives $\|mx+b_z\|_{\mathbb Z}=O(M^{-1/2})$. If $x$ is irrational, these indices have natural density zero by equidistribution of $mx\bmod 1$; apply fixed-width intervals first and then shrink them. If $x$ is rational they are absent for sufficiently large $m$. For this last assertion write $x=r^2$. If $r$ is irrational, $b_z$ is irrational by the difference at $\pm r$ and (4), while $mx\bmod1$ takes finitely many rational values. If $r=u/v$ in lowest positive terms, $2u<v$, a tie requires $v^2 b_z\in\mathbb Z$. Since $b_z=b_0^{(1)}-(2/3)(n-1)(1-2x)$ this implies
$$
3v^2 b_0^{(1)}=\frac{3u(3u^3-4u^2v+uv^2-v^3)}{4(u-2v)(2u-v)}
 \ \in\mathbb Z .
$$
Reducing the numerator modulo $2v-u$ implies $2v-u\mid54v^4$, hence $2v-u\mid54$ by coprimality. In particular $v\le36$. For $3\le v\le36$ and $1\le u<v/2$ in lowest terms the fraction displayed is never integral. The finite exhaustive division is included in the [replay](replay.py). Thus every rational slope has a fixed positive distance between $mx+b_z$ and the integers for this branch. Using the expansion directly then gives a lower bound $c_{x,n}/m$ for the central residual: if it is $o(1/m)$ along a sequence, first $h-mx$ is bounded and then $h=mx+b_z+o(1)$, contradicting that distance.

## 3. Primitive resultants

Assume $G=L(2,\chi_{-4})$ has degree $d\ge2$ with primitive irreducible polynomial $T$, positive leading coefficient $c$, and a smaller real conjugate $\alpha$. Take its unique slope $x$ satisfying $F(x)=G-\alpha$. Write $P=A\prod_z(X-G+\lambda_z)$ in its positive-leading primitive normalization. Along $h/m\to x$, every conjugate $\beta\ne\alpha$ has $|P(\beta)/A|\to|\beta-\alpha|^n>0$. At $\alpha$ the absolute monic factor equals $\prod_z|\lambda_z-F(x)|$. The integer resultant is nonzero since $P(G)>0$ and $T$ is irreducible. If each residual is bounded below by some inverse power, its logarithm costs only $O_{x,n}(\log m)$ in this product. Consequently
$$
 \log|\operatorname{Res}(T,P)|=d\log A+O_{T,x,n}(\log m),\qquad
 \liminf\frac{\log|\operatorname{Res}(T,P)|}{nm}\ \ge\ 2dx.        \tag{6}
$$
Here we used $c^n\prod_{\beta:T(\beta)=0}|P(\beta)|$ and the primitive bound $\liminf(\log A)/(nm)\ge2x$ in this slope interval. [PR #89 at its submitted head, primitive (8)–(10)](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

In particular (6) holds along every such sequence at an algebraic exceptional slope for fixed even $n\ge6$. At an arbitrary real exceptional slope, for even orders one may remove $O_{x,n}(\sqrt M)$ totals per dyadic interval and (6) holds along every remaining sequence. For odd orders, removing also the central exceptions still costs density zero. These statements are at fixed order. A sparse sequence of totals at a transcendental exceptional slope remains available to the resultant test.
