# Which primitive denominators can be small?

Use the endpoint $R(n,k)=a/q$ from [the path construction](endpoints.md), with coprime integers $a,q$, $q>0$, and $n\ge1$. Set $E=-\log|G-R|$ and $B=8\log2$. These proofs use the actual reduced denominator.

## 1. Whole intervals of squared prime factors

For $m\ge1$ put
$$
 I_m(n,k)=\left(\frac{2k+4n-1}{2m+1},\frac{2k-1}{2m-1}\right],
 \qquad C_m=\sum_{h=0}^{m-1}\frac{(-1)^h}{(2h+1)^2}.
$$
For every odd prime $p\in I_m(n,k)$ with $p>2m-1$,
$$
             p^2R(n,k)\equiv\chi_{-4}(p)\,C_m\pmod p.                 \tag{1}
$$
If $p$ avoids the numerator of $C_m$, this forces $v_p(q)=2$. In fact take the path horizontally along the bottom to $k$, then vertically. The latter segment has odd denominator factors only in the list $2k+1,2k+3,\ldots,2k+4n-1$. The inequalities defining $I_m$ put the first $m$ positive odd multiples of $p$ entirely within the bottom segment ending at $2k-1$, and put the next one beyond the vertical segment. In the bottom sum $\sum_{l<k}(-1)^l/(2l+1)^2$ the signs at $2l+1=p(2h+1)$ are $\chi_{-4}(p)(-1)^h$. Multiplication by $p^2$ kills every other term modulo $p$. The number $C_m$ is strictly positive by the alternating series inequality. For fixed $m$, it therefore has only finitely many numerator prime divisors.

These bottom-row intervals already settle the regime $n=o(k)$, where the interval with $m=1$ eventually contains every fixed closed subinterval in $2/3<p/k<2$. A second path identifies many squared primes inside the linear-shift range too. Its factorial congruence gives the all-slope bound
$$
 \liminf_{n\to\infty,\ k/n\to t}\frac{\log q}{n}\ge
 h(t)=4t+8-2\{(t+2)\log(t+2)-t\log t\}-4\log2,\quad 0\le t<\infty.   \tag{2}
$$
It also proves that bounded $q^2|G-R|$ on infinitely many endpoints would exclude exact degree two, using the fixed quadratic-form theorem of PR #90. [Prime congruence and quadratic implication](prime-cells.md)

## 2. Exact leading height when $n=o(k)$

We give an upper bound allowing comparison with (1). Write $C=\binom{2n}{n}$, $H_j=\sum_{i=1}^j1/i$, $H_0=0$, and $a_j=\binom{2n}{j}^2/C$. Partial fractions at the $2n+1$ distinct double poles give
$$
 U_n(x)=\sum_{j=0}^{2n}a_j\left\{\frac1{(2x+2j+1)^2}
            +\frac{H_j-H_{2n-j}}{2x+2j+1}\right\}.                  \tag{3}
$$
To recover both coefficients, remove the vanishing squared factor and then evaluate its value and logarithmic derivative at its pole. The identity follows because the proper rational function left after the pole terms are subtracted has no finite pole.

Let $T_s(m)=\sum_{l<m}(-1)^l/(2l+1)^s$ for $s=1,2$. The coefficients $b_j=(-1)^{n+j}a_j$ sum to one, by taking the middle coefficient in $(1-x)^{2n}(1+x)^{2n}$. Symmetry of $b_j$ under $j\mapsto2n-j$ gives $\sum_j b_j(H_j-H_{2n-j})=0$. Substituting (3) into the real error sum and translating each tail by $j$ thus gives
$$
 R(n,k)=\sum_{j=0}^{2n} b_j
 \big\{T_2(k+j)+(H_j-H_{2n-j})T_1(k+j)\big\}.                       \tag{4}
$$
In particular $q$ divides $C\,\operatorname{lcm}(1,\ldots,2k+4n+1)^2$. This is a common clearing bound. Formula (1) concerns the separate question of actual survival after reduction.

If $k\to\infty,\ n=o(k)$, the prime number theorem for the logarithm of the lcm and $\log C\le2n\log2$ give $\limsup\log q/k\le4$. Conversely fix any $J\ge1$ and count (1) for $m\le J$, dividing the log contributions by $k$. Their limit is $4(1-1/(2J+1))$, by telescoping the successive limiting interval lengths. Taking $J\to\infty$ afterwards gives
$$
                         \log q=(4+o(1))k.                             \tag{5}
$$
This includes bounded positive $n$ and any diverging $n=o(k)$. The real error and dyadic precision both have log magnitude $o(k)$ on this scale. Thus the real Roth product and the real–dyadic product each have logarithm $(8+o(1))k$. The proof never assumes a distribution of exceptional primes for a growing $m$.

## 3. Explicit regions ruled out by the height

Put $H(t)=(t+2)\log(t+2)-t\log t$ and $\Phi(t)=4t+8-3H(t)-3\log2$. At each finite limiting slope, (2) and the exact error formulas give
$$
 \liminf\frac{\log(q^2|G-R|)}n\ge 2h(t)-A(t)=2\Phi(t),\qquad
 \liminf\frac{\log(q^2|q|_2^2|G-R||\eta-R|_2)}n
       \ge2\Phi(t)-B .                                                  \tag{6}
$$
In particular the real product grows exponentially for $0\le t\le51/100$ and $t\ge19/20$. The joint product grows exponentially at $t\ge263/100$. Indeed $\Phi'(t)=4-3\log(1+2/t)$ is strictly increasing. Rational enclosures in the replay verify $\Phi(51/100)>0,\ \Phi'(51/100)<0,\ \Phi(19/20)>0,\ \Phi'(19/20)>0$, and $2\Phi(263/100)>B$. More precisely, $\Phi(t)=0$ has two positive roots between $0.510$ and $0.511$, and between $0.949$ and $0.950$. All slopes exterior to the closed interval between them are ruled out for the real product by (6). The remaining shortfall of $h(t)$ below $A(t)/2$ is at most
$$
      -\min_{t\ge0}\Phi(t)=9\log2-8-6\log(1-e^{-4/3})<0.075 .
$$
The equality follows by evaluating $\Phi$ at its unique critical point $2/(e^{4/3}-1)$. The strict numerical bound is certified by rational intervals in the replay. A strict excess over this missing log-denominator mass per row throughout the central interval would retire the real test on the entire family.

## 4. How frequently can an ordinary convergent occur?

Fix any $C_*>0$. Among **all** endpoints $n\ge1,\ k\ge0$ with $q^2|G-R|\le C_*$, there is at most one per sufficiently large $n$. If infinitely many occur, their successive row numbers satisfy
$$
 \liminf \frac{n_{\rm next}}{n}\ge
 \frac{2B+A(51/100)}{A(19/20)}>\frac{147}{50}.                                   \tag{7}
$$
In particular only $O_{C_*}(\log(2X))$ such endpoints can occur at $n\le X$. Taking $C_*=1$ includes every endpoint that is an ordinary continued-fraction convergent of $G$. The assertion concerns endpoints of this construction, independently of how many other rational convergents $G$ has.

By (5), (6), and subsequence compactness, every sufficiently late qualifying endpoint has $51/100<k/n<19/20$. Each bounded row contributes only finitely many by (5). For two distinct qualifying endpoints with $n_1\le n_2$, their cross determinant $z=a_1q_2-a_2q_1$ is a nonzero integer by the distinction of endpoints proved in (3) and (6) of the [endpoint argument](endpoints.md). When $n_2/n_1$ is bounded, the dyadic estimate gives $\log |z|\ge Bn_1-O(\log(n_1+2))$ by divisibility, and at the real place
$$
 |z|\le2q_1q_2 e^{-\min(E_1,E_2)}.
$$
The size condition gives $2\log q_i\le E_i+\log C_*$, hence $|E_2-E_1|\ge 2Bn_1-O_{C_*}(\log(n_1+2))$. The difference $E_1-E_2$ is at most $(A(19/20)-A(51/100))n_1+O(\log(n_1+2))<2Bn_1-O(\log(n_1+2))$ for sufficiently large $n_1$. Only the opposite ordering is possible. Now (4) of the endpoint proof gives (7), also ruling out equal row numbers. Sequences of unbounded index ratio cannot lower the liminf. The same reasoning applies along a sequence satisfying $\log(q^2|G-R|)\le o(n)$.

There is also a consequence at 2 if infinitely many such endpoints exist. One has $A(19/20)<B$. At the candidate endpoints $2\log q\le A(19/20)n+o(n)$ while their dyadic log precision is $Bn+o(n)$. Thus $|\eta-R|_2\le q^{-2-\epsilon}$ for some fixed $\epsilon>0$ on the sequence. The $p$-adic Subspace Theorem on the rational pairs, using coordinate forms at infinity and $X-\eta Y,Y$ at 2, would contradict algebraic irrationality of $\eta$. A rational $\eta$ is also excluded by elementary separation. This implication and the separate quadratic test in the [prime-cell proof](prime-cells.md) require actual existence of the infinite sequence. [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

For comparison, even the joint criterion with a fixed exponential saving has only logarithmically many candidate endpoints. For each $\epsilon>0$, the number at $n\le X$ satisfying
$$
              2\log q\le E+(8n-3s_2(n)-1)\log2-\epsilon n            \tag{8}
$$
is $O_\epsilon(\log(2X))$. By (5)–(6) all sufficiently late candidates have $k/n$ in a fixed compact interval. Write $V=(8n-3s_2(n)-1)\log2$. For two distinct endpoints the nonzero integer cross determinant as above gives
$\log(q_1q_2)\ge\min(E_1,E_2)+\min(V_1,V_2)-\log2$.
If both satisfy (8), then
$$
 |E_1-E_2|+|V_1-V_2|\ge \epsilon(n_1+n_2)-2\log2 .
$$
In each box $Y\le n<2Y$ both $E,V$ are bounded by a fixed multiple of $Y$. Partition their two-dimensional range into squares of side $\epsilon Y/4$. Each square contains at most one candidate for sufficiently large $Y$. Summing over dyadic $Y$ proves the claim. It leaves the actual existence of an infinite sparse subsequence open.
