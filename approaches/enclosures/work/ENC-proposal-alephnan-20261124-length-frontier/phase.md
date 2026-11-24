# Independent search by factoring the first power of the tail

Write $x=G$, $S=2^{104}$ and let $B$ be the table resolution. The input table has integer entries $p_j$ satisfying $p_j\le Sx^j\le p_j+1$ for $-32\le j\le1024$. The driver constructs this independently of the other search. Repeated forward differences of the sequence $(2j+1)^{-2}$ give its Euler transform. The $k$th difference at zero is the integral of $(1-u^2)^k(-\log u)$ on $[0,1]$, between zero and one. The first 280 transformed terms therefore enclose $G$ to width $2^{-280}$. Auxiliary arithmetic rounds outwards on a finer dyadic grid, including powers of $1/x$ for negative indices. Every output center is explicitly checked against its two bounds. [Driver](phase.py) · [Integer enumeration](phase.cpp)

For a normalized polynomial of length $L$, add or subtract $p_j$ for each coefficient unit. Its sum of centers is within $L$ units of $SP(x)$. To search $|P(x)|\le 2^{-b}$, retain centers within the integer bound $E=\lfloor 2^{104-b}\rfloor+L$ of zero. Candidates may be reevaluated at higher precision. Normalization fixes the constant to a positive integer, with all remaining exponents strictly positive.

The enumeration chooses a whole coefficient at a time, then advances to a larger exponent. For a prefix sum $W$ with $r$ units still available and next exponent at least $j$, the absolute sum of the remaining centers is at most $rp_j$. The prefix can be removed if $|W|>E+rp_j$. One remaining unit is searched in the sorted power table. Both drivers check the strict inequalities $p_0>p_1>\cdots>p_D>p_{D+1}$ for the requested cap $D$. Thus a rounded power equal to the upper endpoint is found at its unique possible exponent through $D$. For two remaining units a sorted table of all signed pair sums is searched on the closed interval $[-W-E,-W+E]$. Exponent order and equal-exponent sign agreement are checked. The driver partitions the tree into disjoint prefixes. Search threads share read-only tables and combine their candidate lists in sorted order. The replay needs a C++20 compiler with 128-bit integers and thread support, such as GCC or Clang.

For a long run the [checkpoint driver](phase_jobs.py) writes each finished prefix and all its candidates to one journal. Its signature binds the C++ source, the length, the cap, the integer bound and every input power. An interrupted run resumes by skipping only completed identifiers. The driver checks that all identifiers are present, including the separate record for matches found during partitioning. A fresh replay can use an empty journal path. For example the length-13 search can be resumed with

~~~sh
python -B phase_jobs.py 13 651 88 length13.journal --threads 4
~~~

## The membership filter

For each tail size $r$ using a table, the absolute value of a possible true tail has the form $x^e h$ with
$$
h=|1+s_2x^{d_2}+\cdots+s_rx^{d_r}|,\qquad
0\le d_2\le\cdots\le d_r.
$$
The two- and three-unit tables use $B=2^{30}$ and $B=2^{32}$. The four-unit table uses $2^{32}$ for lengths below 12 and $2^{34}$ thereafter. Starting at length 13, a fifth table uses $r=5$ and $B=2^{35}$. Here $e$ is the smallest tail exponent. Dividing by its first sign produces the displayed leading $1$. Equal offsets have equal signs. The table records the possible values after rescaling by an integral power of $x$, in the following precise sense. For every such $h$ and every integer $m$, it marks the integer bin $\lfloor B h/x^m\rfloor$ **whenever that bin falls between $117B/128$ and $257B/256$**.

To build it, enumerate all retained offsets $d_j\le D=\min(300,\text{degree cap})$. For the larger five-unit table use 290 in place of 300. If $a$ offsets are omitted, set their centers to zero. They contribute at most $a(p_D+1)$ to $Sh$. If $v$ is the absolute retained sum of integer centers, then $|Sh-v|\le r+a(p_D+1)=R$. Every possible completion lies in that interval. The code can discard pruning for an entire table when $v\le2R$. Otherwise choose $n$ with $p_{n+1}<v\le p_n$. For $m=n-1,n,n+1$, mark each bin intersecting the outward bounds for $B(v\pm R)/(Sx^m)$. Test at $m=n-2$ that the upper bound lies below the table's first bin and at $m=n+2$ that the lower bound exceeds its last bin. Since $0<x<1$, those tests exclude all more distant integer scalings. Failure of a guard disables pruning for this $r$.

At a search node put $d=|W|$. If its rounded completion is within $E$ of zero, then
$$
|Sx^e h-d|\le E+r.
$$
The extra $r$ accounts for replacing tail centers by true powers. Choose $k$ with $p_{k+1}<d\le p_k$. The true ratio $B x^e h/x^k$ has precisely the form $Bh/x^{k-e}$ already covered above. The computed bin range for $B(d\pm(E+r))/(Sx^k)$ contains its bin. An empty intersection therefore rules out this prefix. Small $d$, ranges crossing the ends of the table, and any disabled table all pass through to exact coefficient enumeration.

For speed, each denominator interval $[p_m,p_m+1]$ is rescaled to about 50 bits by a power of two, rounding its ends outwards. The reciprocal is bounded by rounding $2^{96}$ divided by the two scaled denominator bounds down and up, respectively. Multiplying rounded numerator bounds by these two integers and shifting by $96-\log_2 B$ gives inclusive lower and upper bin indices. All arithmetic, including the construction and querying of these tables, uses bounded integers. Outward rounding can enlarge the candidate set. A direct finite control uses $x=2/3$ and includes its genuine zero $2-3x=0$. Another control uses a real root of $2-4X-2X^2+2X^4+3X^5$ in $(9159/10000,9161/10000)$. After eight coefficient units its five-unit tail is $2X^4+3X^5$. The standalone phase driver compares the search against every dense length-13 polynomial of degree at most five at this algebraic input.

## How many bins can the exact phases occupy?

Fix a real $0<x<1$ and an integer $r\ge1$. Identify $y>0$ with $xy$, using the representative in $(x,1]$. Let $N(\epsilon)$ be the fewest intervals of length $\epsilon$ needed to cover the phases of all nonzero signed sums of at most $r$ powers of $x$ with nonnegative integer exponents. Then as $\epsilon\downarrow0$,
$$
N(\epsilon)\asymp_{x,r}(1+\log(1/\epsilon))^{r-1}.
$$
Thus each fixed-length phase set has upper box dimension zero. This describes the exact phases underlying the filter. Its outward rounding can also mark neighboring bins.

To see the upper bound, order each word by exponent and discard its longest initial block of sum zero, if present. Divide the remainder by its lowest power of $x$ and take its absolute value. Its first exponent is zero and it has no vanishing initial block. These reduced values have a uniform positive lower bound $c(x,r)$. Otherwise take a sequence tending to zero, pass to fixed length and signs, then pass to a subsequence on which each exponent is constant or tends to infinity. The constant exponents form a nonempty initial block. Its sum must vanish in the limit, but the block is exactly the same on every member of the subsequence. This contradicts reduction, including when the block is the entire word. All reduced values therefore lie in $[c(x,r),r]$. On this interval phase normalization has only finitely many pieces, each multiplication by a fixed scalar. Truncating offsets above $M$ costs at most $rx^M$, and there are $O_r((1+M)^{r-1})$ truncated words since the first exponent is fixed. Splitting covering intervals at the finitely many chart boundaries and choosing $M=O_{x,r}(1+\log(1/\epsilon))$ proves the upper bound.

For the lower bound the case $r=1$ is immediate. Choose $K$ with $q=x^K<1/4$ and $J$ with $q^J/(1-q)<x^{-1}-1$. Each sum $h_A=1+\sum_{j\in A}q^j$ over an $(r-1)$-element subset of $\{J,\ldots,M\}$ lies in $(1,x^{-1})$, so its phase is $xh_A$. At the first differing exponent the difference of two sums has magnitude at least $q^M(1-q/(1-q))$, by bounding all subsequent differences geometrically. For $M$ chosen so that $xq^M(1-q/(1-q))>\epsilon$ and $M$ is maximal, these $\binom{M-J+1}{r-1}$ phases require distinct intervals. This gives the lower bound. The constants depend on both $x$ and $r$. The conclusion applies equally when $x$ has an exact polynomial relation.
