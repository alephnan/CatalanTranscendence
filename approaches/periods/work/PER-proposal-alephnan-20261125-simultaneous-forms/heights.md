# What the primitive denominators would have to do

We use only the explicit rational approximants $r_s$ of [the construction](construction.md), with even $n$, $m=dn$. For $d=2,3$ let $q>0$ be the least common multiple of the reduced denominators of the $r_s$, and $p_s=qr_s$. Then $(q,p_1,\ldots,p_d)$ is a primitive integer vector. Let $H$ be its maximum absolute coordinate. All $0<\beta(s)<1$ and the real errors tend to zero, so $H=q$ eventually. By (5)–(6) of [the dyadic proof](dyadic.md), $v_2(q)=1$ eventually in both families.

## An upper bound for the actual heights

For $d=2,3$ one has
$$
 \limsup_{n\to\infty,\ 2\mid n}\frac{\log H}{n}
 \le b_d+d\log2+2d^2,\quad
 b_d=\max_{0\le x\le d}
 \left[d\log d-(d-x)\log(d-x)-x\log x
      +d\{(1+x)\log(1+x)-x\log x\}\right],                            \tag{10}
$$
with $0\log0=0$. In particular the heights are at most exponential in $n$. Every coefficient $c_k$ is integral at odd primes. For any such prime $p$, the polynomial $\binom{X}{n}$ maps $\mathbb Z_p$ to $\mathbb Z_p$ by continuity and integrality at nonnegative integers, so this applies at $X=n+k-1/2$. Consequently so are $B$ and all $D_j$. The odd part $L$ of $\operatorname{lcm}(1,\ldots,2m-1)$ therefore has $L^d A_s$ integral at every odd prime for $1\le s\le d$. At 2, $v_2(B)=-d\,v_2(n!)$, while $v_2(A_s/B)\ge-1$ at all large even indices. Thus $2^{d v_2(n!)+1}L^d$ clears the whole rational vector before primitive reduction. The prime number theorem in the form $\log L=2dn+o(n)$ and the positivity of $B$ finish the bound. Indeed $n^{-1}\log B\to b_d$ by uniform Stirling estimates on the $m+1$ positive summands (the half-integer shift incurs $O_d(\log(n+2))$). [Prime number theorem in the Chebyshev-function normalization](https://dlmf.nist.gov/27.2)

## The two-place criterion for weight two

With $d=2$ denote by $h_n$ the primitive height of the *single* rational $r_2$, without requiring its denominator to carry $r_1$. A sufficient condition for at least one of the real $G=\beta(2)$ and the dyadic $\eta=\beta_2(2)$ to be transcendental is
$$
 \liminf_{n\to\infty,\ 2\mid n}\frac{\log_2 h_n}{n}<\frac{15}{2}.       \tag{11}
$$
In fact suppose both local numbers were algebraic, possibly in different number fields. On the primitive pair $(p,b)$, $r_2=p/b$, take the independent real forms $X-GY,Y$ and dyadic forms $X-\eta Y,Y$. Here $h_n=b$ and $v_2(b)=1$ eventually. Their product of local sizes equals $b^2|b|_2^2|r_2-G|\,|r_2-\eta|_2$ and is bounded by $h_n^2\,2^{-15n+o(n)}$. A strict margin in (11) gives a fixed-power saving in $h_n$, since (10) bounds it exponentially. The two-place subspace theorem then puts these pairs in finitely many rational lines. Their rational slopes converge to the irrational $G$, a contradiction. The latter irrationality is also enough to ensure that $h_n$ tends to infinity. The two local numbers need no common embedding for this implication. [Schlickewei's subspace theorem, formulation in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) · [OpenAI's irrationality result, pinned source](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)

A stronger strict height exponent $9/2$ in place of $15/2$ would by Roth's theorem identify the *real* $G$ as transcendental from its $2^{-9n+o(n)}$ ordinary error alone. Neither strict inequality is proved here. These are sufficient conditions using the exhibited error bounds. Unmeasured extra precision at either place could change a numerical threshold. The integer conductor-four beta values and the primitive denominators in this argument are distinct from those for the two scalar Padé families of #47. [Earlier scalar bounds, #47](https://github.com/alephnan/CatalanTranscendence/pull/47)

## A cubic forces a uniform primitive-height lower bound

For $d=3$, at every sufficiently large even index,
$$
 \log_2 H\ \ge\ (20/3-o(1))\,n.                                      \tag{12}
$$
This already holds for the common height of the two odd-weight coordinates with their unit coordinate. To verify this version, take $q$ to be their reduced common denominator, which is odd eventually by (5)–(6). The proof below also applies to the full denominator, where $v_2(q)=1$.

We use $\beta(1)=\pi/4$, $\beta(3)=\pi^3/32=2\beta(1)^3$. For instance the latter follows at $x=\pi/2$ in the Fourier identity $\sum_{k\ge1}\sin(kx)/k^3=\pi^2x/6-\pi x^2/4+x^3/12$ on $[0,2\pi]$, obtained by twice integrating the sawtooth sine series. Set
$$
 Z=p_3 q^2-2p_1^3\in\mathbb Z.
$$
The real bound (3) applied to the two positive limits gives $|Z|\le q^3 2^{-11n+o(n)}$, by factoring the difference of cubes. At 2, (6) gives $v_2(r_1)\ge6n-O(\log n)$ and $v_2(r_3)\ge9n-O(\log n)$, so $v_2(Z)\ge9n-O(\log n)$. If $Z\ne0$ combine the two inequalities to obtain (12).

If $Z=0$, write $r_1=u/v$ in lowest terms with $v>0$. It is nonzero eventually by the positive real limit, and $v$ is odd by its positive dyadic valuation. Now $2u^3/v^3=r_3$ has denominator exactly $v^3$. Also $|u|\ge 2^{6n-O(\log n)}$ and $v\asymp |u|$ by the real limit. Thus $q\ge v^3\ge 2^{18n-O(\log n)}$, giving (12) in the exceptional branch too.

For comparison, suppose only real $G$ were algebraic. Its known irrationality and transcendence of $\pi$ imply that $1,\beta(1),G,\beta(3)$ are linearly independent over $\mathbb Q$. The natural four-coordinate subspace test uses the real form $p_2-Gq$ with the three coordinates $q,p_1,p_3$, and the four rational coordinate forms at 2. The estimates here bound the real factor by $H^4 2^{-11n+o(n)}$, and the dyadic factor by $2^{-15n+o(n)}$. Thus $\log_2 H/n < 13/2-\epsilon$ on an infinite subsequence would give a fixed-power saving. Equation (12) rules out this particular height hypothesis at every large even index. This obstruction is confined to the sufficient estimates above. For example an exceptionally small actual error at $G$ is compatible with (12). Also, quite generally each nonzero integer $p_s$ has $|p_s|_2 H\ge1$ when $|p_s|\le H$. A real-only fixed-power saving using just the two small *rational* dyadic companion coordinates would already force a Roth-exponent improvement for the rational approximation to real $G$. These observations distinguish an obstruction to the proposed test from a degree exclusion or a relation between periods.
