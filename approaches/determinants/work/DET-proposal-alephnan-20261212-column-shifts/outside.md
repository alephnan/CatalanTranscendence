# The remaining prime budget

We prove (5) of [the main proof](proof.md), using the [digit formulas](digits.md). We repeat the required parts of the [joint kernel calculation, §§2–4][prev] here to make the arithmetic independent of its review status. The odd-prime argument uses [Litsey v7 §3](https://hexagonmath.org/pdf/2610.00187v7#page=11) and the smoothing at two follows [OpenAI §3][oai].

It suffices to bound every $n$-minor in the two **raw** column pools since the filters are integral. Invertible changes of either pool over local integers preserve any such common bound by multilinearity and inverse expansion. The small odd primes $p\le2\sqrt H$ cost $o(N^2)$ by the entry bounds in §4 of the main proof, and primes above $H$ cost nothing. The entry bounds there use only §2 of that proof and (D1)–(D3).

## 1. The prime two

Write $S(i,j)$ for the convergent dyadic moment sum of §4 of the main proof, used here as a function of the two indices. Its valuation is at least $i-O(\log H)$. By the same telescoping,
$$
 S(i,j)=M^0(i,j)+S(0,0)c_{i-j}+S(0,1)c_{j-i-1}.
$$
Add $S(0,0)A_j^0/4$ to each $B_j^0$. Undoing this shear costs only $O(n)$ powers of two in any minor by expansion with the fixed dyadic parameter.

On the first $m=n-g$ rows of the sheared constant pool, contact and (4) give a row of $S$-terms of valuation at least $i-O(\log H)$ plus $\sum_{a<L}([t^a]D)V_a$. Indeed the other contributions are $-S(0,1)[t^j]D$ and the ordinary $Z^0$ part. The coefficients of $D$ beyond the first $L$ are integral combinations of those first coefficients by division by $(1-t)^h$, truncation and multiplication back. Thus the common rows $V_a$ have entry valuations $\ge-O(\log H)$ by (4), as do the pure second rows, and $v_2([t^a]D)\ge i-a$ by contact.

If $u$ slope columns are selected, they vanish on the last $g$ rows. On a first row $i$ the slope in column $j$ has valuation $\ge j-i-h$. Taking the lowest possible $u$ distinct slope labels and the highest $u$ row indices gives a contribution $\ge u^2+(b-H)u$. For the remaining $m-u$ first rows, use the lowest possible indices $i$ and subtract at most the sum of the $m-u$ largest indices $a<L$. Repetition of $V_a$ in a determinant term gives zero. The bound on the joint minor valuation becomes
$$
 \begin{aligned}
 u^2+(b-H)u+(m-u)^2+(A_0-L)(m-u)-O(n\log H)
 &=2u^2-127Nu+265N^2-O(n\log H)\\
 &\ge -14009N^2/8-O(n\log H).
 \end{aligned}
$$
No condition of distinctness links the two pools.

## 2. The remaining odd primes

Let $2\sqrt H<p\le H$. The slope columns are integral and every raw constant column loses at most two powers by (D1). Write $X_j$ for $p^2 B^0_j$ reduced modulo $p$. For $0\le l<p$, $l\ge H-2p$, only digits $0,1,2$ of $Q$ and $0,1$ of $D$ may occur in this residue. In the vector of row polynomials put
$$
 U_l=2[t^l]Q-\tfrac32[t^l]D,\qquad
 V_l=2[t^{2p+l}]Q-\tfrac32[t^{p+l}]D .
$$
Substituting the first two column labels $J=0,1$ in (D1) gives $X_l=V_l$ and $X_{p+l}=U_l-V_l$ when defined. For $l\le A_0$ we have $U_l=0$.

If $2p\le H$, let $t_0$ count the integers in
$[\max(b,H-2p),\min(p,L-p,A_0))$. For each replace column $p+l$ by the sum with column $l$. At most $n+q-t_0$ constant columns now lose two powers. Any joint minor loses at most $2n-(t_0-q)_+$ in total.

For $2p>H$ a single-digit formula also holds in the central range $\max(b,H-p)\le j<\min(p,L)$,
$$
 pB_j^0\equiv-\sum_{0\le l<H-p}\frac{V_l}{j-l}.
$$
Indeed $|i-j|<p$ for all row monomials, so the boundary $k^\pm$ terms are integral by (D2), and all denominators $j-l$ in (4)'s moment sum are units. After multiplying by $p$, only $i\ge p+l$ contributes to the subtracted sum. For these terms $p m_{i-l-1}\equiv2 E_{2p+l-1-i}$ by (D3). Thus they produce the $Q$ term of the formula. In $Z^0$ only $i=p+l$ can give a pole, with $pZ^0(i,j)\equiv1/(l-j)$. This gives the $D$ term.

Put $j_*=H-p$, $k_*=L-p$ and
$$
 T=(\min(A_0,k_*)-b)_+,\quad
 R_0=(k_*)_++(j_*-b)_+-T,\quad
 F=(\min(b,j_*)-\max(0,k_*))_+.
$$
There are $(j_*-b)_+$ low columns with $b\le l<j_*$ and $(k_*)_+$ high columns $p+l$ with $0\le l<k_*$. Replace each high column with $b\le l<\min(A_0,k_*)$ by its sum with the low column. This leaves $T$ sums losing at most one power and $R_0$ unsummed columns losing at most two. The latter represent $\pm V_l$ for every $0\le l<j_*$ except possibly the $F$ gaps with $k_*\le l<b$. For $l\ge b$ use the low column, and for $l<b$ the high column if available. Subtracting suitable integral multiples of $p$ times unsummed columns from the central columns reduces their first-digit rank to at most $F$ by the single-digit formula. An invertible basis change lifting a basis adapted to this reduction leaves at most $F$ of them losing one power. Thus any joint minor loses at most $\min(2n,n+R_0,2R_0+T+F)$.

These losses divided by $N$ are linear between the following breakpoints of $\theta=p/N$, by direct substitution.

| $\theta$ | $0$ | $59/2$ | $69/2$ | $39$ | $81/2$ | $48$ | $69$ | $70$ | $78$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| loss | $116$ | $116$ | $106$ | $106$ | $103$ | $73$ | $10$ | $8$ | $0$ |

The area is $24733/4$. In particular the two corank intervals in (D4) are charged $2n$. Integration by the prime number theorem, as in the digit proof, gives (5) since $v_p(d_N)$ is the minimum of the joint minor valuations.

[prev]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/arithmetic.md
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf
