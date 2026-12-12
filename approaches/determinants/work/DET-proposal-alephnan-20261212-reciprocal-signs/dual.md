# The dual space and the primitive factor

We use [the two coefficient identities](moments.md) and [the gap estimate (G1)](gap.md). Here
$$
 S_0=127N/4,\quad T_0=85N/4,\quad
 s_0=\lceil149N/4\rceil,\quad t_0=\lceil107N/4\rceil,\quad
 D=69N-1,\quad E=48N-2.
$$
Thus $D-s_0=S_0+O(1)$ and $E-t_0=T_0+O(1)$. For the harmonic reduction choose
$$
                  P=2^a\le78N<2P,\qquad Q=P/2 .                      \tag{D1}
$$
These are auxiliary powers of two. In particular $39N<P\le78N$. All estimates below hold for every sufficiently large integer $N$, with no primality or subsequence restriction.

## 1. Two reversed lists

Let $y_i$ for $A_0\le i<C$ and $y^0_k$ for $L\le k<C$ be row multipliers in $\mathbb Q_2$. Denote the resulting row of $[B\ A]$ by $(b',a')$ and put
$$
 \begin{aligned}
 U(t)&=\sum_{r=0}^{m-1}2^r y_{C-1-r} t^r,
 & V^*(t)&=\sum_{r=0}^{m-1}2^r y_{A_0+r}t^r,\\
 d_k&=\sum_{i=A_0}^{k-1} c_{k-i-1} y_i &&(A_0<k<L),\\
 d_k&=y^0_k &&(L\le k<C).
 \end{aligned}
$$
This reuses $V_k$ from (M3) as a row functional, distinct from the scalar polynomial $V^*$. Equations (M3) and (M4) give
$$
 \begin{aligned}
 a'_j &=4(-1)^h 2^{j-D}[t^{D-j}]g_* U &&(0\le j<n),\\
 d_{L-1-j} &=2^{j-E}[t^{E-j}]H_2 V^* &&(0\le j\le E),\\
 b'+\theta a' &=\sum_{i=A_0}^{C-1}y_i S_i+\sum_{k=A_0+1}^{C-1}d_k V_k .
 \end{aligned}                                                       \tag{D2}
$$
Normalize the upper coordinates by
$$
 \lambda_i=\max\{s_0-(C-1-i),\, t_0-(i-A_0)\},\qquad
 y_i=2^{\lambda_i}\widetilde y_i .
$$
The two normalized series $2^{-s_0}U$ and $2^{-t_0}V^*$ have coefficients integral in $\widetilde y$, with at least one of them primitive whenever $\widetilde y$ is primitive.

**A matrix of nearly full precision.** Take $K=\lceil c_2\log_2(N+2)\rceil$ with fixed $c_2$ large enough for the losses in (G1) and the entry estimates. Define an integral matrix $J$ on the $m$ coordinates $\widetilde y$ by the following output lists,
$$
 \begin{array}{ll}
 \alpha_j=2^{-s_0}[t^{D-j}]g_* U & (0\le j<r_1=\lceil S_0\rceil+K),\\
 \beta_j=2^{-t_0}[t^{E-j}]H_2 V^* & (0\le j<r_2=\lceil T_0\rceil+K).
 \end{array}                                                         \tag{D3}
$$
For all sufficiently large $N$ these lengths are within the ranges of (D2). For every nonzero $\widetilde y$,
$$
                  \nu J\widetilde y\le\nu\widetilde y+K.             \tag{D4}
$$
By scaling assume $\widetilde y$ primitive. In the first series $2^{-s_0}U$, the coefficient of index $r$ has valuation at least $t_0-s_0+2r-(m-1)$, hence at least $2K-O(1)$ for $r\ge r_1-1$. For the second series the bound is $s_0-t_0+2r-(m-1)$ and is at least $2K-O(1)$ for $r\ge r_2-1$. Apply (G1) to a primitive one of these series with gap length $r_1$ or $r_2$ and first index $D-r_1+1$ or $E-r_2+1$. Both first indices are positive. Taking $K$ larger than the bound in (G1) proves (D4). In particular some $m$-row square submatrix of $J$ has determinant of valuation at most $mK$. Indeed the Smith exponents over $\mathbb Z_2$ are each at most $K$ by (D4), and their sum is the minimum valuation of such minors. This proof uses no harmonic reduction.

## 2. Detecting the harmonic rows

For any scalars $z_k\in\mathbb Q_2$ we claim
$$
 \nu z_k\ \ge\ 2a-1+\nu\left(\sum_{\ell=48N}^{C-1}z_\ell V_\ell\right)
           \qquad(48N\le k<C).                                      \tag{D5}
$$
The valuation on the right is the minimum over the original $n$ filtered columns. The proof uses three row scales. This lets the argument cover every position of $P$ relative to the interval of row indices.

**Row and column changes.** Temporarily use raw rows
$$
   W_i(f)=-\omega[x^i]\phi_f-\tfrac32 Z^0(t^i,\phi_f).
$$
The rows $V_k$ expand $t^k(1-t)^h$ in these rows. Use integral unimodular elimination on $48N\le k<C$ to obtain rows
$$
      W_i+\sum_{s=48N}^{51N-1} b_{is} W_s
                \qquad(51N\le i<78N),\qquad b_{is}\in\mathbb Z.
$$
Indeed the expansion in powers $k+h$ has leading coefficient $(-1)^h$, a unit. Eliminate the earlier powers down to $51N$ in ascending order of the leading exponent.

For each such $i$ choose a label $j_i$ and a scale $c(i)$ as follows.

| Type | Range | $j_i$ | $c(i)$ |
| --- | --- | --- | --- |
| Low | $i<P$ | $i$ if $i<L$, otherwise $i-Q$ | $Q^2$ |
| Ordinary | $i\ge P$ and either $i<L$ or $i-P\ge9N$ | $i$ if $i<L$, otherwise $i-P$ | $P^2$ |
| Exceptional | $i\ge P,\ i\ge L,\ i-P<9N$ | $i-Q$ | $PQ$ |

All labels lie in $[9N,L)$ outside $[45N,48N)$. Labels from $i<L$ equal $i\ge51N$. For $i\ge L$ the low labels lie in $[31N,Q)$, the ordinary labels in $[9N,39N)$ and the exceptional labels satisfy
$$
           Q\le i-Q<\min(Q+9N,78N-Q)\le43.5N,\qquad i-Q\ge31N.
$$
The labels are distinct. Indeed low labels from $i\ge L$ require $P>70N$ and hence preclude ordinary labels there. Exceptional labels require $P>61N$ and then ordinary labels from $i\ge L$ are below $17N$. Within each type the translation in the upper range is injective.

Complete each $x^{j_i}$ to a test column $\phi_f$ by adding integral multiples of $x^j$, $45N\le j<48N$. Subtract $x^{45N}$ times the Taylor polynomial of $x^{j_i-45N}$ at one through order $q-1$. The Taylor coefficients are integral by the generalized binomial formula, also for negative exponent. After subtraction the polynomial has order at least $b$ at zero and $q$ at one and degree below $L$, so $f$ is integral with degree below $n$.

**Raw residues.** Scale each transformed row by $-\frac23 c(i)$. The contribution with $\omega$ becomes even for large $N$. First evaluate $c(s)Z^0(s,j)$ at a raw index $48N\le s<78N$ and $9N\le j<L$, extending the type rules to $s\in[48N,51N)$. There are three cases.

1. If $s<P$, then $P>48N$, $Q>24N$ and $Q<s<P=2Q$. For $j<P$, the quantity $Q^2 Z^0(s,j)$ is integral with reduction $\mathbf1_{s\equiv j\bmod Q}$. Indeed on the diagonal precisely the denominator $Q$ contributes to the scaled sum of reciprocal squares modulo two. Off the diagonal the harmonic difference has valuation at least $-\nu Q$. A nonzero difference $s-j$ divisible by $Q$ must equal $Q$, in which case the harmonic interval includes $Q$. For $j\ge P$, we have $0<j-s<22N<Q$, so $\nu(j-s)\le a-2$ and the harmonic difference has valuation $-a$. The scaled entry is integral.
2. For an ordinary $s$, $P\le s<2P$ and $j<2P$. By the same diagonal and off-diagonal calculation, $P^2 Z^0(s,j)$ is integral with reduction $\mathbf1_{s\equiv j\bmod P}$.
3. For an exceptional $s$, $0<s-j<P$. The harmonic difference has valuation $-a$ for $j<P$ and at least $1-a$ for $j\ge P$. Hence $PQ Z^0(s,j)$ is integral with reduction $\mathbf1_{j=s-Q}$, since $\nu(s-j)\le a-1$ and equality requires $s-j=Q$.

These reductions all vanish on the column correction exponents $45N\le j<48N$. In case 1 use $s-Q<Q\le39N$, in case 2 use $s-P<39N$, and in case 3 use the bound $s-Q<43.5N$.

**The square minor.** In the low block each low label is congruent modulo $Q$ to its own index. All raw low indices including correction rows lie in $[48N,P)$ of length less than $Q$. Thus the low rows have identity reduction on the low labels, and the low correction rows vanish there.

The ordinary raw rows have identity reduction on ordinary labels, since the interval $[48N,78N)$ is shorter than $P$. They vanish on every low or exceptional label. Indeed labels from $i<L$ can only match their own raw index in that interval. A low label from $i\ge L$ requires $P>70N$, leaving no ordinary raw rows. With exceptional labels $P>61N$, ordinary raw indices $s$ have $s-P<17N$, so cannot match these labels, which are between $31N$ and $43.5N$. Exceptional raw rows detect only their own labels by case 3.

Finally the elimination terms $W_s$ with $48N\le s<51N$ have either low or ordinary type. For a transformed low row these corrections are low. For a transformed ordinary row low corrections acquire a factor four and ordinary corrections have no matching label. For a transformed exceptional row $P>61N$, so the corrections are low and acquire a factor two. Thus the scaled evaluation matrix is integral, block upper triangular modulo two in the order low, ordinary, exceptional, with identity diagonal blocks.

Its inverse is integral. Express the original combination of $V_\ell$ in the transformed basis and then divide the new coefficients by the scales $-\frac23 c(i)$ to use this evaluation matrix. The minimum valuation of the resulting coefficients equals the minimum valuation on the test columns. This is at least the valuation on the original columns. Every scale has valuation at least $2a-1$, and the unscaled row change is unimodular. This proves (D5).

## 3. Integral row pairs

Suppose $(b',a')\in\mathbb Z_2^{2n}$. Then
$$
 \begin{aligned}
   \nu y_i &\ge\lambda_i-O(\log(N+2)),&
   \nu y^0_k &\ge2a-2,\\
   \nu a'_j &\ge j-S_0-O(\log(N+2)),&
   \nu d_k &\ge (195N/4-k)_+-O(\log(N+2))\quad (A_0<k<L).
 \end{aligned}                                                       \tag{D6}
$$
Here $x_+=\max(x,0)$. To see this, let $\delta=\nu\widetilde y$. Equation (D2) gives
$$
  \nu d_k\ge\delta+195N/4-k\quad(A_0<k<L),\qquad
  \nu(y_i S_i)\ge\delta+195N/4-O(\log(N+2)).
$$
The first bound follows from $t_0-E+(L-1-k)=t_0+A_0+1-k$. Remove from the last line of (D2) the $S_i$ terms and the terms with $k<48N$. Since $\nu(b'+\theta a')\ge-1$, (D5) gives
$$
  \nu d_k\ge 2a-1+\min\{-1,\delta+3N/4-O(\log(N+2))\}\qquad(48N\le k<C).
                                                                        \tag{D7}
$$
If $\delta<-3K$, (D4) supplies an entry of (D3) of valuation at most $\delta+K$. By (D2) the corresponding $a'_j$ or $d_{L-1-j}$ has valuation at most $\delta+2K+O(1)$. For the second list the label $L-1-j$ exceeds $48N$ for large $N$. Both alternatives are impossible, by integrality or (D7). Thus $\delta\ge-3K$, including when all upper multipliers are zero, and (D6) follows. Applied to zero output, this argument and arbitrary rescaling force all multipliers to be zero. In particular $[B\ A]$ has rank $n$ over $\mathbb Q_2$, hence also over $\mathbb Q$.

## 4. Common factor of full minors

Let $d_N$ be the positive rational gcd of all nonzero full minors of $[B\ A]$, defined by clearing denominators and dividing the integer gcd by the same denominator. Use $d_N=0$ if all full minors vanish. Then
$$
    \nu d_N=-\dfrac{14009}{8}N^2+O(N\log(N+2))\qquad(N\to\infty).                                                         \tag{D8}
$$
When the rank is full, $\nu d_N$ equals the base-two logarithm of the Haar measure of the set $\mathcal R$ of multipliers giving integral output, with $\mathbb Z_2^n$ of measure one. This follows by reducing the map to Smith form after clearing denominators. A diagonal entry of valuation $e$, of either sign, admits inputs in $2^{-e}\mathbb Z_2$ of measure $2^e$.

For the lower bound use integral $\widetilde y$ and $y^0_k\in 2^K\mathbb Z_2$. Impose
$$
   \nu\alpha_j\ge\lceil S_0\rceil-j+K,\qquad
   \nu\beta_j\ge\lceil T_0\rceil-j+K
$$
over the two lists of (D3). Each congruence costs at most its right-hand side in bits of log measure, since these are integral linear forms in $\widetilde y$. Outside each list the corresponding normalized coefficients are automatically integral. By (D2) all $a'_j,d_k$ have valuation at least $K$, and the $y_i S_i$ terms have valuation at least $195N/4-O(\log(N+2))$. Thus $b'$ is integral as well. Including the change $y_i=2^{\lambda_i}\widetilde y_i$, the log measure is bounded below by
$$
        -\sum_i\lambda_i-\tfrac12(S_0^2+T_0^2)-O(N\log(N+2)).
$$

Conversely (D6) bounds the pure coordinates by $\nu y^0_k\ge2a-2$. Integrality of $a'$ and $\nu d_{L-1-j}\ge-1$ on the second list give
$$
         \nu\alpha_j\ge S_0-j-O(1),\qquad
         \nu\beta_j\ge T_0-j-O(1).
$$
Keep an $m$-row minor of (D3) of valuation at most $mK$. This discards $O(\log(N+2))$ conditions, each costing at most $O(N)$ bits. On the retained rows the inverse determinant contributes at most $mK$ bits to log measure. The total upper bound on log measure in the original coordinates is therefore
$$
        -\sum_i\lambda_i-\tfrac12(S_0^2+T_0^2)+O(N\log(N+2)).
$$
Finally,
$$
 \begin{aligned}
 \sum_i\lambda_i
 &=N^2\int_0^{53}\max(107/4-x,x-63/4)\,dx+O(N)
   =\tfrac{16341}{16}N^2+O(N),\\
 (S_0^2+T_0^2)/2&=\tfrac{11677}{16}N^2.
 \end{aligned}
$$
These add to $(14009/8)N^2$. This proves (D8).


## 5. Sublinear deletions

Let $d_{N,k}$ denote the positive rational gcd of all nonzero minors of size $n-k$ in the same joint matrix, with arbitrary row and column choices. Then
$$
    \nu d_{N,k}=-\tfrac{14009}{8}N^2+O(N\log(N+2)+kN)
                 \qquad(0\le k<n).                                   \tag{D9}
$$
Indeed all Smith exponents are at least $-O(N)$ by the entry bounds (M3)–(M4) and the valuation of $c_j$. In the other direction (D6) places the entire multiplier lattice inside $2^{2a-2}\mathbb Z_2^n$ for large $N$, since $\min\lambda_i\ge(11/2)N-O(1)$. Thus every Smith exponent is at most $2-2a$. The minimum valuation of minors of size $n-k$ is the sum of the smallest $n-k$ exponents, by Cauchy–Binet in both directions through the integral unimodular basis changes. Dropping the other $k$ terms costs $O(kN)$, which gives (D9). In particular every $k=o(N)$ gives the same leading coefficient. This statement takes a common gcd over the full pool of minors at that size.
