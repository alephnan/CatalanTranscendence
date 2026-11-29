# A prescribed integer pair for the rounded centroid

For each $m\ge1$ let $B_m=(Z_m+Z_{m+1}+Z_{m+2})/3$, with the coordinates and scale from [the realization theorem](realization.md). Use the deterministic rounding $\langle x\rangle=\lfloor x+1/2\rfloor$, including ties. Define
$$
 u_m=\langle m^2 B_{m,1}\rangle,\qquad v_m=\langle m^2 B_{m,2}\rangle,\qquad
 g_m=\gcd(u_m,v_m),\quad q_m=u_m/g_m,\quad p_m=v_m/g_m.                \tag{3}
$$
These are prescribed by rational finite sums. The only normalization on the primitive linear polynomial is positive leading coefficient, $q_m X-p_m$.

**Theorem 4.** For every sufficiently large integer $m$, the pair $(u_m,v_m)/m^2$ is exactly the normalized mean of nonnegative integer Euler-cutoff weights on $[m,4m]$ of total mass $\exp(o(m))$. Its reduced slope $p_m/q_m$ satisfies
$$
 G-p_m/q_m\sim \frac{7G}{6P}\lambda_m,\qquad
 q_mG-p_m\sim\frac{7G}{6}\frac{m^2}{g_m},\qquad
 \log q_m=m\log2-\log g_m+O(\log m).                                  \tag{4}
$$
In particular the exact approximation exponent for this family is
$$
 \limsup_{m\to\infty}\frac{-\log(G-p_m/q_m)}{\log q_m}
 =\frac{1}{1-\gamma},\qquad
 \gamma=\limsup_{m\to\infty}\frac{\log g_m}{m\log2},                    \tag{5}
$$
with the value $+\infty$ if $\gamma=1$. If $\limsup g_m/m^2=\infty$, these approximants establish irrationality. If $\gamma>1/2$, they establish transcendence. Both hypotheses remain **open** for this arithmetic pair.

**Proof.** First we bound the width of the triangle at its centroid. From PR 77 set $r_j=c_j/a_j=s_j H_j+t_j$, with $s_j=1/(2j)+1/(j+1)$ and $H_j=\sum_{i=1}^j(2i+1)^{-1}$. The recurrence
$$
 t_{j+1}=\frac{2j+3}{2j+4}t_j+\frac1{(j+2)^2},\qquad t_1=1
$$
has a positive homogeneous product comparable to $j^{-1/2}$, by summing logarithms. Dividing the recurrence by that product leaves increments $O(j^{-3/2})$ whose series converges. Positivity supplies the matching lower bound, so $t_j\asymp j^{-1/2}$. Subtraction gives
$$
 r_j-r_{j+1}=\frac{t_j}{2j+4}+(s_j-s_{j+1})H_j
                  -\frac{s_{j+1}}{2j+3}-\frac1{(j+2)^2}
             \asymp j^{-3/2}.                                            \tag{6}
$$
The last three terms together are $O(j^{-2}\log j)$. The two consecutive triangle edges are $a_{m+1}(1,r_{m+1})/\lambda$ and $a_{m+2}(1,r_{m+2})/\lambda$, and $a_{m+2}/a_{m+1}=(m+1)/(2m+5)\to1/2$. Their determinant has magnitude $\asymp m^{-3/2}$. The side lengths stay bounded, so all altitudes are $\gg m^{-3/2}$. The centroid has one third of each corresponding altitude as distance to the supporting line. Rounding moves the point by at most $\sqrt{2}/(2m^2)$, leaving distance $\gg m^{-3/2}$ to the boundary of the triangle, hence also to the boundary of $K_m$. Theorem 2 applies with denominator at most $m^2$. This argument verifies an interior point on every sufficiently large index.

Since $a_{j+1}/a_j\to1/2$ with the ratios bounded by $1/2$, its tail gives
$$
 A_{m+i}-P\sim 2^{1-i}\lambda_m\quad(i=0,1,2).
$$
The bound $r_j=O(j^{-1/2})$ yields $C_{m+i}-PG=o(\lambda_m)$. Thus
$$
 u_m/m^2=P/\lambda_m+7/6+o(1),\qquad
 v_m/m^2=PG/\lambda_m+o(1).
$$
The rounding errors in these two formulas are $O(m^{-2})$. Subtracting gives $G u_m-v_m\sim7Gm^2/6$, and $u_m\sim Pm^2/\lambda_m$. This proves (4), including strict positivity of the linear form for all sufficiently large $m$. The reduced slopes converge to $G$ from below, so their denominators tend to infinity even if $G$ were rational. As $g_m\le u_m$ one has $0\le\gamma\le1$. Dividing the two logarithmic estimates from (4) by $m\log2$ gives (5), also when a subsequence has $\log q_m=o(m)$.

If $G=a/b$ with $b>0$, every strictly positive $q_mG-p_m$ is at least $1/b$. This proves the irrationality implication. If $\gamma>1/2$, (5) supplies one fixed $\delta>0$ and infinitely many distinct coprime approximants with $0<G-p_m/q_m<q_m^{-2-\delta}$. Rational separation excludes $\mathbb Q$, and Roth's theorem excludes every real algebraic irrational. The boundary $\gamma=1/2$ gives exponent two and supplies no strict Roth improvement. [Roth, *Rational approximations to algebraic numbers*, 1955, Theorem](https://doi.org/10.1112/S0025579300000644)

**First remaining obligation.** Bound the common divisor of these *two* nearest integers on an infinite sequence of indices. A proof of $\gamma>1/2$ is equivalent to this family's exceeding exponent two. A large common denominator in the interpolation weights or in $\lambda_m$ establishes neither a lower bound on $g_m$ nor the required frequency.

## Successive factors and the binomial scale

**Proposition 6.** Write $n=m+d$, $d\ge1$, and form the positive reduced fraction
$$
 \frac{a}{b}=\frac{n^2\lambda_m}{m^2\lambda_n}
 =\frac{n^2}{m^2}\,
 \frac{\binom{2m+2d+3}{2d}\binom{2d}{d}}
      {2^d\binom{m+d+1}{d}\binom{m+d}{d}} .
$$
Uniformly for $n>m$ and all sufficiently large $m$,
$$
 \gcd(g_m,g_n)\le\gcd(u_m,u_n)\le C a m^2 .
$$
In particular, on any sequence $d=o(m)$ a common divisor of $g_m$ and $g_{m+d}$ has logarithm $o(m)$. For each fixed $d$ its size is polynomial in $m$. This excludes reusing the same exponential divisor at two such nearby scales, including divisors composed of many primes.

**Proof.** The binomial quotient follows by pairing the $d$ successive odd numerators of $\lambda_m/\lambda_n$ with their preceding even neighbors. Let $T_j=(A_j+A_{j+1}+A_{j+2})/3$ denote the unscaled horizontal centroid. It decreases and for any $n>m$ we have
$$
 \lambda_m/3\le T_m-T_{m+1}\le T_m-T_n\le A_m-P\le2\lambda_m.
$$
The first inequality follows from $A_m-A_{m+3}\ge\lambda_m$. Taking the two deterministic roundings gives
$$
 b u_n-a u_m=\frac{a m^2}{\lambda_m}(T_n-T_m)+O(a+b).
$$
Since $a\ge b$, the integer on the left is nonzero for all large $m$ and has magnitude $O(a m^2)$. It is divisible by $\gcd(u_m,u_n)$. The numerator $a$ is at most $n^2\binom{2n+3}{2d}\binom{2d}{d}$, whose logarithm is $O(\log n+d\log(e n/d))$ by the elementary binomial bound. This is $o(m)$ when $d=o(m)$. Sparse visits and exceptional divisors with small pairwise intersection remain possible. $\square$
