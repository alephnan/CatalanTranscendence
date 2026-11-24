# The same primitive polynomial on the real and arithmetic sides

**Theorem.** For $G=L(2,\chi_{-4})$, let $P=P_{n,h,k}$ be the positive-leading primitive integer polynomial defined below, $n\ge1$, $h,k\ge0$ integers. If $h/n,k/n\to a<\infty$, then
$$
 \liminf_{n\to\infty} n^{-2}\log\big(P(G)\|P\|_1\big)
 \ \ge\ R(a)+C(a)+H_J+\tfrac43(a-2)_+,                                      \tag{1}
$$
for every fixed integer $J\ge1$ with $a>2J-1$, and with $H_0=0$ unconditionally. Here $H_J=\sum_{j=1}^J1/j$, and $R,C$ are explicit in (4). In particular:

* For $h=k=8n$, or more generally $h/n,k/n\to8$, the lower rate is **greater than $9.81356239$**.
* For **every** sequence $h-k=o(n)$, with no bound on $h/n$ or $k/n$, the lower rate is **greater than $1.4629$**. When $h/n\to\infty$ and $k/h\to1$, the stronger normalization in [bulk-strip (5)](bulk-strip.md) applies. The original large-prime band and the real curvature estimate alone already obstruct all such diagonal slopes through $719/100$, without the new small-prime arguments.

In fact the primitive **value without any height factor** obeys $\liminf n^{-2}\log P(G)>0.2384$ on every sequence $h-k=o(n)$, and exceeds $2.77189$ on this scale at slope eight (see §5). This obstructs the **quadratic coefficient-norm criterion** for this triangle family. It is not an exclusion of degree two, a lower bound at an actual conjugate, an algebraic relation, or a resolution of transcendence.

## 1. Moment pencil and normalization

Let $\mu$ be the image of $dx\,dy/(1-x^2-y^2)$ on the triangle $x,y\ge0,\ x+y\le1$ under $t=(2xy)^2$, supported on $[0,1/4]$ with mass $G$. Let $\nu$ be the arcsine probability measure on $[0,1]$. From the [triangle Hankel predecessor, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md), $L_m=a_m+b_mX$ has $L_m(G)=\int t^m\,d\mu$ and $b_m=\int t^m\,d\nu$. For $f_m^{(k)}=\sum_{\ell=0}^k(-1)^\ell\binom k\ell f_{m+\ell}$, put
$$
 D(X)=\det [L_{h+i+j}^{(k)}(X)]_{0\le i,j<n},\qquad B_n(h,k)=[X^n]D(X),\qquad M=D/B_n,\qquad P=A M.
$$
Both relevant Gram matrices, for $t^h(1-t)^k\,d\mu$ and $t^h(1-t)^k\,d\nu$, are positive definite. Thus $B_n>0,\ M(G)>0,\ \deg M=n$. Take $A$ to be the least positive common denominator of all coefficients of the monic $M$; $P$ is primitive with positive leading coefficient. Write $\|P\|_1=\sum_i|[X^i]P|$. In particular $P(G)\|P\|_1\ge A^2 M(G)$. No independent normalization is used on the real side.

## 2. A curvature lower bound for the Jacobi comparison

Write $\tilde\mu$ for the image under $z=4t$ of $\mu$. The predecessor's §4 shows $\tilde\mu\ge(1-z)\nu/2$, where the arcsine law on the right is now on the $z$ interval $[0,1]$. The Gram determinant of moments is $1/n!$ times the integral of the squared Vandermonde under the product measure; this follows by expanding both permutation determinants. Changing variables and using that the integrand is nonnegative gives
$$
 M(G)\ \ge\ 4^{-n(n-1+h)} 2^{-n}
 \frac{B_n(h,1)}{B_n(h,k)}
 \mathbf E\!\left[\prod_i(1-z_i/4)^k\right].
 \tag{2}
$$
The expectation is for joint density proportional to
$\prod_i z_i^{h-1/2}(1-z_i)^{1/2}\prod_{i<j}(z_i-z_j)^2$ on $[0,1]^n$. Put $S_j=\sum_i z_i^j$. Summing the integrals of $\partial_i(\phi(z_i)\cdot\mathrm{density})$ gives zero for $\phi=z(1-z)$ or $z^2(1-z)$. The endpoint factors kill the boundary terms even at $h=0$; the squared Vandermonde is polynomial, and the pairwise divided differences below extend across the diagonals.

For $\phi=z(1-z)$ the one-body sum is $n(h+1/2)-(h+2)S_1$. Each pair gives $2(1-z_i-z_j)$. For $\phi=z^2(1-z)$ the one-body sum is $(h+3/2)S_1-(h+3)S_2$. Each pair now gives $2(z_i+z_j-z_i^2-z_iz_j-z_j^2)$. Consequently
$$
 \mathbf E S_1=\frac{n(h+n-1/2)}{h+2n},\qquad
 (h+2n)\mathbf E(S_1-S_2)=\mathbf E(S_1^2)+\tfrac12\mathbf E S_1
 \ \ge\ (\mathbf E S_1)^2 .                                  \tag{3}
$$
The second moment here is the expectation of the **square of the sum**.

For $0\le z\le1$, the convergent logarithm series gives
$$
 \log(1-z/4)-z\log(3/4)=\sum_{j\ge2}\frac{z-z^j}{j4^j}
 \ \ge\ c\,z(1-z),\qquad c=\log(4/3)-1/4>0 .
$$
Jensen's inequality for the exponential in (2) gives a logarithmic lower bound
$k(\log(3/4)\mathbf E S_1+c\mathbf E(S_1-S_2))$. In particular the negative coefficient of the first moment is multiplied by its **exact** expectation, not by a lower estimate.

## 3. Limiting beta ratio and the diagonal envelope

Let $F(x)=x^2\log x/2-3x^2/4$ for $x>0$ and $F(0)=0$. The beta product gives
$B_n(h,t+1)/B_n(h,t)=(t+1/2)_n/(t+h+n)_n$. One step ($t=0$) costs $O(n)$ in the logarithm for $h=O(n)$: each term is at most $O(n)$ in the denominator, while $(1/2)_n\ge n!/2^n$. The remaining log ratio $n^{-2}\log(B_n(h,0)/B_n(h,k))$ is the normalized sum over $0\le t<k$, $0\le i<n$ of
$\log(1+(h+n-1/2)/(t+i+1/2))$. If $h/n,k/n\to a$, its limit is
$$
 W(a)=\int_0^a\int_0^1\log\frac{1+a+t+x}{t+x}\,dx\,dt
 =F(2a+2)-F(2a+1)-F(a+2)+F(a)+F(1).
$$
The singularity at the origin is integrable. Specifically, group lattice points with $s=t+i\le\delta n$: there are at most $s+1$ per group, and the summand is bounded by $\log(1+Cn/(s+1/2))$ for a fixed $C$. The normalized corner contribution has upper limit $O(\delta^2(1+|\log\delta|))$, for example by grouping $s+1$ dyadically; the $s=0$ term is $O(\log n/n^2)$. On the complement ordinary Riemann sums converge, also when $k/n\to0$. The evaluation uses $F''=\log$.

Using (2)–(3), the old large-prime contribution $\liminf n^{-2}\log A\ge2$ from [the predecessor's equation (6)](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md) for $h+k=O(n)$, and $P(G)\|P\|_1\ge A^2M(G)$ gives the preliminary lower bound $R(a)+C(a)$, where
$$
 \begin{split}
 R(a)&=4-(1+a)\log4+W(a)+\frac{a(a+1)}{a+2}\log(3/4),\\
 C(a)&=c\,\frac{a(a+1)^2}{(a+2)^3}.
 \end{split}                                                 \tag{4}
$$
The sharper [prime-block theorem](block-strips.md) inserts disjoint strips **in addition** to the old primes $p>4(h+k+n)$, and [the bulk-strip theorem](bulk-strip.md) adds a further disjoint strip; together they prove (1) for every permitted $J$.

To bound all slopes in intervals, $R$ is strictly decreasing, and $C$ is increasing. For the former, $W'(a)-\log4=2g(a)$, where $g$ is the mean of $\log$ on $[a+1/2,a+1]$ minus its mean on $[a,a+2]$. Both $g(0)$ and $\lim_{a\to\infty}g(a)$ are zero. For $a>0$ the sign of $g'(a)$ equals the sign of $16a(a+1)^4-(a+2)(2a+1)^4=8a^3+8a^2-a-2$. The cubic has precisely one positive root (Descartes' rule and its endpoint signs). Thus $g$ first decreases and then increases and is nonpositive. Since $a(a+1)/(a+2)$ strictly increases and multiplies a negative logarithm, $R$ strictly decreases. For $C$, both $a/(a+2)$ and $(a+1)/(a+2)$ increase.

## 4. Certified positive margins

All decimal inequalities in this section are rational, outward bounds verified in the [log replay](replay.py) and [block replay](block_replay.py). For $y\in[1,2]$ use $z=(y-1)/(y+1)$ and 48 terms of $2\sum_{m\ge0} z^{2m+1}/(2m+1)$, bounding the tail above by $2z^{97}/(97(1-z^2))$. Reduce arbitrary positive arguments by inversion and powers of two, preserving interval signs.

* **Old band only.** $R(57/8)>0.00017739$. On $[57/8,719/100]$, $R(a)+C(a)\ge R(719/100)+C(57/8)>-0.02181696+0.02332747>0.0015105$. Below $57/8$ use monotonicity of $R$. This proves the advertised curvature-only obstruction without the terminal-sum dependency.
* **Slope eight.** $-0.294188924624<R(8)<-0.294188924623$ and $C(8)=(81/125)c$. The repeated-boundary score gain is $H_4=25/12$ and the bulk score gain is $4(8-2)/3=8$, so $R(8)+C(8)+H_4+8>9.81356239$. Even discarding the bulk strip and retaining just the first narrow substrip gives $R(8)+C(8)+1>0.73022905$.
* **All diagonal slopes, not just eight.** [The bulk strip and a simpler beta bound](bulk-strip.md) prove the uniform margin $4-\log4-2\log(16/9)>1.4629$ at every finite slope, and a positive $nh$-scale bound at superlinear diagonal shifts. The proof includes nonconvergent slopes. As a cross-check independent of the bulk strip, the replay also certifies positivity through $31/2$ using only $R+C+H_J$: use $J=0$ on $[0,1]$, $J=j$ on $(2j-1,2j+1]$ for $1\le j\le7$, and $J=8$ on $(15,31/2]$. The eight lower endpoints of the resulting numerical *bounds*, $R(2j+1)+H_j$, all exceed $0.03300328$; on the final interval $R(31/2)+H_8+C(15)>0.02966744$.

## 5. The primitive value alone is exponentially large

All the estimates bound $A$ and $M(G)$ separately for the same monic polynomial. Since $P(G)=AM(G)$, at finite diagonal slope $a$ they give
$$
 \liminf n^{-2}\log P(G)
 \ \ge R(a)-2+C(a)+H_J/2+\tfrac23(a-2)_+ .
 \tag{5}
$$
On $0\le a\le1$, dropping $C$ gives $R(1)-2>0.2384$. On $1<a\le2$, take $J=1$ and use $R(2)-3/2>0.3392$.

For $a\ge2$, the function $R(a)+2(a-2)/3$ is increasing. Indeed the average of $\log$ on $[a+1/2,a+1]$ is at least $\log(a+1/2)$, while its average on $[a,a+2]$ is at most $\log(a+1)$ by concavity. Thus the difference $g$ from §3 satisfies $g(a)\ge\log(5/6)$. Differentiating (4),
$$
 R'(a)+2/3
 =2g(a)+(1-2/(a+2)^2)\log(3/4)+2/3
 \ge 2\log(5/6)+\log(3/4)+2/3>0.0143.
$$
Using $J=1$ in (5) now gives at least $R(2)-3/2$ throughout this last range. At $a=8$, $J=4$ gives the stronger lower bound $2.77189$. At superlinear equivalent shifts the two estimates in [the bulk proof](bulk-strip.md) give $\liminf (nh)^{-1}\log P(G)\ge2/3-\log(16/9)>0.0913$. The same subsequence argument covers every $h-k=o(n)$, even without a limiting slope. In particular the primitive value does not even tend to zero along a subsequence. For every fixed integer target degree $s\ge1$, multiplying it by $\|P\|_1^{s-1}\ge1$ cannot restore smallness. This rules out the coefficient-norm *method for these polynomials*, not any arithmetic degree of $G$.

## 6. Meaning for the quadratic criterion

If $G$ had degree two and $T$ were its fixed primitive minimal polynomial, positivity implies $\mathrm{Res}(T,P)\ne0$. Bounding the other conjugate by the coefficient norm gives $P(G)\|P\|_1\ge C_T^{-n}$ for a fixed $C_T\ge1$. A negative $n^2$-rate along a subsequence would contradict this; the positive lower rates above rule out *finding such a subsequence in this family and range*. They do not bound the actual conjugate by a lower bound on $|P(G')|$, or say that $G$ is or is not quadratic. No irrationality or transcendence assumption enters the estimates. [DET-0001](../../../determinants/README.md)

The multiplicity/density problem in [the other crossed band](crossed.md) remains a concrete open question, but it is no longer needed for the slope-eight obstruction.
