# A mixed product which tests the real value in every algebraic degree

Write $G=\beta(2)=L(2,\chi_{-4})$ for the real constant and $\eta\in\mathbb Q_2$ for the dyadic limit of Calegari's recurrence with the sign in PR #41. Use the primitive WZ endpoints $R_i=a_i/q_i=R(n_i,k_i)$ of PR #100, with $q_i>0$. Throughout, take **distinct** indices $(n_1,k_1)\ne(n_2,k_2)$, $1\le n_1\le n_2$, $k_i\ge0$. Different endpoints are different rationals by the two error formulas in that PR. Write $e_i=|G-R_i|>0$, $T_i=q_i^2e_i$, $Q=q_1q_2$ and $W=v_2(R_1-R_2)$. The WZ endpoint normalization and both its local errors are the sole endpoint inputs. [PR #100, pinned endpoint formulas (2), (3), (4), (6)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md)

## 1. The extra real coordinate

The integral point
$$
 x=(q_1q_2,a_1q_2,q_1a_2,a_1a_2)
   =Q(1,R_1,R_2,R_1R_2)
$$
is primitive. For each prime, one coordinate in each primitive pair is a unit, and their product appears in $x$. For $n_1\to\infty$, $R_i\to G\in(0,1)$ uniformly in the shifts, so eventually the maximum-coordinate height is $Q$.

On the coordinates $(X_0,X_1,X_2,X_3)$ use the real forms
$$
 X_0,\quad X_1-GX_0,\quad X_2-GX_0,\quad
 X_3-GX_1-GX_2+G^2X_0.
$$
They form a basis. Their evaluations, divided by $Q$, are $1,R_1-G,R_2-G,(R_1-G)(R_2-G)$. At 2 use the **rational** basis
$$
 X_0,\quad X_1,\quad X_1-X_2,\quad X_3.
$$
Here $v_2(q_i)=1$ and $v_2(a_i)=0$. The four valuations are $2,1,2+W,0$. The two-place product of all eight values is exactly
$$
       P(x)= 2^{-5-W}\,T_1^2T_2^2.                                    \tag{1}
$$
The coefficients of the finite-place forms do not depend on $\eta$. The fourth real form uses two distinct approximants, and is available in the tensor coordinates even when the real errors have different exponential sizes.

The test is computable with rational arithmetic. Let $U_i=U_{n_i}(k_i)$ be the explicit positive horizontal increment before its alternating sign. The signed moment bound gives $U_i/2<e_i<U_i$. Consequently the rational number
$$
       Z=2^{-5-W}(q_1^2q_2^2 U_1U_2)^2
       \quad\hbox{satisfies}\quad Z/16<P(x)<Z.                        \tag{2}
$$
In particular a strict logarithmic power saving is equivalent for $P$ and $Z$ along a sequence with $Q\to\infty$.

## 2. A common interval of prime divisors

Fix any number $r\ge2$ of endpoints, and consider a sequence with $N=\min_i n_i\to\infty$, $n_i/N$ bounded, and all $k_i/n_i$ bounded. On any subsequence on which
$$
                    n_i/N\to\lambda_i,\qquad k_i/N\to\kappa_i
$$
exist, $1\le\lambda_i<\infty$ and $0\le\kappa_i<\infty$. There are constants $0<u<v$ such that every prime $uN<p<vN$ divides every $q_i$ to exponent exactly two for all sufficiently late indices on this subsequence.

In fact use the following result for each individual endpoint from PR #100. At proportional primes $p\le2k+4n$, if
$$
                \{k/p+1/2\}+\{2n/p\}<1,                              \tag{3}
$$
then $v_p(q)=2$ for all sufficiently late indices on the given limiting ray. Sections 1–2 there establish the $p$-adic residue through a positive rational with bounded coarse indices, ensuring that the protected prime survives reduction. Equality of fractional parts on a boundary is avoided below. [PR #100, pinned prime-square proof, (1)–(4)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md)

For any sufficiently small $\delta>0$, choose a positive integer $L$ for which every $2\lambda_i L$ and $\kappa_i L$ lies within $\delta$ of an integer. The elementary simultaneous Dirichlet argument partitions the unit cube into $m^{2r}$ boxes of side $1/m$ and compares $m^{2r}+1$ successive multiples of the vector, with $1/m<\delta$. Put $z=L+h$ with $2\delta<h<3\delta$. Then every fractional part $\{2\lambda_i z\}$ lies strictly between zero and $1/4$, while each $\{\kappa_i z+1/2\}$ lies strictly between $1/4$ and $3/4$, by choosing $\delta$ sufficiently small in terms of the finite list. This also works for $\kappa_i=0$. Restrict $h$ to an interior closed interval. The margins are now uniform, and stable as actual scaled indices approach the limits. For $z=N/p$ in that interval, (3) holds for every endpoint. Since $z>1$ and $n_i\ge N$, the upper cutoffs on $p$ hold. Taking reciprocals supplies a positive interval $(u,v)$. The prime number theorem provides primes there tending to infinity. This proof is qualitative in the slope limits.

## 3. Escape from all rational subspaces

Under the bounds in §2 for $r=2$, no proper rational linear subspace of $\mathbb Q^4$ contains infinitely many $x$ on a sequence with $n_1\to\infty$. Suppose otherwise and choose a nonzero integral linear equation $c_0X_0+c_1X_1+c_2X_2+c_3X_3=0$ there. Pass to a subsequence with the limits in §2. Choose a growing shared prime $p\mid q_1,q_2$ from its common interval. Reducing the equation modulo $p$ gives $c_3a_1a_2\equiv0$. Since both fractions are primitive, these growing primes force $c_3=0$.

Divide the resulting equation by $Q$ and pass to its limit **at 2**. This gives $c_0+(c_1+c_2)\eta=0$. The normalized $\eta$ is irrational by Calegari's Theorem 4.2 and the project identification with the conductor-four value. Hence $c_0=c_1+c_2=0$. Since the original equation was nonzero, it would say $R_1=R_2$, contrary to distinctness. Nothing in this subspace argument assumes algebraicity or irrationality of the real $G$. [Calegari (2005), Theorem 4.2](https://arxiv.org/pdf/math/0408214#page=10) · [PR #62, pinned normalization](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/dyadic.md)

**All-degree criterion.** Suppose there are some $\epsilon>0$ and infinitely many pairs satisfying the bounds in §2 with $Z\le Q^{-\epsilon}$. Then $G$ is transcendental over $\mathbb Q$. If $G$ were algebraic of any finite degree, all real forms in §1 would have algebraic coefficients. The $2$-adic forms are rational. The $S$-adic Subspace Theorem in dimension four would put the primitive solutions of $P(x)\le Q^{-\epsilon}$ in finitely many proper rational subspaces, contradicting the escape just proved. No assumption on transcendence or algebraicity of $\eta$ enters the conclusion. [Schlickewei's Theorem, stated in Evertse (2011), Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

**Unrestricted grid.** In fact the same all-degree conclusion holds for *any* infinite set of distinct endpoint pairs with $Z\le Q^{-\epsilon}$. There is no row-ratio or shift restriction in this version. To see this, first note that $\log(2q)\asymp n+k$ uniformly for $n\ge1$. The upper bound follows from the common clearing factor in PR #100. For the lower bound, any counterexample with $n+k\to\infty$ has a subsequence on which $k/n\to t\in[0,\infty]$. At finite $t$ the lower bound $h(t)=A(t)/2+\Phi(t)$ is at least $A(0)/2-3/40=\log2-3/40>0$, and $n/(n+k)$ is bounded below. At $t=\infty$ use $\log q/k\to4$. This proves the uniform comparison by contradiction and also shows there are finitely many indices of bounded denominator. [PR #100, height formulas (2), (5), (6)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md)

Put $V=W\log2$ and take an infinite subsequence with either $V/\log Q\to0$ or $V/\log Q$ bounded below by a positive constant. In the first case (1)–(2) imply $T_1T_2\le Q^{-\epsilon/3}$ eventually, so one endpoint along a further subsequence has $T_i\le Q^{-\epsilon/6}\le q_i^{-\epsilon/6}$. Its denominators tend to infinity because bounded denominators give only finitely many endpoints and each real error is positive. Rational separation and Roth's theorem exclude all finite degrees. In the second case [the exact distance formulas](dyadic.md) yield
$$
 V\le Bn_1+O(\log(2+n_1+n_2+k_1+k_2))
     = Bn_1+O(\log(2+\log Q)).
$$
Here $B=8\log2$. The height comparison gives $n_1\gg\log Q$, all four indices are $O(n_1)$, and $n_1\to\infty$. The comparable-scale theorem just proved applies. These two cases exhaust every infinite sequence. [Roth (1955), theorem on pp. 1–2](https://www.cambridge.org/core/journals/mathematika/article/rational-approximations-to-algebraic-numbers/EFB89E2873019B246F004FAA06E05A7F)

If infinitely many WZ endpoints have $T_i$ bounded and their successive row ratios have finite liminf, an infinite subsequence of successive pairs satisfies this criterion. PR #100 confines bounded $T_i$ to a compact slope interval. Their dyadic separation has $W\ge8n_1-O(\log(n_1+2))$. Also $\log Q=O(n_1)$ on the comparable subsequence by the common-denominator estimate from PR #100. Thus (1) saves a fixed positive power. The existence and row-density assumptions are both open.

## 4. One explicit height target

Take
$$
 (n_1,k_1)=(n,\lfloor5n/7\rfloor),\qquad
 (n_2,k_2)=(5n,\lfloor25n/7\rfloor).
$$
Set $A=2[(19/7)\log(19/7)-(5/7)\log(5/7)-\log2]$ and $B=8\log2$. The two real log errors $-\log e_i$ are $A n_i+o(n)$ and $W\log2=Bn+o(n)$. Hence (1) gives
$$
 \frac{\log P(x)}n
       =4\frac{\log(q_1q_2)}n-12A-B+o(1).
$$
It follows that the single arithmetic condition
$$
 \boxed{\qquad \liminf_{n\to\infty}\frac{\log(q_1q_2)}n
                      <3A+2\log2 \qquad}                              \tag{4}
$$
would prove transcendence of the real $G$. Indeed the common-denominator estimate gives $\log Q=O(n)$ and the common prime interval gives $Q\to\infty$. The threshold is between $14.931$ and $14.932$. For this specific pair one may take $20/21<p/n<50/51$ in §2: for $1.02<n/p<1.05$, the fractional parts for the limiting indices in (3) are strictly separated from the carry boundary, uniformly even at the ends.

The threshold has an exact integer formulation. With $K=19^{114}/(5^{30}7^{84}2^{28})$ one has $K^{1/7}=\exp(3A+2\log2)$ and $3{,}051{,}642^7<K<3{,}051{,}643^7$ by integer multiplication. In particular
$$
                     q_1q_2\le3{,}051{,}642^n                          \tag{5}
$$
for infinitely many $n$ would suffice, without evaluating either period.

The criterion permits each scalar test to fail by an exponential factor. For example, the illustrative rates $\log q_i/n_i\to (A+2/5)/2$ would give $\log T_i/n_i\to2/5$ but $\log P/n\to 24/5-B<0$. These are hypothetical rates, not observed asymptotics. They respect the necessary determinant bound even if $\gcd(q_1,q_2)=q_1$: for $D=\operatorname{lcm}(q_1,q_2)$ the nonzero integer $D(R_1-R_2)$ gives $\log D\ge \min_i(-\log e_i)+W\log2-O(1)$, whereas the example gives $\log q_2/n\to 5(A+2/5)/2>A+B$. They also exceed the known individual lower bound $h(5/7)=A/2+\Phi(5/7)$. The [exact finite replay](certificate.json) tests the actual denominators. Establishing (4) requires an infinite primitive-height estimate.
