# A sharp boundary for two-pole Löwner minors

## 1. Rate check and theorem

The criterion here is the integer test for a rational argument. For a primitive integer polynomial of degree at most $n$ and a rational argument with denominator $Q$, a nonzero value is at least $Q^{-n}$ in absolute value. We need the decay $D$ of a rational determinant to exceed the log cost $\Lambda$ of making it primitive, both on the scale $n^2$. We compute both limits, including all content. A positive gap gives irrationality. A negative gap means the primitive absolute value grows, so the test fails even along subsequences.

For $0<a<b\le1$ rational put
$$
 H_i^{(d)}(a)=\sum_{\ell=0}^{i-1}(a+\ell)^{-d},
 \quad T(a)=\sum_{\ell\ge0}(a+\ell)^{-2}=\psi'(a),
 \quad \xi=T(a)-T(b).
$$
Take arbitrary sequences of nonnegative integers $s=s_n,t=t_n$ with $s+t=o(n)$. For $0\le i,j<n$ set
$$
 F_i=H_{s+i}^{(1)}(a)-H_{t+i}^{(1)}(b),\qquad
 E_i=H_{s+i}^{(2)}(a)-H_{t+i}^{(2)}(b),
 \qquad
 M_{ij}(X)=
 \begin{cases}
 X-E_i&i=j,\\
 (F_i-F_j)/(i-j)&i\ne j.
 \end{cases}
 \tag{1}
$$
Independently choose index sets $I,J\subseteq\{0,\ldots,n-1\}$ with $|I|=|J|=m=n-o(n)$. In increasing order take
$$
 P_n(X)=\det M_{I,J}(X),\qquad d=|I\cap J|.
$$

**Theorem (proved here).** The rational polynomial $P_n$ has degree exactly $d$ and $P_n(\xi)\ne0$. Let $\lambda_n$ be the unique rational factor making $\lambda_nP_n$ primitive integral with positive leading coefficient. Let $q$ be the least common denominator of $a,b$ and $\langle x\rangle$ the representative in $(0,1]$ modulo one. Put
$$
 f(x)=\frac1x+\frac{x}{1+x},\qquad
 \theta_r=\min(\langle ra\rangle,\langle rb\rangle).
$$
Then
$$
 \begin{aligned}
 \lim_{n\to\infty}\frac{-\log|P_n(\xi)|}{n^2}
 &=D=\tfrac92\log2=3.119162\ldots,\\
 \lim_{n\to\infty}\frac{\log|\lambda_n|}{n^2}
 &=\Lambda(a,b)=\frac1{\varphi(q)}
     \sum_{r\in(\mathbb Z/q)^\times} f(\theta_r).
 \end{aligned}
 \tag{2}
$$
The log height and log sum of absolute coefficients of $\lambda_nP_n$, each divided by $n^2$, converge to the same $\Lambda$.

Exactly the following pairs have $D>\Lambda$. All others have $D<\Lambda$.

* One pole is $1$ and the other has reduced denominator $2,3,4$ or $5$.
* One pole is $1/2$ and the other has reduced denominator $3$.

**Decision for Catalan's constant.** Write $G=L(2,\chi_{-4})$. Summing residue classes gives $T(1/4)=\pi^2+8G$, $T(3/4)=\pi^2-8G$, $T(1/2)=\pi^2/2$, $T(1)=\pi^2/6$. Here $\sum_{k\ge1}k^{-2}=\pi^2/6$ follows for example by Parseval for $x$ on $(-\pi,\pi)$ with sine coefficients $2(-1)^{k+1}/k$. For the quarter poles the tests are as follows, allowing reordering and nonzero rational scaling.

| arguments up to scaling | poles | $\Lambda$ | $D-\Lambda$ |
| --- | --- | --- | --- |
| $G\pm5\pi^2/48$ | $1/4$ or $3/4$ against $1$ | $313/105$ | $+0.138209\ldots$ |
| $G\pm\pi^2/16$ | $1/4$ or $3/4$ against $1/2$ | $49/15$ | $-0.147504\ldots$ |
| $G$ | $1/4$ against $3/4$ | $21/5$ | $-1.080837\ldots$ |

The first row gives another proof of irrationality of two known translates. There is no new M2 line or measure here. The last two rows rule out improving this test by independent nonnegative sublinear shifts, by omitting any sublinear number of rows and columns, or by exploiting further integer content. A fixed invertible rational affine change of variable does not change the primitive rate. Indeed multiplying by a fixed denominator to the power $d$ makes the transformed primitive polynomial integral. Applying the inverse the same way bounds the removed content by a fixed constant to the power $d$. Coefficient lengths in both directions change by at most another exponential in $d$.

**Finite checks.** Entries below are $(\log|\lambda_n|,-\log|P_n(\xi)|,-\log|\lambda_nP_n(\xi)|)/n^2$, rounded for the full unshifted pencil. The middle row passes at all three sizes but fails asymptotically.

| $(a,b)$ | $n=12$ | $n=18$ | $n=24$ |
| --- | --- | --- | --- |
| $(1/4,1)$ | 2.304877, 2.648465, +0.343588 | 2.506257, 2.806333, +0.300075 | 2.584699, 2.884946, +0.300247 |
| $(1/4,1/2)$ | 2.243152, 2.574923, +0.331771 | 2.597307, 2.754708, +0.157401 | 2.669530, 2.845202, +0.175673 |
| $(1/4,3/4)$ | 3.125126, 2.587205, −0.537921 | 3.461907, 2.763378, −0.698529 | 3.642570, 2.851885, −0.790685 |

The [full output](finite.txt) includes $(3/4,1)$ and a shifted, nonprincipal example. See §6 for exact records. The nonzero signs and rates for the whole family are proved below.

**Scope and predecessors.** Sean Litsey's [Löwner determinants, v3](https://hexagonmath.org/pdf/2610.00401v3), §§2–4 and 12.1, and [moving poles, v1](https://hexagonmath.org/pdf/2612.00901v1), §§2–6, supply the construction and the idea of inspecting residue blocks for the denominator. In v3 §12.1 he reports a numerical miss for $(k/5,1/2)$ at border parameter $1/8$. For the sublinear omissions here the exact primitive gap for those poles is $D-265/84<0$. The second paper, Theorem 1.3(i), already states a measure at most $18.856$ for the first quarter row. These are source comparisons. The repository's [quarter-shift proposal, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/proof.md) at `642e75800e66d5113d6feaed6f725a02ac68cafb` (#128, unreviewed) uses a quarter progression across the origin, a border of positive limiting proportion and, in some rows, three progressions. Its §3.4 concerns specific shapes. The exact primitive classification (2) concerns a different range and imports no result of those proposals. It leaves their wider designs available. No priority claim is made.

## 2. Signs, nonvanishing and deletions

Put $A=a+s$, $B=b+t$. At the physical value $X=\xi$,
$$
 M_{ij}(\xi)=\int_0^1\int_0^1 u^i v^j K(u,v)\,du\,dv,
 \qquad K(u,v)=\frac{(uv)^{A-1}-(uv)^{B-1}}{1-uv}.
 \tag{3}
$$
Expanding the geometric series gives a difference of sums with terms $1/((A+i+\ell)(A+j+\ell))$ and the corresponding terms for $B$. Partial fractions give (1) off the diagonal and the tails give (1) on it. Each nonnegative series before subtracting is integrable.

For any two increasing lists of $m$ points in $(0,1)$, the determinant of $K(u_i,v_j)$ is nonzero with constant sign. To prove it, strip off powers and an overall sign, put $x_i=1/u_i$, $y_j=v_j$ and $\gamma=|A-B|$, a positive noninteger. The matrix is now, up to positive row factors,
$$
 \left(\frac{x_i^\gamma-y_j^\gamma}{x_i-y_j}\right)_{i,j}.
$$
A real null vector $(c_j)$ would make
$$
 \sum_j c_j(z^\gamma-y_j^\gamma)\prod_{\ell\ne j}(z-y_\ell)
$$
vanish at all $2m$ distinct positive points $x_i,y_j$. For a nonzero vector this is nonzero as a function since the powers with and without $\gamma$ are disjoint and the coefficient of $z^\gamma$ as a polynomial factor is nonzero by interpolation. Any combination of at most $2m$ distinct real powers has at most $2m-1$ distinct positive zeros unless identically zero. Divide by the least power, differentiate and apply Rolle's theorem inductively. The contradiction proves nonsingularity, and connectedness proves the sign assertion.

Expanding determinants and permuting integration variables gives
$$
 P_n(\xi)=\frac1{(m!)^2}
 \int\det[u_i^{I_j}]\det[v_i^{J_j}]\det[K(u_i,v_j)]\,du\,dv.
 \tag{4}
$$
The integral is over two unit cubes. We write $I_1<\cdots<I_m$ and likewise for $J$. Permuting either list does not change the product. Each generalized Vandermonde is positive on increasing lists as shown just below, so there is no cancellation in (4). In particular the physical minor is nonzero. The degree is at most $d$, with coefficient of $X^d$ up to sign the minor on $I\setminus J,J\setminus I$. This minor is constant, equal to its physical value, and nonzero by the same argument in its own size, including the empty determinant one.

To compare with the full size $m$ let $e=n-m$ and $S_I(u)=\det[u_i^{I_j}]/\Delta(u)$ with $\Delta(u)=\prod_{i<j}(u_j-u_i)$. The polynomial $S_I$ has nonnegative integer coefficients and degree at most $e$ in each variable. For a direct proof the branching formula is
$$
 S_I(u)=\sum_{I_\ell\le h_\ell<I_{\ell+1}}
 S_h(u_1,\ldots,u_{m-1})\,
 u_m^{\sum I_j-\sum h_j-(m-1)}.
$$
The indices $\ell$ run from $1$ to $m-1$. In the determinant, from right to left subtract $u_m^{I_{\ell+1}-I_\ell}$ times column $\ell$ from column $\ell+1$. Expand at the last row, factor the differences $u_i-u_m$ and expand the geometric sums. The exponent displayed lies between $0$ and $I_m-(m-1)\le e$ and the shorter list has $h_{m-1}\le n-2$. This proves the assertion by induction from $m=1$. On the unit cube,
$$
 \prod_i u_i^e\ \le S_I(u)\le S_I(1,\ldots,1)
 =\prod_{i<j}\frac{I_j-I_i}{j-i}
 \le\binom{m+e}{e}^{m}=\exp(o(n^2)).
 \tag{5}
$$
The equality follows by taking $u_i=\exp(i\tau)$ for integer indices $i=1,\ldots,m$ and letting the real $\tau$ tend to zero in the two Vandermondes. The upper bound uses $I_j-I_i\le j-i+e$ and the product over $1\le j-i\le m$ for each starting index. Its log is $o(n^2)$ by $e=o(n)$ and the binomial bound $(\mathrm e n/e)^e$ for $e>0$.

The lower factors in (5), for both lists, simply shift $A,B$ to $A+e,B+e$ in (3). Thus $|P_n(\xi)|$ lies between the absolute full size $m$ determinant with both shifts increased by $e$ and $\exp(o(n^2))$ times the absolute full size $m$ determinant with shifts unchanged. This reduces the real estimate to full determinants with $A\ge a,B\ge b$ and $A+B=o(m)$.

## 3. The interpolation identity

We now use the two-pole structure to compute the full determinant. For $A>0$ let $L_A$ be the $m$ by $m$ matrix with diagonal $T(A+i)$ and off-diagonal $(H_i^{(1)}(A)-H_j^{(1)}(A))/(i-j)$ for $0\le i,j<m$. The full physical matrix is $L_A-L_B$. Set $x_i=A+i$, $y_j=B+j$. We claim
$$
 \det(L_A-L_B)=\frac{\det D_m}{\det C_m},
 \quad (C_m)_{ij}=\frac1{y_j-x_i},\qquad
 (D_m)_{ij}=\frac{T(x_i)-T(y_j)}{y_j-x_i}.
 \tag{6}
$$

On polynomials of degree below $m$ let $U_A$ take $P$ to the polynomial interpolating $T(z)P(z)$ at the nodes $A,\ldots,A+m-1$. In the common basis
$$
 B_j(z)=\frac{\binom{z+j-1}{m-1}}{p_j},\qquad
 p_j=\prod_{\ell\ne j,\ 0\le\ell<m}(j-\ell),\qquad 0\le j<m,
$$
the matrix $U_A-L_A$ is independent of $A$. These polynomials are a basis by triangular evaluation at $z=1,\ldots,m$ with columns reversed.

To prove independence, the two interpolants at $A$ and $A+1$ share $m-1$ nodes. Their difference on input $B_j$ is
$$
 (U_A-U_{A+1})B_j
 =-m\, [A,A+1,\ldots,A+m](B_j T)\,
       \prod_{\ell=1}^{m-1}(z-A-\ell).
 \tag{7}
$$
Brackets denote the leading coefficient of the degree at most $m$ interpolant on the listed $m+1$ nodes. Evaluating at $z=A$ gives the factor $-m$ by the interpolation error polynomial. With $(t)_j=t(t+1)\cdots(t+j-1)$ and $(t)_0=1$, interpolation of $\binom{z+t-1}{m-1}$ as a function of $t$ at $0,\ldots,m-1$, evaluated at $-A$, gives
$$
 \prod_{\ell=1}^{m-1}(z-A-\ell)
 =(-1)^{m-1}(m-1)!(A)_m\sum_{i=0}^{m-1}\frac{B_i(z)}{A+i}.
 \tag{8}
$$

For each term of $T$, polynomial division at the simple pole followed by differentiation gives
$$
 [A,\ldots,A+m]\frac{B_j(z)}{(z+k)^2}
 =(-1)^{m+1}\frac{d}{dk}\frac{B_j(-k)}{(A+k)_{m+1}},
 \qquad B_j(-k)=\frac{(-1)^{m-1}(k+1-j)_{m-1}}{(m-1)!p_j}.
$$
Indeed the divided difference of $1/(z+k)$ alone is $(-1)^m/(A+k)_{m+1}$ by interpolation. Put $g(k)=(k-j)_m/(k+A)_m$. Direct cancellation gives
$$
 g(k+1)-g(k)=m(A+j)\frac{(k+1-j)_{m-1}}{(k+A)_{m+1}},
 \qquad g'(0)=\frac{(-1)^{m-1}p_j}{(A)_m}.
$$
The sum over $k\ge0$ telescopes after differentiation, with $g'(\infty)=0$. The bracket in (7) is therefore $(-1)^m/(m!(A)_m(A+j))$. Using (8) we find
$$
 (U_A-U_{A+1})_{ij}=\frac1{(A+i)(A+j)}
                       =(L_A-L_{A+1})_{ij}.
$$
Finally $U_A-L_A$ has entries rational in $A$, since $T(A+i)=T(A)-H_i^{(2)}(A)$ and the scalar $T(A)$ cancels. A rational function of period one is constant, proving the claim about the basis.

Consequently $\sum_\ell c_\ell L_{A_\ell}=\sum_\ell c_\ell U_{A_\ell}$ in this basis for **any** finite set of positive parameters and real coefficients with $\sum_\ell c_\ell=0$. The remaining determinant reduction uses exactly two poles. Take values at $y_j$ as input coordinates and at $x_i$ as output coordinates. The identity map in these coordinates has matrix $S_{ij}=Q_y(x_i)/((x_i-y_j)Q_y'(y_j))$ with $Q_y(z)=\prod_j(z-y_j)$. The difference $U_A-U_B$ has entries $(T(x_i)-T(y_j))S_{ij}$. Divide this determinant by $\det S$ to undo the coordinate change. Row and column factors cancel, giving (6).

## 4. The real rate and primitive size

Cauchy's determinant identity gives $\log|\det C_m|=o(m^2)$. Indeed,
$$
 |\det C_m|=\frac{\Delta(x)\Delta(y)}{\prod_{i,j}|y_j-x_i|}.
$$
The identity follows by multiplying through by the denominator with signs, using alternation and matching the constant by taking $y_i\to x_i$. After scaling all distances by $m$ the remaining power contributes $-m\log m$. The two log Vandermonde sums divided by $m^2$ together tend to the same double integral $\iint_{[0,1]^2}\log|u-v|\,du\,dv$ as the log cross sum, since $A-B=o(m)$. To justify truncation at distance $\epsilon$, the unscaled grids have unit spacing and the cross distances are bounded below by $\operatorname{dist}(a-b,\mathbb Z)>0$. In each row, at most two distances fall in any unit shell, with the diagonal omitted for a self sum. Summing the logs in shells below $\epsilon m$ gives a normalized error $O(\epsilon(1+|\log\epsilon|))+O(\log m/m)$.

The numerator in (6) has the integral representation
$$
 (D_m)_{ij}=\iint_{[0,1]^2} u^{x_i-1}v^{y_j-1}
 \frac{-\log(uv)}{1-uv}\,du\,dv,\qquad
 \frac{-\log(uv)}{1-uv}=
 \int_0^1\frac{ds}{(1-(1-u)s)(1-(1-v)(1-s))}.
$$
The first identity follows by summing geometric terms, the second by partial fractions. Expand and symmetrize on the three lists $u,v,s$ as in (4). For the middle two determinants use the Cauchy formula for $1/(1-\alpha_i\beta_j)$, obtained by taking reciprocals in one list. Their signs are fixed after ordering, and the two endpoint determinants are Vandermondes times powers. The result is exactly
$$
 (m!)^3|\det D_m|=\int W\prod_i u_i^{A-1}v_i^{B-1}\,du\,dv\,ds
$$
with $W$ as in [(E1)](energy.md). All these symmetrizations are justified by absolute integration of the finitely many expanded products, using the positive entry integrals. The [energy calculation](energy.md) proves the limit $-\tfrac92\log2$ for its log divided by $m^2$. Since $\log(m!)=o(m^2)$ and $m/n\to1$, (5) and (6) prove the first limit in (2).

The [arithmetic calculation](arithmetic.md) proves the other limit. It treats independent omissions by (A7), where a loss from rescaling a nonprincipal minor is bounded using its leading coefficient. Each raw entry in (1) has coefficient length $O(\log(2n))$. Thus $\log\|P_n\|_1\le O(n\log n)$. The leading coefficient has log absolute size $O((m-d)n)=o(n^2)$ by §1 of that calculation, bounding the height below. This proves both primitive norm assertions.

## 5. Classification

The function $f$ in §1 is strictly decreasing. For a pole with reduced denominator $h>1$ the mean of $f$ on that pole alone is
$$
 L_h=\frac1{\varphi(h)}\sum_{1\le j<h,\ (j,h)=1} f(j/h).
$$
Indeed units modulo $q$ project uniformly to units modulo $h$ by the Chinese remainder theorem. Hence $\Lambda\ge L_h$ for each such pole.

For $h\ge11$ the $1/x$ contribution is at least $\sum_{j=1}^{h-1}1/j$. To see this, multiply $\sum_{j<h,\ (j,h)=1}1/j$ by $h/\varphi(h)=\prod_{p\mid h}(1-1/p)^{-1}$. Every integer below $h$ occurs after factoring off its prime powers supported on $h$. The other contribution is at least $1/4$ since $x/(1+x)\ge x/2$ on $(0,1]$ and the reduced fractions average $1/2$. Already $\sum_{j=1}^{10}1/j+1/4>D$.

For the remaining nine denominators the finite sums give
$$
 (L_2,L_3,L_4,L_5)=
 \left(\frac73,\frac{103}{40},\frac{313}{105},\frac{5891}{2016}\right),
 \qquad \min_{6\le h\le10} L_h=\frac{980131}{308880}>D.
$$
Among the remaining pairs without $1$ the denominator pair $\{2,3\}$ gives $67/24$. The least cost for the others is $265/84>D$. The exact loop in [replay.py](replay.py) checks all 45 unordered pairs with denominators at most five against the list in §1. It uses the odd power series $2\operatorname{atanh}(1/3)$ with the positive tail bounded by a geometric sum to certify $0.693147<\log2<0.693148$. These strict comparisons complete the classification.

## 6. Exact finite records

Run `python3 -B replay.py` here to reproduce [finite.txt](finite.txt), or add `--details` for the complete JSON records. Each line in the detailed output has a SHA-256 digest in the summary computed without the newline. The finite polynomials are in the argument $\xi$, with primitive integer coefficients in ascending powers and positive leading sign. The records include the signed multiplier, degree, height and coefficient length. The two pairs of endpoint numerators use the shared positive denominator in that record for the target interval and its primitive polynomial value.

A common denominator first clears the entries. Integer Bareiss elimination at consecutive integers and Newton interpolation recover the polynomial, followed by exact content division and a redundant evaluation at $-1$. The replay also tests (6) as a polynomial identity in the common difference at $m+1$ points for sizes $1$ through $6$, three choices of shifts and poles each. The classification and identities use exact arithmetic.

For the fifteen finite records, check (A5) at primes $\sqrt{4(n+\max(s,t))}<p\le4(n+\max(s,t))$ for which neither initial prefix has a hit. Use $v_p(P_n)=-v_p(\lambda_n)$ from the actual primitive scaling. For full matrices, check equality whenever every remaining constant block computed directly from $p^2 M(0)$ is invertible modulo $p$. The detailed records list both sets of primes, with 247 tests altogether including 192 equality checks.

For the finite enclosures the unit is $2^{7n^2+160}$. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ follows by the tangent addition formula and the first-quadrant range of $\pi/4$. Use alternating series with outward rounding. For $G$ expand
$$
 \int_0^1 \frac{-\log x}{1+x^2}\,dx
 =\sum_{j\ge0}\frac{D_j}{2^{j+1}},
 \qquad D_j=\int_0^1(-\log x)(1-x^2)^j\,dx.
$$
The left side equals $G$ by termwise integration of the alternating geometric series, whose integrated absolute series converges. With $C_j=\int_0^1(1-x^2)^j\,dx$ the recurrences are $C_0=D_0=1$, $(2j+1)C_j=2jC_{j-1}$ and $(2j+1)D_j=2jD_{j-1}+C_j$. Integrate with a factor $x^\alpha$ by parts and differentiate at $\alpha=0$. Since $D_j\le1$, the tail after $K$ terms is at most $2^{-K}$. The script uses outward rounding at each step and interval Horner evaluation. Every recorded value interval excludes zero. The rounded logarithms in the summary are diagnostics only.
