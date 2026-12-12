# Dyadic constraints on the split Catalan pencil

## 1. Rate check and theorem

The target is M3, exclusion of exact degree two for $G=L(2,\chi_{-4})$ with the odd primitive character modulo four. We prove an arithmetic restriction at **every sufficiently large integer index** on the actual mixed moments. The attained rung is **none**. In particular we do not infer a relation between the algebraic natures of $G\in\mathbb R$ and its second evaluation $\theta\in\mathbb Q_2$.

**Criterion.** Suppose provisionally that $F(G)=0$ for $F(X)=X^2-rX+\sigma$, with $r,\sigma\in\mathbb Q$ fixed. In the product test of §2, cancellation of the linear term modulo $F$ gives a rational value $T_O$ whose denominator divides $\operatorname{den}\sigma$. With two errors of real size at most $\exp(-\delta N)$, the usual test forces $T_O=0$ if the integral matrix $O$ has operator norm at most $\exp((2\delta-\epsilon)N)$ for a fixed $\epsilon>0$. We obtain a larger exponent for matrices with $O_{ij}=0$ unless $i-j\ge d$,
$$
          2\delta+\left(\frac dN-\frac{127}4\right)_+\log 2
          \quad\text{before subtracting }\epsilon .                  \tag{1}
$$
Here $x_+=\max(x,0)$ and $\log$ denotes natural logarithm. For $\delta=1/16$ and $d=40N$ this is $1/8+(33/4)\log2>5.84$. For two column pairs a different test applies. When $F(\theta)\ne0$, a single failure of a specified power-of-two divisibility of the quadratic coefficient in §3 can certify nonvanishing even without an evaluation interval. This remains a test to be met.

The normalization at two is also sharp. In the notation below the joint gcd contributes
$$
            -\nu_2(d_N)\log 2=
                \left(\tfrac{14009}8\log 2+o(1)\right)N^2 .          \tag{2}
$$
This recovers the upper estimate for the cost and proves the matching lower estimate. No fixed leading gain in the joint primitive budget can come from this factor alone, even on a subsequence. This concerns the prime two. The odd-prime and real costs in earlier volume arguments are unchanged here.

**Controls.** These use $d=40N$, $\delta=1/16$ and replace $127N/4$ by its ceiling in (1). The middle column sums the exact $\lambda_i$ of [the dual calculation](dual.md) and the two triangular numbers for the ceilings of $127N/4,85N/4$, divided by $N^2$. This isolates the leading rate computation in bits. Logarithmic errors are omitted. None of these rates is an effective starting-index bound.

| $N$ | Rounded cost per $N^2$ | Shift exponent |
| ---: | ---: | ---: |
| 29 | 1754.781213 | 5.837489 |
| 31 | 1754.545265 | 5.826695 |
| 37 | 1753.990504 | 5.838781 |
| 47 | 1753.380715 | 5.832403 |

For the full arithmetic matrix, the [exact finite replay](replay.py) gives $\nu_2(d_N)=-1964,-7521,-16626$ at $N=1,2,3$ respectively. See §5 for the scope of the other numerical checks.

**Theorem (proved here).** For $n=58N$ use the rational split matrix $B+XA$ defined in [the moment calculation, (M1)](moments.md), with $B+GA$ equal to the real mixed moments. Let
$$
 \mathcal K=\{(u,v)\in\mathbb Z^{2n}:Bu+Av=0\},\qquad
 \mathcal L=\mathrm{rowspan}_{\mathbb Q}[B\ A]\cap\mathbb Z^{2n}.
$$
Use column arrays for all entries. Put $\nu=\nu_2$, $\nu(0)=+\infty$, $S_0=127N/4$ and
$$
 \theta=\frac12\sum_{k\ge0}
   \frac{4^k}{(2k+1)^2\binom{2k}{k}}\quad\text{in }\mathbb Q_2 .
$$
This is $S(0,0)/4$ in (M3), with $\nu\theta=-1$. Denote by $d_N$ the positive rational gcd of all nonzero $n$-minors of $[B\ A]$.

1. For every $w=(u,v)\in\mathcal K$ and $z=(b',a')\in\mathcal L$ one has, uniformly in $0\le j<n$,
$$
   \nu(v_j-\theta u_j)\ge S_0-j-O(\log(N+2)),\qquad
   \nu a'_j\ge j-S_0-O(\log(N+2)).                                   \tag{3}
$$
If the first $d_0\le48N$ coordinates of both $u,v$ vanish, the first bound gains $3d_0/4$. The first nonzero coordinate of any nonzero integral vector killed by $A$ has absolute value at least $2^{53N-O(\log(N+2))}$.
2. The joint matrix has rank $n$ for all large $N$. Formula (2) holds with error $O(N\log(N+2))$, and the same leading coefficient holds for the gcd over all minors of any size $n-o(N)$.
3. For pairs obeying the extra consecutive companion and shift conditions (C1) with $I$ rows and $\ell$ shifts, put $J_0=I+\ell$. If $F(\theta)\ne0$, the first nonzero coordinate of either nonzero vector $u$ or $v$ is divisible by $2^{J_0-O(\log(N+2))}$, and the valuation lower bound decreases by one per subsequent slot. If $F(\theta)=0$, the analogous valuation bound applies to the first $J_0$ moments of $v-(r-\theta)u$ as in (C3). The companion statements do not require $F(G)=0$.
4. The product and modular tests in §§2–3 hold. All implicit constants in the local estimates are independent of the heights and the pairs. Those involving $r,\sigma$ may depend on these two fixed rationals.

**Proof of 1–3.** The identity (M5) expresses the two coefficient directions in a single equality over $\mathbb Q_2$. The [primitive gap estimate and its application](gap.md) give (G2)–(G4), including the first half of (3). The [harmonic reduction and row estimates](dual.md) give the second half of (3), the full rank assertion and (D8)–(D9). The [companion calculation](companion.md) gives part 3, including the restrictions $1\le I$, $0\le\ell$, $I+\ell\le5N$ and $I\ge3$ when $\ell>0$. These proofs use no specialization of $N$ to primes. In particular the auxiliary $P$ in (D1) is a power of two chosen from $N$ for the local calculation.

## 2. Directed products and trace cancellation

Let $w,z$ be as above. Suppose
$$
   \|v-Gu\|_2\le e^{-\delta N},\qquad
   \|b'+Ga'\|_2\le e^{-\delta N}                                     \tag{4}
$$
in Euclidean norm with fixed $\delta>0$. For an integral $n$ by $n$ matrix $O$ define
$$
 \begin{aligned}
 P_O(X)&=(b'+Xa')^{\mathsf T}O(v-Xu)
          =-q_O F(X)+S_O X+T_O,\\
 q_O&=a'^{\mathsf T}Ou,\qquad
 S_O=a'^{\mathsf T}Ov-b'^{\mathsf T}Ou-rq_O,\qquad
 T_O=b'^{\mathsf T}Ov+\sigma q_O.
 \end{aligned}                                                       \tag{5}
$$
If $(Ou,Ov)\in\mathcal K$ or $(O^{\mathsf T}b',O^{\mathsf T}a')\in\mathcal L$, then $b'^{\mathsf T}Ou+a'^{\mathsf T}Ov=0$. In this case $S_O=2a'^{\mathsf T}Ov-rq_O$. No such preservation condition is needed for (1) with the full $S_O$ of (5).

Suppose $O_{ij}=0$ unless $i-j\ge d$, for an integer $0\le d<n$. From (3) we have
$$
 \begin{aligned}
 \nu\big(a'^{\mathsf T}O(v-\theta u)\big)&\ge d-O(\log(N+2)),\\
 \nu q_O&\ge (d-S_0)_+-O(\log(N+2)),\\
 \nu P_O(\theta)&\ge (d+S_0-n)_+-O(\log(N+2)).
 \end{aligned}                                                       \tag{6}
$$
For the first line the two estimates in (3) add at every allowed pair of labels. For the second use $i\ge d$ and integrality. For the third, $j\le n-1-d$ and $\nu(b'_i+\theta a'_i)\ge-1$.

Now impose $S_O=0$. Since $2S_0>n$, (5)–(6) imply
$$
             \nu T_O\ge (d-S_0)_+-O(\log(N+2)).                       \tag{7}
$$
If $F(\theta)=0$ the bound improves to $(d+S_0-n)_+-O(\log(N+2))$. The same improvement holds when $b'^{\mathsf T}Ou+a'^{\mathsf T}Ov=0$ and $2\theta\ne r$, since the first line of (6) then yields
$$
                 \nu q_O\ge d-O(\log(N+2)).                           \tag{8}
$$
Indeed $a'^{\mathsf T}O(v-\theta u)=(r/2-\theta)q_O$. In particular a shift-preserving pair with the stated trace condition must pass (8) when $2\theta\ne r$.

Suppose also $F(G)=0$. Then
$$
        |T_O|=|P_O(G)|\le\|O\|_2 e^{-2\delta N}
$$
where the norm on matrices is the Euclidean operator norm. If $T_O\ne0$, the integer $\operatorname{den}(\sigma)T_O$ has absolute value at least $2^{(d-S_0)_+-O(\log(N+2))}$ by (7). Therefore for every fixed $\epsilon>0$, uniformly for all large $N$ and
$$
         \log\|O\|_2\le (2\delta-\epsilon)N+(d-S_0)_+\log 2 ,
$$
the equation $T_O=0$ is necessary. This is (1). The two improved cases above permit $(d+S_0-n)_+$ in place of $(d-S_0)_+$. Zero matrices are included by convention. The conclusion concerns all products meeting the trace and support conditions. It does not provide a trace-cancelled product with nonzero $T_O$.

There is also a single-pair implication. Under the first inequality of (4), if $(Ou,Ov)\in\mathcal K$ and $Ou=0$, then $Ov=0$ for large $N$ whenever
$$
           \log\|O\|_2\le(\delta+53\log2-\epsilon)N .
$$
Indeed $A Ov=0$ and $\|Ov\|_2\le\|O\|_2 e^{-\delta N}$, so (G4) rules out a nonzero entry. This does not require a trace equation.

## 3. Two column pairs

Let $w=(u,v)$ and $\widetilde w=(\widetilde u,\widetilde v)$ be in $\mathcal K$, each with the first bound of (4). Let $J$ be an integral $n$ by $n$ matrix supported on $i+j\le c$, where $0\le c<2S_0$. Write
$$
 \begin{aligned}
 P_J(X)&=(v-Xu)^{\mathsf T}J(\widetilde v-X\widetilde u)
           = Q_J F(X)+S_J X+T_J,\\
 Q_J&=u^{\mathsf T}J\widetilde u,\qquad
 S_J=rQ_J-u^{\mathsf T}J\widetilde v-v^{\mathsf T}J\widetilde u,\qquad
 T_J=v^{\mathsf T}J\widetilde v-\sigma Q_J .
 \end{aligned}
$$
The first half of (3) gives
$$
                \nu P_J(\theta)\ge 2S_0-c-O(\log(N+2)).               \tag{9}
$$
For $N\ge16$ the loss here can be taken to be $8K$ with the explicit $K$ in [equation (G5)](gap.md). If the respective common prefixes of zero coordinates have lengths $d_0,\widetilde d_0\le48N$, add $3(d_0+\widetilde d_0)/4$ to the right. Suppose $S_J=0$.

* If $F(\theta)\ne0$ and $\nu Q_J+\nu F(\theta)$ is strictly below the lower bound in (9), then $\nu T_J=\nu Q_J+\nu F(\theta)$, hence $T_J\ne0$. This implication holds without a hypothesis at the real place. In particular, for fixed $\epsilon>0$, $F(G)=0$ and $\log\|J\|_2\le(2\delta-\epsilon)N$ force
$$
                   \nu Q_J\ge 2S_0-c-O(\log(N+2)).                    \tag{10}
$$
Indeed $T_J$ must vanish by the same real estimate and fixed denominator as in §2. Thus a failure by a fixed positive multiple of $N$ along an unbounded sequence would contradict the proposed quadratic provided $F(\theta)\ne0$.
* If $F(\theta)=0$, (9) instead gives the corresponding lower bound on $\nu T_J$. If also $F(G)=0$, the real argument forces $T_J=0$ for
$$
            \log\|J\|_2\le (2\delta-\epsilon)N+(2S_0-c)\log2 .
$$
Both statements admit the prefix gain of (9).

The first test is effective on a supplied pair. For $m\ge1$ let $\theta_m$ retain the terms with $k<m$ in the defining series for $\theta$. Their valuations $2k-1-s_2(k)$ are strictly increasing since successive differences equal $1+\nu(k+1)$. Hence
$$
 \nu(F(\theta)-F(\theta_m))
 \ge 2m-1-s_2(m)+\min(-1,\nu r)
$$
by factorization. A smaller $\nu F(\theta_m)$ certifies $\nu F(\theta)$ exactly. If this valuation plus $\nu Q_J$ is below $2S_0-c-8K$, then $T_J\ne0$ when $S_J=0$. For example the additional real condition $\operatorname{den}(\sigma)\|J\|_2 e^{-2\delta N}<1$ would already contradict $F(G)=0$.

For a further size restriction, assume $F$ irreducible over $\mathbb Q$ with $F(G)=F(\theta)=0$. Write $G'=r-G$ and $\alpha=r-\theta$. At each coordinate with $(u_j,v_j)\ne(0,0)$ the rational
$$
        (v_j-G u_j)(v_j-G'u_j)=(v_j-\theta u_j)(v_j-\alpha u_j)
$$
is nonzero with denominator dividing $\operatorname{lcm}(\operatorname{den}r,\operatorname{den}\sigma)$. Its valuation at two is at least $S_0-j-O(\log(N+2))$ by (3) and the fixed lower bound on $\nu(v_j-\alpha u_j)$. Thus
$$
             |v_j-G'u_j|\ge e^{\delta N}\,2^{(S_0-j)_+-O(\log(N+2))}.
$$
This estimate leaves ample room at current real height bounds.

**Open.** An exclusion of a common quadratic for $G$ and $\theta$ would remove the matched case under a degree-two hypothesis. No such exclusion is assumed. In the unmatched case one still needs, for example, an unbounded family of trace-cancelled pairs violating (10) for each candidate $F$, or a different way to rule out the simultaneously short systems. No construction of that kind follows here.

## 4. Distinction from a quadratic model

The row bound in (3) rules out the following entire upper block of the [Pell comparison](scope.md), even with arbitrary choices of the remaining rows. Let $H_*$ be the $n$ by $n$ matrix with entries $N/(i-j)$ if $i-j$ is odd and zero otherwise. Let $a,b,c,d$ be integers satisfying, for a real $\alpha$ and a positive scale $U$,
$$
  ad-bc\ne0,\qquad
  |a|+|b|\le N^{O(1)}U,\qquad
  |c-\alpha a|+|d-\alpha b|\le N^{O(1)}/U .
$$
Suppose the rational row space contains the row indexed by $i=53N-1$ of
$$
              [\,cH_*+dI_n\quad -(aH_*+bI_n)\,] .
$$
Multiply that row by a common odd denominator to obtain an integral row. In the second half, slots $i$ and $i-1$ have valuations $\nu b$ and $\nu(aN)$. But
$$
          1\le |ad-bc|=|a(d-\alpha b)-b(c-\alpha a)|\le N^{O(1)},
$$
so $\min(\nu a,\nu b)\le\nu(ad-bc)=O(\log(N+2))$. At least one of the two slot valuations is therefore $O(\log(N+2))$. This contradicts (3), which would require both to be at least $85N/4-O(\log(N+2))$. The distinction is invariant under any rational change of row basis in these column coordinates. It is independent of the target $\alpha$ and of the separate reciprocal sign test.

## 5. Finite checks

The [replay](replay.py) uses the rational recurrences (M2) and harmonic entries directly. An integer scale clears denominators, with all divisions checked. Its odd part is a unit. For each active matrix the code divides out the common power of two, charges its exponent times the remaining row count to the full-minor valuation, and eliminates a unit pivot. The residual precision decreases by each common exponent removed. Identity pivot columns certify a saturated row basis at the resulting precision. The complementary columns give a basis of the integral kernel. The reported minimum weighted valuations are attained by the computed bases and are below the cutoffs for omitted residues, checked in the code.

The three small-index checks cover (M5)'s two coefficient lists $X,Y$, the largest $j-\nu a'_j$ in the saturated row space, the minimum $j+\nu f_j$ in the slope kernel, and the minimum $j+\nu f_j$ for $f=u,v$ under (C1) with $I=5N$, $\ell=0$, $F=X^2-2$. That polynomial serves only as a control of the case $F(\theta)\ne0$. The Jacobi calculation independently checks integrality, orthogonality and the exact norm valuations in the two parity blocks of [the companion proof](companion.md). The harmonic test uses $P\mathcal H_i^{(1)}$ and $P^2\mathcal H_i^{(2)}$ modulo eight. For $1\le N\le128$ it checks the critical residues, pivot choices and both correction strips of (D5). The code skips off-diagonal differences indivisible by $P/4$ since their scaled entries are automatically even. The $P$ here is always the power of two in (D1).

These finite calculations are author checks. The all-index results follow from the proofs. Full [output](output.txt) and [scope](scope.md) are included.
