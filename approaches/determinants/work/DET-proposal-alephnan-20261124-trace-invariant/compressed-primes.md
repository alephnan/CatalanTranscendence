# Primitive values of the compressed pencil through size 5,000

Fix a rational trace $r$ of reduced denominator $q>0$. Use the sign shift $e$ and the compressed pencil from [the construction](construction.md). Its rational root is $B_n/A_n$ in lowest terms, and $\lambda_n=B_n/A_n-Y>0$ for $Y=G^2-rG$. Define
$$
 R_n(q)=\prod_{\substack{p>n\\p^2\mid q}}p.
$$
We obtain
$$
\begin{aligned}
 |A_nY-B_n|&>R_n(q)^{-4} &&(155\le n\le5000),\\
 |A_nY-B_n|&>2^{n/2}R_n(q)^{-4} &&(494\le n\le5000).
\end{aligned}
$$
In particular the first interval gives values greater than one for every squarefree denominator and whenever all repeated prime factors of $q$ are at most $n$. Because $R_n(q)^4\le q^2$, the second interval also gives values greater than one for **every** trace with $q\le2^{n/4}$. For every **integer** trace the primitive values exceed one throughout $18\le n\le5000$. The ranks used for these bounds are computed for both shifts. Positivity is used for the shift selected by the sign of $r-2G$.

## A prime factor after primitive normalization

Let $n<p$, where $p>7$ is prime. Every prefix used has $j\le2n-1$. The polynomial $(1-h(y)^j)/(1+y)$ has degree at most $2j-1$ for $j>0$. For $0\le k<2j$ its coefficient of $y^k$ is
$$
 (-1)^k2^{-j}\sum_{a\ge k+1-j}\binom ja ,
$$
where the binomial coefficient vanishes outside $0\le a\le j$. Indeed the polynomial division subtracts $(-1)^k2^{-j}\sum_{a\le k-j}\binom ja$ from $(-1)^k$. The same tail formula is zero at $k\ge 2j$ and also gives the zero prefix at $j=0$ for $k\ge0$.

Integrating each monomial divides its coefficient by $(2k+1)^2$. All such odd bases are less than $8p$, so the only candidates divisible by $p$ are $tp$ for $t=1,3,5,7$. Each has $p$-valuation one. For $\ell_t=(tp-1)/2$ put
$$
 C_{j,t}=2^{-j}\sum_{a\ge\ell_t+1-j}\binom ja,\qquad
 M_j=\sum_{t\in\{1,3,5,7\}}\frac{(-1)^{(t-1)/2}}{t^2}C_{j,t}\quad\text{in }\mathbb F_p .
$$
Then $p^2s_j\equiv(-1)^{(p-1)/2}M_j\pmod p$ by multiplicativity of the sign on odd residues modulo four. If $p^2\nmid q$, then $v_p(r)\ge-1$, so $p^4(s_j^2-rs_j)\equiv M_j^2\pmod p$. Write $W=(w_{i+j})_{i,j<n}$ and $U=p^4W$. It follows that
$$
 \det(M_{e+i+j}^2)_{i,j<n}\ne0\ \Longrightarrow\ p^4\mid A_n
 \qquad (p^2\nmid q).
$$
Indeed $\det(U-p^4Z\mathbf1\mathbf1^{\mathsf T})$ has unit constant term and linear coefficient in $p^4\mathbb Z_{(p)}$. Its unique rational root therefore has reduced denominator divisible by $p^4$. This argument permits additional powers in $A_n$.

Let $P_{n,e}$ be the product of all primes $p>\max(n,7)$ for which the displayed reduced determinant is nonzero. The first nonzero prefix for such a prime is at $m=\lceil(p+1)/4\rceil-e$, as proved in [the boundary calculation](arithmetic.md). For $n<m+1$ the first row is zero. Consequently $p<4n$ for every prime in $P_{n,e}$, and
$$
 A_n\ \ge\ P_{n,e}^4/R_n(q)^4.
 \tag{1}
$$
A zero reduced determinant gives no conclusion from this test. For example, $p=59$, $n=17$, $e=0$ is singular despite lying strictly past the first boundary. For $r=2$ the direct replay gives $\det U\equiv413=7\cdot59\pmod{59^2}$ and $\mathbf1^{\mathsf T}\operatorname{adj}(U)\mathbf1\equiv53\pmod{59}$. The latter is the determinant of the second-difference matrix of size $n-1$, by changing basis from the coordinate vectors to the first vector and all adjacent differences. The rational root $\det U/(p^4\mathbf1^{\mathsf T}\operatorname{adj}(U)\mathbf1)$ therefore has $v_{59}(A_{17})=3$.

## A lower bound uniform in the trace

Put $b=1/8$ and $L=b^2$. In the variable $y=x^2$ the original measure has density $(-\log y)/(4\sqrt y(1+y))\ge1/12$ on $0<y<1/2$. The increasing map $y\mapsto y(1-y)/2$ takes this interval onto $(0,b)$ with derivative at most $1/2$, so the measure of the magnitude has density at least $1/6$ there. The product of two independent copies therefore has density on $(0,L)$ at least
$$
 \frac1{36}\int_{t/b}^{b}\frac{du}{u}=\frac1{36}\log(L/t)\ge\frac{1-t/L}{36}.
$$
The positive pencil contains this product with weight $t^e\ge t$. For any real polynomial $Q$ of degree at most $n-1$ with $Q(1)=1$, set $M=\max_{[0,L]}|Q|$. Markov's inequality gives $\max|Q'|\le2(n-1)^2 M/L$. On an interval of length $l=L/(4n^2)$ adjacent to a maximizer inside $[0,L]$ we have $|Q|\ge M/2$. Over any interval of this length the integral of $t(1-t/L)$ is at least $l^2/4$ because the minimum occurs at an endpoint by symmetry and concavity, and $l\le L/2$. Hence the squared norm in the positive pencil is at least $b^4 M^2/(9216n^4)$.

The exterior coordinate for $1$ on $[0,L]$ is $2/L-1=127$, and the Chebyshev inequality gives $M\ge1/T_{n-1}(127)\ge254^{-(n-1)}$. Taking the minimum over $Q$ yields
$$
 \lambda_n> 2^{-26}n^{-4}254^{-2(n-1)} .
 \tag{2}
$$
The fixed-trace rate from the larger interval in the original proof is sharper asymptotically. Formula (2) is uniform even as $r$ approaches $2G$.

For integer traces, the first three alternating terms give $8/9<G<8/9+1/25$ and hence $|r-2G|>1/8$. On the negative axis write $t=-u$. The first component of the positive measure then dominates $u\,du/48$ for $0<u<b$ since its mass there is at least $|r-2G|u^e\,du/6$. Apply the same Markov argument on $[-b,0]$, now using length $b/(4n^2)$ and $\int_J u\,du\ge |J|^2/2$. The exterior coordinate for evaluation at $1$ is $17$ on this interval. We obtain
$$
 \lambda_n\ge \frac{b^2}{6144n^4}34^{-2(n-1)}>2^{-19}n^{-4}34^{-2(n-1)}.
$$

## Exact finite comparisons

The [replay](prime_mask.py) checks (1) and (2) by comparing $P_{n,e}^4$ against the integer $D_n=2^{26}n^4 254^{2(n-1)}$. For the exponential bound it checks $P_{n,e}^8>2^nD_n^2$. The full range contains 8,437,533 regular triples $(p,e,n)$ and 1,793 singular triples from the first boundary onward. The largest failing size for $P_{n,e}^4>D_n$ is 154 at $e=0$ and 144 at $e=1$. For the exponential comparison the largest failures are 493 and 356. For the integer-trace comparison $P_{n,e}^4>2^{19}n^4 34^{2(n-1)}$ below size 155 the last failures are 17 and 13. Sizes from 155 onward are covered by the first comparison. A failed comparison makes no assertion about the actual primitive value.

The [finite-field enumeration](prime_mask.cpp) computes all sizes for a given prime together. Pascal's identity gives
$$
 C_{j+1,t}-C_{j,t}
 =2^{-(j+1)}\left(2\binom{j}{\ell_t-j}+\binom{j}{\ell_t-j-1}\right).
$$
All upper binomial arguments are below $2p$. The low base-$p$ digit suffices after ruling out a carry, by $(1+X)^p=1+X^p$ in the field. For the moment sequence $a_k=M_{e+k}^2$, compute the successive shortest linear recurrences by Berlekamp–Massey. Each strict increase in their order gives precisely a size at which the Hankel determinant is nonzero, within the available $2n-1$ moments. [Massey, *Shift-Register Synthesis and BCH Decoding*, IEEE Transactions on Information Theory 15 (1969), sections III–IV](https://crypto.stanford.edu/~mironov/cs359/massey.pdf)

For the rank correspondence, write $\Lambda(X^j)=a_j$. Before an increase at discrepancy index $k$, the current monic recurrence $C$ of order $m$ gives $\Lambda(X^iC)=0$ for $0\le i<k-m$ and $\Lambda(X^{k-m}C)\ne0$. The new order is $m+g$ with $g=k+1-2m>0$. Use the basis of monomials through degree $m-1$ followed by $C,XC,\ldots,X^{g-1}C$. Its Gram matrix has zero off-diagonal blocks, and its lower block has zeros before the anti-diagonal and the nonzero discrepancy on that anti-diagonal. Starting with the empty order, induction gives a nonsingular leading minor at the new order. Every intermediate size has a zero first row in the truncated lower block. If the sequence stops before another increase, its final recurrence lies in the kernel of every remaining tested larger size. This also explains why a general invertibility assertion at all sizes would be too strong.

The standard-library Python control computes rational $s_j$ from the polynomial definition and uses direct modular elimination on 1,164 reduced determinants through $p=113$ and $n=24$. The C++17 enumerator is optional for this control. The full 5,000-size replay compiles it in a temporary directory and checks the above integer comparisons. An independent Euclidean-algorithm scan cross-checked the nonzero sizes through 1,200. The full prime-window rows have SHA-256 `a052ca361853816ff0b9818932b16418a5e8492bdaf8d31a1d8568b568dbc3fb`. The small default run stops at size 300. All runs can start from the package directory.

~~~sh
python -B prime_mask.py --direct-only
python -B prime_mask.py
python -B prime_mask.py --limit 5000
~~~

This follow-up uses the trace-invariant package at PR #51 revision `1d3bee7ec6c43547912b96c28c12b045b7bbf217`. It preserves its original replay and certificate.

A proof in the large-index limit still needs a uniform count or weight bound for the nonzero reduced determinants, or an upper bound on the actual primitive slopes along a successful subsequence. The finite comparisons do not control indices above 5,000 and establish no new algebraic-degree exclusion.
