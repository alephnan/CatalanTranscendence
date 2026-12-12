# Individual divisors and short trace equations for the split Catalan pencil

## 1. Rates, decision and theorem

The target is M3, exclusion of exact degree two for $G=L(2,\chi_{-4})$ with the primitive odd character modulo four. The attained rung is **none**. We prove local restrictions and a quantitative nonvanishing test for short integral pairs on the actual moment matrix. We do not produce the required nonzero products at unbounded indices.

Use the [split matrix](moments.md) with $(n,b,q,g,h)=(58,9,3,5,3)N$ for positive integer $N$. Write
$$
     \mathcal K=\{(u,v)\in\mathbb Z^{2n}:Bu+Av=0\}.
$$
A short pair here means any $w=(u,v)\in\mathcal K$ with
$\|v-Gu\|_\infty\le e^{-\delta N}$ for fixed $\delta>0$. The theorem assumes no existence or count of short pairs. Statements with a height cap specify it separately. Let $\theta$ be the dyadic sum of the rational Ramanujan series for $G$, given in [the moment calculation](moments.md) by $S(0,0)/4$. Write $\nu=\nu_2$ with $\nu(2)=1$.

**Criterion.** Fix $r,\sigma\in\mathbb Q$, $\sigma\ne0$, and $F(X)=X^2-rX+\sigma$. For an integral matrix $J$ on the first $m+1$ slots of each of two short pairs, with zero-based labels $0,\ldots,m$, put
$$
 \begin{aligned}
   P_J(X)&=(v-Xu)^{\mathsf T}J(\widetilde v-X\widetilde u)
          =Q_J F(X)+S_J X+T_J,\\
   Q_J&=u^{\mathsf T}J\widetilde u,\qquad
   V_J=v^{\mathsf T}J\widetilde v,\qquad
   T_J=V_J-\sigma Q_J,\\
   S_J&=rQ_J-u^{\mathsf T}J\widetilde v-v^{\mathsf T}J\widetilde u .
 \end{aligned}                                                       \tag{1}
$$
Only the indicated slots are used. If $S_J=0$ and $F(G)=0$, then $T_J=P_J(G)$ has absolute value at most $|J|_1 e^{-2\delta N}$, where $|J|_1=\sum |J_{ij}|$. The elementary fixed-denominator test forces $T_J=0$ below the exponent $2\delta$ for $\log |J|_1/N$. We increase this threshold using a prime product $D_m$ and an explicit dyadic exponent $s_m$,
$$
 \begin{aligned}
   D_m &=\prod_{\substack{p\ {\rm prime}\\81N+3<2p,\ p<69N-m}}p,\\
   K_0 &=2\lceil\log_2(156N+2)\rceil+10,\qquad
   s_m=\lceil127N/4\rceil-m-4K_0 .
 \end{aligned}                                                       \tag{2}
$$
Take $0\le m\le28N$. For $m=o(N)$ the prime number theorem and (2) give
$$
   N^{-1}\log D_m\longrightarrow d_*=57/2,\qquad
   s_m\log(2)/N\longrightarrow e_*=(127/4)\log 2 .
$$
The conditions and the new thresholds are as follows. Each threshold is for strict separation in the exponent by a fixed positive amount.

| Hypotheses in addition to shortness | Forced equation | Threshold for $m=o(N)$ |
| --- | --- | ---: |
| $x^{\mathsf T}v=0$ | $x^{\mathsf T}u=0$ | $\delta+d_*+e_*$ |
| $F(G)=0,\ S_J=0,\ D_m^2\mid V_J$ | $T_J=0$ | $2\delta+2d_*+e_*$ |
| $F(G)=0,\ S_J=V_J=0$ | $Q_J=0$ | $2\delta+2d_*+2e_*$ |

The first row uses the log of the vector $\ell^1$ norm divided by $N$. At $\delta=1/16$ the three limits exceed $50.5,79.1,101.1$, respectively. The middle row needs one extra congruence. With $F(\theta)\ne0$, a failure of the stronger dyadic bound on $Q_J$ in (6) below would certify $T_J\ne0$. No common-polynomial exclusion is assumed here.

**Three controls.** Use $m=\lfloor\sqrt N\rfloor$, $\delta=1/16$, and compute $\log D_m$ from the actual primes. The two cost columns are divided by $N$. The last three columns give the corresponding thresholds from (2), omitting fixed constants depending on $G,r,\sigma$ and any safety margin. Logs are natural except in the explicit base-two formula. These are controls of the rates, with no claim of an effective cutoff.

| $N$ | $\log D_m/N$ | $s_m\log(2)/N$ | Single | Congruence | Zero |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 | 28.478234 | 21.962747 | 50.503482 | 79.044216 | 101.006963 |
| 16384 | 28.484133 | 21.992870 | 50.539503 | 79.086136 | 101.079006 |
| 65536 | 28.488570 | 22.002262 | 50.553332 | 79.104401 | 101.106663 |

**Theorem (proved here).**

1. For every prime $p$ with $81N+3<2p<140N$, the projection of $\mathcal K$ onto $u\bmod p$ has exactly the support and linear conditions in [equations (L1)–(L3)](lift.md). In particular
$$
             u_j\equiv0\pmod p\quad\text{unless}\quad
             \max(0,69N-p)\le j<p-12N .                              \tag{3}
$$
Every individual slot inside this interval is nonzero on some integral pair modulo $p$. This sharpness assertion has no shortness condition. The same calculation gives the exact valuation (L5) of the gcd of full minors of $[B\ A]$ at these primes.
2. The three implications in the table hold with the uniform finite-size budgets of §2. The first, second and third implications use $G\ne0$, $r\ne2\theta$ and $r\ne\theta$, respectively. These hold for every rational $r$ by positivity of $G$ and the [independent calculation](eta.md) of the known irrationality of $\theta$. Under the separate hypothesis $F(\theta)\ne0$, the middle implication also gives (6).
3. At $m=o(N)$, $\delta=1/16$ and prefix height $\|v\|_\infty\le e^{418N}$ on these slots, the common space in §3 has dimension at most nine, uniformly over arbitrary finite collections of short pairs. The [symmetric product bounds](tensors.md) give dimensions at most eleven and thirteen for the two corresponding annihilators and force (T2) under $F(G)=0$. The [weighted version](weighted.md) covers the entire arrays under the corresponding full height cap with dimension at most $202$, and gives a mixed prefix and suffix test with log norm threshold exceeding $80.1$ per $N$. For total length $e^{o(N)}$, the [common denominator estimates (H1)–(H2)](heights.md) hold after choosing a cutoff in the stated intervals.

**Proof of part 1.** Starting from the rational reduction in [the moment note](moments.md), the [odd-prime proof](odd.md) uses the first two digits in [the entry calculation](digits.md). The leading digit permits a low coefficient to be paired with another one exactly $p$ slots higher. The second digit puts any surviving pair into the differential system (O10). A determinant order count and the rational-function identity (O11) exclude it. This gives (3), including for arbitrary $p$-adic integral-output inputs of $B$. The [lifting proof](lift.md) imposes the remaining central conditions, then proves surjectivity of (L6) to lift the admissible residues to the kernel. This last step matters because integrality of $Bu$ alone does not express the equation $Bu+Av=0$.

## 2. Uniform arithmetic and product tests

At every $N\ge16$, (3) and [the explicit gap calculation (G2), (G5)](gap.md) give
$$
                 D_m\mid u_j,\qquad
              \nu(v_j-\theta u_j)\ge s_m \quad (0\le j\le m).         \tag{4}
$$
Indeed each prime in (2) has $69N-p>m$. The dyadic assertion uses the integral valuation and rounds the lower bound upwards. We use $\nu(0)=+\infty$.

For the first implication in the table take an integral vector $x$ with $x^{\mathsf T}v=0$. Then $D_m\mid x^{\mathsf T}u$ and $\nu(x^{\mathsf T}u)\ge s_m+1$ since $\nu\theta=-1$. If nonzero, this integer has absolute value at least $D_m 2^{s_m+1}$, while
$$
             |G|\,|x^{\mathsf T}u|\le |x|_1 e^{-\delta N}.
$$
Thus $x^{\mathsf T}u=0$ as soon as $|x|_1<|G| D_m\,2^{s_m+1} e^{\delta N}$.

For the product implications put $E=v-\theta u$ and $\widetilde E=\widetilde v-\theta\widetilde u$ in $\mathbb Q_2$. Suppose $S_J=0$. Then
$$
  (r-2\theta) Q_J
       =u^{\mathsf T}J\widetilde E + E^{\mathsf T}J\widetilde u,
  \qquad
  Q_J F(\theta)+T_J=E^{\mathsf T}J\widetilde E .                      \tag{5}
$$
In particular $\nu Q_J\ge s_m-\nu(r-2\theta)$ and
$$
             \nu T_J\ge t_m=\min(2s_m,\ s_m+\nu F(\theta)-\nu(r-2\theta)).
$$
When $D_m^2\mid V_J$, the integer $\operatorname{den}(\sigma)T_J$ is divisible by $D_m^2$, since $D_m^2\mid Q_J$. Thus a nonzero $T_J$ has
$$
             |T_J|\ge D_m^2 2^{t_m}/\operatorname{den}(\sigma).
$$
This remains a valid lower bound for negative $t_m$. Under $F(G)=0$ we conclude that $T_J=0$ whenever
$$
     |J|_1 < e^{2\delta N}D_m^2 2^{t_m}/\operatorname{den}(\sigma).
$$
If $F(\theta)\ne0$, it follows by (5) that
$$
                       \nu Q_J\ge 2s_m-\nu F(\theta).                 \tag{6}
$$
Independently of $F(G)$, a strict failure of (6) with $S_J=0$ gives $\nu T_J=\nu Q_J+\nu F(\theta)$ and hence $T_J\ne0$.

If instead $V_J=0$ exactly, (5) gives
$$
       \nu Q_J\ge 2s_m-\nu\big(\theta(\theta-r)\big).
$$
Indeed $T_J=-\sigma Q_J$ and $F(\theta)-\sigma=\theta(\theta-r)$. For nonzero $Q_J$ its odd divisibility gives a real lower bound on $|\sigma Q_J|$. Therefore $F(G)=0$ and
$$
     |J|_1< e^{2\delta N}|\sigma|D_m^2
                         2^{2s_m-\nu(\theta(\theta-r))}
$$
force $Q_J=0$. This last test only requires nonzero $Q_J$ to contradict a proposed quadratic once its other hypotheses hold. It does not require $F(\theta)\ne0$.

These implications are uniform over all supplied pairs and coefficients. If $m=o(N)$, then $t_m\ge s_m-O_{r,\sigma}(1)$ for large $N$, which gives the stated thresholds. Finite valuations of the fixed expressions in $\theta$ can be certified by truncation when nonzero. Indeed the term valuations in $\theta$ are $2j-1-s_2(j)$ with successive differences $1+\nu(j+1)$, so the next term gives the exact truncation error valuation. One can also replace $t_m$ by the explicit weaker value using $\nu F(\theta)\ge\min(-2,\nu r-1,\nu\sigma)$.

## 3. Common linear relations

The arguments above allow concatenation of any finite lists of prefixes, since (4) is simultaneous and the bounds use $\ell^1$ coefficient norms. In particular take $m=o(N)$ and $\delta=1/16$, and concatenate the coordinates of all selected $v$ prefixes into one vector $V$ and those of their partners $u$ into $U$. Assume $\|V\|_\infty\le e^{418N}$. No bound on the number of selected pairs is required. Write
$$
       W=\operatorname{span}_{\mathbb Q}
          \{x\in\mathbb Z^{\dim V}:x^{\mathsf T}V=0,\quad
                                          |x|_1\le e^{50.5N}\}.
$$
By the first implication both $U,V$ belong to $W^\perp$ for all large $N$. Moreover $\dim W^\perp\le9$. Otherwise choose ten coordinate directions independent modulo $W$. The integer box on those directions with coordinates between zero and $\lfloor e^{50.5N}/10\rfloor$ maps injectively under $x\mapsto x^{\mathsf T}V$, since a collision would give a nonzero difference in $W$. But the box has $\exp((505+o(1))N)$ points and its integer values have magnitude at most $\exp((468.5)N)$, a contradiction. The space may vary with $N$ and with the collection.

This rank statement concerns two concatenated vectors in the same space of coefficient arrays. It gives no upper bound of nine for the rank of the collection of original pairs. The [tensor](tensors.md), [all-label](weighted.md) and [height](heights.md) proofs give the extensions in part 3 of the theorem. To exclude degree two one still needs, for example, a nonzero $Q_J$ in the last test for every proposed quadratic, or a violation of (6) in its stated range for each proposal with $F(\theta)\ne0$ together with an independent argument for the other case. No such construction at unbounded indices is proved.

## 4. Finite evidence

The [standard-library replay](replay.py) computes the rational raw tables, with a shared scale and checked integer divisions. For $N=1,2,3$ it tests (O3) and (A3) in the raw ranges used here at every prime $39N<p<70N$. It also checks the differential identity for $R$ coefficientwise. At every prime satisfying (O1) for those three sizes it constructs $B$ by the exact filters and the slope block by the binomial coefficients in (M1). The common integer scale of the raw tables has valuation three, so dividing the scaled constant matrix by $p$ gives $p^2 B$ up to a unit. Elimination modulo $p^2$ gives the first two pivot counts. After the unit pivots, the active rows are divisible by $p$ and are divided once for the next layer. Tracking the forward row operations on $A$ modulo $p$ tests the residual slope rank in (L6). In detail, one can adjoin the columns $p^2 A$ and strip each common factor on the active rows of the full array. After the two layers their residual slope block is just the forward-transformed $A$. The unscaled residual $B$ columns need no role in this last rank check.

The free columns after both pivot layers give a basis modulo $p$ on which the script tests (L2), the complete list of individually possible labels and (L4). The raw checks also verify the two entry formulas giving (A2), and test (L8) on individual powers $S=t^s$ in its range. In the output, counts for (A3), (A2) and (L8) refer respectively to paired row and column labels, central raw entries, and pairs $(s,l)$. Each summed rank list totals the two successive pivot counts and the residual slope rank over the designated primes.

For [the dyadic exceptions](eta.md) the replay compares the two series through index $287$ and tests the recurrence valuation and denominator assertions for $1\le m\le64$. The first omitted term of $\theta$ has valuation $2\cdot288-1-s_2(288)$, above all precisions needed there even after division by two. Finally it computes the three rate controls by sieving the prime products in (2). Ranks and identities are exact. The log-rate displays are floating-point illustrations. See [the output](output.txt) and [source record](scope.md). The proofs of the all-index statements are independent of the finite tests.
