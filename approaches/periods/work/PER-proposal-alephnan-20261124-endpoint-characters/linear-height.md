# Exponential-height lifts from an explicit scalar Padé basis

Let $F(z)=\sum_{r\ge0}(-z)^r/(2r+1)^2$, $f(u)=F(u/(2-u))$, $y=u-1$ and $G=f(1)$. Fix $1<\lambda\le3/2$. Put $n=(5^k-1)/2$ and $M=\lfloor\lambda n\rfloor$. Given any fixed integral $S(X)$, for all sufficiently large $k$ there exists an integral $P(y,X)$ with
$$
 \deg_yP\le n,\quad \deg_XP\le 1+\deg S,\quad
 P(u-1,f(u))=O(u^M),\quad P(0,X)\equiv S(X)\pmod5,
 \quad H(P)\le \exp\big((7+10\log2+o(1))n\big).                  \tag{1}
$$
Here $H$ is the maximum absolute coefficient in the centered $y^iX^a$ basis. The constant $7+10\log2<14$ is independent of the fixed auxiliary power bound and of $\lambda$ in this range. One can alternatively require the **exact** endpoint $P(0,X)=d_nS(X)$ with $d_n\in\mathbb Z$, $d_n\equiv1\pmod5$, at height at most $\exp((14+20\log2+o(1))n)$. The construction starts from a $5$-integral local lift and reduces its coordinates along a full rational spanning set of small integral forms. It does not require those forms to generate the integral kernel.

This improves the [general determinant lift](local.md) of height $\exp(O(n^2))$ on the stated single-condition profiles. It gives a smaller Taylor ratio than the original $19/12$. The rank and norm arguments of [the all-degree criterion](all-degrees.md) also permit $1<\lambda\le3/2$, with the cost and conformal exponents at the chosen $\lambda$. Their required height exponent tends to zero with auxiliary degree and remains open.

## A bounded spanning set for the whole scalar kernel

Work first with $A(z)+B(z)X$, both polynomials of degree at most $n$. Set $t=M-n-1$; for each fixed $\lambda$ in (1), eventually $t\ge1$ and $2t\le n+1$. For $a_j=j-1/2$ ($0\le j\le n$), $r_i=n+1+i$ ($0\le i<t$) and $D(x)=\prod_{j=0}^n(x-a_j)$, associate to each polynomial $p(x)$ of degree at most $n$ the partial fractions
$$
 \frac{p(x)}{D(x)}=\sum_{j=0}^n\frac{c_j}{x-a_j},\qquad
 c_j=\frac{p(a_j)}{D'(a_j)},\qquad B_j=[z^j]B=(-1)^jc_j.
$$
This is a rational isomorphism between $p$ and $B$. Set $A=-[BF]_{\le n}$, with the bracket denoting Taylor truncation. For $r>n$,
$$
 [z^r]BF=-\frac{(-1)^r}{4}\left(\frac pD\right)'(r).
$$
The remaining matching equations are therefore $p'(r_i)=\ell_i p(r_i)$ where $\ell_i=D'(r_i)/D(r_i)=\sum_j1/(r_i-a_j)$.

Here are basis polynomials for this system. The binomials in the argument $x$ are falling factorials divided by the factorial of their lower index. Write $H_i=\sum_{m=1}^i1/m$ with $H_0=0$, and set
$$
 C(x)=\binom{x-r_0}{t},\qquad
 L_i(x)=\binom{x-r_0}{i}\binom{r_{t-1}-x}{t-1-i}.
$$
Take $n!$ times each of
$$
 C(x)^2\binom{x+1/2}{v}\quad(0\le v\le n-2t),\qquad
 L_i(x)^2\{1+(x-r_i)[\ell_i-2(H_i-H_{t-1-i})]\}\quad(0\le i<t).   \tag{2}
$$
The first group is empty at $2t=n+1$. The $L_i$ have value $\delta_{ih}$ at $r_h$, and their product formula gives $L_i'(r_i)=H_i-H_{t-1-i}$. A member of the second group (before multiplication by $n!$) has value one and derivative $\ell_i$ at $r_i$, and double zeros at the other nodes. Subtract these polynomials with suitable coefficients from any solution to match all its values. The residual is divisible by $C^2$, and its quotient expands uniquely in the binomials of the first group. All degrees in (2) are at most $n$. This proves both independence and spanning, of dimension $n+1-t$.

### Height in the centered basis

At a half-integer $w$, the denominator of $\binom{w}{m}$ divides $2^{2m}$. Indeed for any odd prime $q$, among $m$ consecutive factors of the numerator in $\prod_{i=0}^{m-1}(2w-2i)$ at least $\lfloor m/q^v\rfloor$ are divisible by $q^v$ for every $v\ge1$. At 2 the denominator has valuation at most $m+v_2(m!)\le2m$. Also $|\binom{w}{m}|\le 2^{\lceil|w|\rceil+m}$ by comparing the product with an ordinary binomial.

At $a_j$ we have $n!/D'(a_j)=(-1)^{n-j}\binom nj$. The half-integer binomials in the squares in (2) have common denominator dividing $2^{4t}$. Each slope $\ell_i-2(H_i-H_{t-1-i})$ has denominator dividing $U=\operatorname{lcm}(1,\ldots,2M+1)$ and absolute value $O(\log n)$. The factor $x-r_i$ costs at most one additional factor of 2 in the denominator. The ordinary binomials $\binom{a_j+1/2}{v}=\binom jv$ are integral. Consequently $2^{4t+1}U$ clears every $B_j$ in the displayed basis. The raw magnitudes are at most $2^{7n+O(\log n)}$: the product defining $L_i(a_j)$ is at most $2^{3n+O(1)}$ since its two absolute upper arguments total at most $5n/2+O(1)$ and its lower indices total at most $n/2$; then square and use $\binom nj\le2^n$. For the first group $|C(a_j)|\le 2^{3n/2+O(1)}$ suffices. All factors from the slopes and $a_j-r_i$ have polynomial growth.

For $A$, also clear $V^2$, where $V=\operatorname{lcm}(1,\ldots,2n+1)$, from the coefficients of $F$ through $n$. The convolution costs a factor at most $n+1$ in ordinary size. By the prime number theorem $\log(UV^2)\le(7+o(1))n$, while $4t\le2n+O(1)$. Finally substitute
$$
 (1-y)^n\left[A\left(\frac{1+y}{1-y}\right)+B\left(\frac{1+y}{1-y}\right)X\right].
$$
This is an invertible rational change of coefficients (a degree-$n$ homogeneous linear change of variables, with determinant $2$ up to sign on the two underlying variables). Each transformed monomial has coefficient length at most $2^n$. The change preserves the order at the Taylor origin and takes the endpoint to $A(1)+B(1)X$. We have thus obtained a full integral spanning set with centered height at most $\exp((7+10\log2+o(1))n)$. The use of rational spanning, instead of an index estimate for this particular integral list, matters in the next step. [Prime number theorem](https://dlmf.nist.gov/27.2)

## Passing from a local witness to a bounded lift

In any integral kernel, suppose integral vectors $v_1,\ldots,v_m$ span its rational solution space and have coefficient height at most $K$. For an integral witness $w$ in this space write $w=\sum_i b_i v_i$ over $\mathbb Q$. For any positive integer $q$ the vector
$$
 w-q\sum_i \lfloor b_i/q+1/2\rfloor v_i
$$
remains in the kernel, agrees with $w$ modulo $q$ in every coefficient, and has height at most $qmK/2$. For an additional homogeneous integral equation $e(v)=0$, if some $e(v_j)\ne0$ then the vectors $e(v_j)v_i-e(v_i)v_j$ for $i\ne j$ span the intersection. When $e$ selects a centered coordinate their heights are at most $2K^2$. If $e$ vanishes identically the original basis already suffices.

For clarity, an integral witness is available directly in $z$. Let $g(z)=5^{2k}F(z)$ with $n=(5^k-1)/2$. Before $M<2n$, its coefficients are $5$-integral and its first unit is the coefficient at $n$. Indeed the first index whose odd denominator base is divisible by $5^k$ is $n$, while no next power of 5 occurs. In the series modulo $z^M$, the columns $z^i$ for $0\le i<n$ and $z^i g$ for $0\le i<M-n$ have a unit triangular minor modulo 5. They span over $\mathbb Z_{(5)}$. Represent $(1-z)^{-1}$ by a combination $U_0(z)+V_0(z)g(z)$ of these columns. Then
$$
 1+(z-1)\{U_0(z)+5^{2k}V_0(z)X\}
$$
matches exactly, has degree at most $n$ in $z$ and has constant endpoint 1. Clear the denominators by an integer congruent to 1 modulo 5 and perform the centered substitution above. This gives an integral witness $w$ with exact constant endpoint congruent to 1 modulo 5. The same argument works when $M=2n$.

Apply the reduction lemma to $q=5$ and (2). This retains an endpoint congruent to 1 (its linear coefficient may be a multiple of 5). Multiplication by $S$ gives (1), with height growth by at most $\|S\|_1$. To retain an exact constant endpoint, apply the lemma in the intersection cut out by the one centered coordinate $[y^0X]P=0$. This proves the second bound.

For the **exact constant** case the conformal estimate gives $1\le |d_n|\le H(P_0)\exp(-L n+o(n))$, $L=\lambda\log(3+\sqrt8)-\log4$, on the scalar precursor $P_0$. For exact endpoints $d_nS$ with $S(G)\ne0$ the same exponent lower bound on height follows directly. The congruence-only assertion in (1) allows a nonconstant scalar endpoint; it has no such fixed-value lower bound from this argument. The restriction $2t\le n+1$ ensures the degree-$2t-1$ cardinal Hermite polynomials in (2) lie in the prescribed space. This proof yields no large-index spanning assertion at $\lambda=19/12$. [Conformal endpoint estimate, PR #50](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md)

## Exact endpoints and moving primes at every ratio below two

A different argument supplies a single form throughout $1<\lambda<2$, including $\lambda=19/12$. Here $n$ runs through all sufficiently large positive integers and the fixed prime 5 need not be a unit at the endpoint. For
$$
 1-\lambda/2<\theta<2-\lambda,\qquad
 C_{\lambda,\theta}=4+(1+\theta)\log 2+
 \frac{2(\lambda^2-1)+\theta(\lambda-1)\log 2}{2-\lambda-\theta},
$$
and every $c>C_{\lambda,\theta}$, there exists a centered integral one-contact scalar form of height $\le e^{cn}$ with exact nonzero constant endpoint. Multiplication by a fixed $S$ gives endpoint $d_n S$ for some integer $d_n\ne0$ at the same exponential rate. At $\lambda=19/12$ and $\theta=21/100$, $C_{\lambda,\theta}<20$. Thus one obtains height at most $e^{20n}$ for all sufficiently large $n$ at the original ratio.

To prove this, put $m=\lfloor\theta n\rfloor$, $M=\lfloor\lambda n\rfloor$, and in the $z$ variable require $B=(z-1)^m V$ where $\deg V\le n-m$. Use only the $M-n-1$ homogeneous equations $[z^r]BF=0$ for $n+1\le r<M$. Each row has denominator dividing $D_r=\operatorname{lcm}(1,\ldots,2r+1)^2$ and its absolute value on inputs of height $H$ is at most $(n+1)2^mH$. Indeed the coefficients of $F$ have absolute values at most one, and $(z-1)^m$ has coefficient length $2^m$. Compare all integer inputs in $[0,\lfloor e^{hn}\rfloor]^{n-m+1}$ against the joint image in the cleared row coordinates. The image contains at most
$$
 \prod_{r=n+1}^{M-1} \big(1+2D_r(n+1)2^m e^{hn}\big)
$$
possible outputs. Since $\log D_r=4r+o(r)$ by the prime number theorem, the input log-count minus the output log-bound, divided by $n^2$, tends to
$$
 (2-\lambda-\theta)h-2(\lambda^2-1)-\theta(\lambda-1)\log2 .
$$
If this number is positive, two distinct inputs give a nonzero integral difference $V$ of height at most $e^{hn}$ satisfying all the tail equations. Form $A=-[BF]_{\le n}$ and clear the pair by $D_n$. This costs $\exp((4+o(1))n)$; forming $B$ costs at most $2^m$ and forming the truncated convolution costs at most $n+1$ more. The centered substitution costs at most $(n+1)2^n$ as above.

It remains to show that stripping a common endpoint zero gives a *constant* nonzero endpoint. Any nonzero pair $A_*,B_*$ of degree at most $v$ has contact order at most $2v+1$. For a proof write
$$
 \frac1{(2r+1)^2}=\int_0^1x^r\,d\mu(x),\qquad
 d\mu(x)=\frac{-\log x}{4\sqrt{x}}\,dx .
$$
If the pair matched through $z^{2v+1}$, put $Q(x)=\sum_{j=0}^v(-1)^j[z^j]B_*\,x^{v-j}$. The rows $r=v+1,\ldots,2v+1$ would yield $\int x^{r-v}Q(x)\,d\mu(x)=0$. By taking their linear combination with the coefficients of $Q$, one obtains $\int xQ(x)^2\,d\mu(x)=0$. Positivity gives $Q=B_*=0$, and then $A_*=0$. This argument is on rational or real coefficient pairs.

If $A$ were divisible by $(z-1)^m$ too, division would preserve the order at zero, while the reduced pair would have degree at most $n-m$ and $M\ge2(n-m)+2$ for large $n$. This contradicts the preceding bound. Centering takes $z-1$ to $2y/(1-y)$, preserving the multiplicity at the endpoint. Divide the centered integral pair by its entire common power of $y$. Its height cannot grow and its constant-in-$X$ coefficient has nonzero endpoint value; its linear-in-$X$ coefficient still vanishes there. This proves the asserted $C_{\lambda,\theta}$.

Since $0<|d_n|\le e^{O(n)}$, at most $O(n/\log n)$ primes in $[n^2,2n^2]$ divide this endpoint scalar. Their proportion is $O(1/n)$ by the prime number theorem. For every other prime $q$ in that interval, scale by the representative of $d_n^{-1}\bmod q$ in $[1,q-1]$ and multiply by $S$. The same bound $e^{20n}$ holds at $19/12$ since the intermediate exponent can be chosen strictly below 20 and the extra factor is polynomial in $n$. This proves a raw prescribed residue at these moving primes. The proof does not control $v_5(d_n)$ at $19/12$. In characteristic zero the exact scalar multiple has the same nonconstant rational factors as $S$. For $S(G)\ne0$ its height still obeys the exact-value lower bound above.

The [rational replay](linear_height_check.py) verifies the spanning set and a complete fixed-prime reduction example; compare the [saved certificate](linear-height-output.txt). Run `python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/linear_height_check.py --check` from the repository root. The replay supplies finite controls for the proof above.
