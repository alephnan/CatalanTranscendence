# Reduced denominators in the base-4096 Catalan series

Let $b=4096$ and $G=\beta(2)=\sum_{n\ge0}(-1)^n/(2n+1)^2$. Use the rational function and complete-block truncations

$$
B(k)=\sum_{j=1}^{24}\frac{c_j}{(24k+j)^2},\qquad
R_N=\sum_{k=0}^{N-1}b^{-k-1}B(k)=\frac{a_N}{q_N},\qquad N\ge1.
$$

Reduce the fraction with $q_N>0$ and set $d_N=q_N/2^{v_2(q_N)}$. All logarithms are natural. The nonzero $c_j$ in the published identity $G=\lim R_N$ are given below. [Bailey, Borwein, Mattingly and Wightwick, June 2013, §4.1, (18)](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf)

| $j$ | 2 | 3 | 4 | 6 | 7 | 9 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $c_j$ | 36864 | −30720 | −30720 | −6144 | −1536 | 2304 | 2304 | 384 |

| $j$ | 12 | 14 | 15 | 19 | 20 | 21 | 22 | 23 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $c_j$ | 1536 | 768 | 480 | 24 | −120 | −36 | 48 | −6 |

## The denominator and error theorem

Split the invertible residues modulo 24 into $A=\{1,5,13,17\}$ and $D=\{7,11,19,23\}$. Let

$$
W(N)=\sum_{\substack{8N<p\le12N,\ p\bmod24\in D\\ 2^{p-1}\equiv1\pmod{p^2}}}\log p
$$

where $p$ runs over primes. Then as integers $N\to\infty$,

$$
\boxed{\ \log d_N=34N-W(N)+o(N),\qquad G-R_N\sim-\frac{b^{-N}}{96N^2}.\ } \tag{1}
$$

In particular $32\le\liminf \log(d_N)/N\le\limsup\log(d_N)/N\le34$. The unconditional limits in (1) allow arbitrary distribution of base-2 Wieferich primes. A rate $\log d_N\sim34N$ would be equivalent to $W(N)=o(N)$. [Definition of a base-2 Wieferich prime](https://www.jeanmariedekoninck.mat.ulaval.ca/fileadmin/Documents/Publications/2007_on_the_set_of_wieferich_primes_and_of_its_complement.pdf)

### 1. The signed real error

The sum of the coefficients is $-24570$. Expanding the finite rational function gives $B(k)=-24570/(24^2 k^2)+O(k^{-3})$. For $u\ge0$ the terms $N^2B(N+u)$ are uniformly bounded, and for each fixed $u$ they tend to $-24570/24^2$. Therefore

$$
N^2 b^N(G-R_N)=\sum_{u=0}^\infty b^{-u-1}N^2B(N+u)
   \longrightarrow -\frac{24570}{24^2(b-1)}=-\frac1{96}.
$$

The summable geometric bound justifies the limit. The negative sign places the truncations above $G$ for all sufficiently large $N$.

### 2. The rational number controlling each prime band

Write $x=24N$. For $p>3$ prime with $\sqrt{x}<p\le x$, let $r$ be its representative in $A\cup D$ and $H=\lfloor x/p\rfloor<p$. The only denominators in the sum which can contribute a power of $p$ come from integers $hp$ with $1\le h\le H$. Hence $p^2 R_N$ is integral at $p$. Put $j_h=1+((hr-1)\bmod24)$ and let $\chi_r=(2/p)$, equal to $1$ for $r\equiv1,7\bmod8$ and $-1$ otherwise. Define the rational prefix

$$
F_{r,H}=\sum_{h=1}^H \frac{c_{j_h}\chi_r^h}{h^2}\,2^{(j_h-24-h)/2}.
$$

The exponents are integers since $r$ is odd. For the term with denominator $(hp)^2$ its block weight is $b^{-\lceil hp/24\rceil}$. Write the ceiling as $h(p-r)/24+\lceil hr/24\rceil$. Euler's criterion gives $2^{-(p-r)/2}\equiv \chi_r\,2^{(r-1)/2}\pmod p$, and $24\lceil hr/24\rceil=hr+24-j_h$. These identities give

$$
p^2 R_N\equiv F_{r,H}\pmod p. \tag{2}
$$

All terms with denominator prime to $p$ vanish after multiplication by $p^2$. A nonzero right side modulo $p$ proves $v_p(q_N)=2$ after fraction reduction. The rational values for the first four cutoffs are

| $r$ | $F_{r,1}$ | $F_{r,2}$ | $F_{r,3}$ | $F_{r,4}$ |
| --- | ---: | ---: | ---: | ---: |
| $A$ | $0$ | $9/4$ | $17/12$ | $91/96$ |
| $D$ | $-3$ | $0$ | $-1/2$ | $-31/32$ |

For every $H\ge4$ the prefix has the sign of its fourth entry. Indeed the displayed integer coefficients satisfy $|c_j|2^{(j-24)/2}\le30$. The sum of absolute values of all terms after $h=4$ is at most

$$
\frac{30}{25}\sum_{h\ge5}2^{-h/2}
=\frac{3(1+\sqrt2)}{10}<\frac34
<\min(91/96,31/32).
$$

Thus every rational prefix is nonzero except at the two indicated cutoffs. For fixed $(r,H)$, a nonzero rational prefix can still vanish modulo the finitely many primes dividing its numerator. For example, at $N=6,p=31$, (2) uses $-31/32$ and the reduced denominator contains 31 to the first power.

### 3. The cutoff with exact cancellation modulo $p$

For $r\in A,\ H=1$ the only possible multiple is $p$ and its coefficient is zero, so $v_p(q_N)=0$. For $r\in D,\ H=2$, divide the term indexed by $2p$ by the term indexed by $p$, including both the block weights and the factor $1/4$. The result is $-\chi_r2^{-(p-1)/2}$. This can be checked at $p=r$ formally with the following four coefficient pairs. Increasing $p$ by 24 multiplies each ratio by $2^{-12}$.

| $r$ | $c_r$ | $c_{j_2}$ | Ratio at $p=r$ |
| --- | ---: | ---: | ---: |
| 7 | −1536 | 768 | $-2^{-3}$ |
| 11 | 384 | 48 | $2^{-5}$ |
| 19 | 24 | 768 | $2^{-9}$ |
| 23 | −6 | 48 | $-2^{-11}$ |

The term at $p$ has valuation $-2$. The sum of the two terms is that term times $1-\chi_r 2^{-(p-1)/2}$. In the factorization of $2^{p-1}-1$, the factor $2^{(p-1)/2}+\chi_r$ is a unit at $p$. Consequently the two-term sum has valuation $-2+v_p(2^{p-1}-1)$. All other summands are integral at $p$. It follows that on the entire band $8N<p\le12N$ in these four classes,

$$
v_p(q_N)=
\begin{cases}
1,&2^{p-1}\not\equiv1\pmod{p^2},\\
0,&2^{p-1}\equiv1\pmod{p^2}.
\end{cases} \tag{3}
$$

Here $p>\sqrt{x}$ automatically. The prime 3511 realizes the second case at $N=300$. The prime 1093, also Wieferich, belongs to $A$ and retains exponent two at $N=100$. [Exact fractions and valuation controls](certificate.json)

### 4. Sum over all primes

Write $\theta_E(y)=\sum_{p\le y,\ p\bmod24\in E}\log p$ for either set of classes. The fixed-modulus prime number theorem gives $\theta_A(y)\sim\theta_D(y)\sim y/2$, since each set has four of the eight invertible residues. [Bennett, Martin, O'Bryant and Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Theorem 1.2](https://arxiv.org/abs/1802.00085)

Assign a provisional exponent two on $D$ up to $24N$ and on $A$ up to $12N$, and zero elsewhere. On $D$ in $(8N,12N]$, replace it by (3). The resulting weighted sum is

$$
2\theta_D(24N)+2\theta_A(12N)
-\big(\theta_D(12N)-\theta_D(8N)\big)-W(N). \tag{4}
$$

The difference between (4) and $\log d_N$ is $o(N)$. To prove this uniformly in the truncation index, first fix an integer $K\ge4$. For $x/(K+1)<p\le x$ and large $N$, $p>\sqrt{x}$ and $1\le H\le K$. The finitely many nonzero rational prefixes in this range of $H$ have finitely many numerator prime divisors. Eventually the whole interval lies beyond them. Equations (2) and (3) then give exactly the assigned exponents on this part of the sum.

For $\sqrt{x}<p\le x/(K+1)$ both the assigned and actual exponents are at most two, so the absolute discrepancy is $O(x/(K+1))$ by $\sum_{p\le y}\log p=O(y)$, with an absolute constant. For each odd prime $p\le\sqrt{x}$ the original denominators give $v_p(q_N)\le2\lfloor\log_p x\rfloor$. These primes, including 3, contribute $O(\sqrt{x}\log x)$ even if every possible power survives. No odd prime above $x$ divides $q_N$. Divide by $N$, let $N\to\infty$ first, then let $K\to\infty$. This proves the $o(N)$ claim without a uniform bound on prefix numerators.

In (4) the first two terms total $36N+o(N)$, and the parenthesized correction is $2N+o(N)$. Also $0\le W(N)\le2N+o(N)$. This proves the odd-denominator assertions in (1).

### 5. Consequence for Ridout's criterion

For fixed finite sets of numerator and denominator primes $S_1,S_2$, use $|m|_\ell=\ell^{-v_\ell(m)}$ and put

$$
T_N(S_1,S_2)=q_N^2|G-R_N|
  \prod_{\ell\in S_1}|a_N|_\ell\prod_{\ell\in S_2}|q_N|_\ell .
$$

Ridout's theorem, in the disjoint-set form, gives only finitely many reduced rational approximations to a real algebraic irrational with $q_N^\epsilon T_N<1$ for fixed $\epsilon>0$. We prove that even $T_N$ grows exponentially on every sufficiently long tail of this sequence. [Ridout, 1957](https://www.cambridge.org/core/journals/mathematika/article/abs/rational-approximations-to-algebraic-numbers/9B22B10EFDE4FFC405FCAAFB12C67D3C) · [Bugeaud, §3, (3.1)](https://irma.math.unistra.fr/~bugeaud/travaux/NbChang1.pdf)

For the roadmap's choice $S_1=\varnothing,\ S_2=\{2\}$, the score is $q_N d_N|G-R_N|\ge d_N^2|G-R_N|$. Thus

$$
\liminf_{N\to\infty}\frac{\log T_N(\varnothing,\{2\})}{N}\ge64-\log4096>0. \tag{5}
$$

Even assigning numerator weights cannot rescue the sequence. Eventually $0<|a_N|\asymp q_N$ since $R_N\to G>0$. The numerator product is at least $1/|a_N|$. With $s=|S_2\setminus\{2\}|$, the denominator product is at least $(d_N/q_N)(24N)^{-2s}$ by the odd-prime bound above. Therefore for all fixed finite $S_1,S_2$,

$$
\liminf_{N\to\infty}\frac{\log T_N(S_1,S_2)}{N}\ge32-\log4096>0. \tag{6}
$$

This proves failure on every infinite subsequence of complete-block truncations. The argument uses the published identity for $G$ and unconditional prime counts. It assumes no arithmetic classification of $G$. The [companion proof](variants.md) determines how much fixed rewrites of the same identity can improve the real error and which denominator obstruction they inherit.
