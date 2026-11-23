# The fastest tail in two published zero relations

Fix the base $b=4096$, stride 24 and the squared denominators in [the original identity](denominators.md). Given a rational coefficient vector $v=(v_1,\ldots,v_{24})$, write

$$
R_N(v)=\sum_{k=0}^{N-1} b^{-k-1} B_v(k),\qquad
B_v(k)=\sum_{j=1}^{24}\frac{v_j}{(24k+j)^2},\qquad M_l(v)=\sum_{j=1}^{24} j^l v_j.
$$

Let $c$ be the vector of Bailey, Borwein, Mattingly and Wightwick (18). Let $U,V$ be the vectors from Adegoke (78) and (80). Their infinite series are zero, so every $v=c+sU+tV$ with fixed $s,t\in\mathbb Q$ gives an exact series for $G$. Adegoke uses block weight $b^{-k}$, and scaling a zero series by $1/b$ preserves it. In Bailey's April 2023 compendium notation the same two directions are $U=-10 Z_{123}-Z_{124}$ and $V=-8 Z_{123}-Z_{124}$. The [replay](replay.py) checks both identities in all 24 coordinates. [Bailey et al., (18)](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf) · [Adegoke, *Integers* 11 (2011), A66, §9.1.1, (77)–(80)](https://math.colgate.edu/~integers/l66/l66.pdf) · [Bailey's compendium, §12, (123)–(124)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

## 1. A unique acceleration

There is precisely one member of this family with error $O(b^{-N}N^{-4})$. It is

$$
v_*=c+\frac{468}{29}U-\frac{306}{29}V,\qquad
G-R_N(v_*)\sim-\frac{83}{133632}\frac{b^{-N}}{N^4}. \tag{7}
$$

The [exact coefficient vector](certificate.json) is stored as 24 integers over the common denominator 29. This saves two powers of $N$ over the original truncation at the same number of complete blocks. The ratio of the absolute errors is asymptotic to $83/(1392N^2)$.

To prove optimality, expand the rational function at infinity. If $l$ is the first index with $M_l(v)\ne0$, the signed tail has leading term

$$
G-R_N(v)\sim
\frac{(-1)^l(l+1)M_l(v)}{24^{l+2}(b-1)}b^{-N}N^{-l-2}. \tag{8}
$$

Indeed $(1+y)^{-2}=\sum_{i\ge0}(-1)^i(i+1)y^i$ near zero. The first nonzero coefficient gives the leading term of $B_v(k)$, and the geometrically weighted tail has the limit in (8) by dominated convergence. A nonzero vector gives a nonzero rational function, since each nonzero $v_j$ creates a distinct double pole. Thus its order of vanishing at infinity is finite. The same tail statement, with $G$ replaced by the series value, holds for any fixed nonzero rational vector.

| $l$ | $M_l(c)$ | $M_l(U)$ | $M_l(V)$ |
| ---: | ---: | ---: | ---: |
| 0 | −24570 | 9555 | 12285 |
| 1 | −106326 | 87759 | 124143 |
| 2 | −8946 | 659045 | 1033761 |

The first two rows give a system for $(s,t)$ with determinant $108067050$. Its unique solution is $(468/29,-306/29)$, for which $M_2(v_*)=-8157240/29$. Substitution into (8) proves (7) and rules out $o(b^{-N}N^{-4})$ throughout the fixed two-parameter family.

## 2. Every member fails the weighted approximation test

Use $A=\{1,5,13,17\}$ and $D=\{7,11,19,23\}$. In the eight unit positions the published vectors satisfy

| $j$ | 1 | 5 | 13 | 17 | 7 | 11 | 19 | 23 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $U_j=V_j$ | 2048 | −512 | −32 | 8 | 256 | −64 | −4 | 1 |
| $c_j/U_j$ | 0 | 0 | 0 | 0 | −6 | −6 | −6 | −6 |

Consequently $s+t=0$ leaves precisely the four unit residues in $D$, and $s+t=6$ leaves precisely the four in $A$. Every other rational value of $s+t$ leaves all eight. In particular the accelerated identity has all eight, since $s+t=162/29$.

Write $d_N(v)$ for the odd part of the reduced denominator, and let $m$ count the nonzero unit positions. For $12N<p\le24N$, at most one summand has its squared denominator divisible by $p$, namely the one indexed by $p$ itself. In each active class $r$, for all large $N$ its coefficient is a $p$-adic unit. The fixed coefficients have only finitely many prime divisors in their nonzero numerators and denominators. Every other summand is integral at $p$, so $p^2$ survives reduction. Summing $2\log p$ in the $m$ classes gives

$$
\liminf_{N\to\infty}\frac{\log d_N(v)}{N}\ge3m. \tag{9}
$$

For any fixed $S_1,S_2$ let $T_N(v;S_1,S_2)$ be the numerator- and denominator-weighted score from [the denominator theorem, §5](denominators.md). A common denominator of the $v_j$ changes the bounds at the finitely many fixed odd primes by constant factors. Also $R_N(v)\to G>0$, and (8) gives $\log|G-R_N(v)|/N\to-\log b$. The product estimates in §5 therefore yield

$$
\liminf_N N^{-1}\log T_N(v;S_1,S_2)\ge 3m-\log4096.
$$

This is at least $12-\log4096>0$ for every fixed pair $(s,t)$, and at least $24-\log4096$ for $v_*$. Thus every rational modification by these two published zero relations fails the fixed-prime Ridout test along every infinite subsequence. Increasing $N$ in these formulas improves their numerical accuracy while the tested normalized error grows.

## 3. A necessary condition on other fixed formulas

More generally, suppose some fixed rational vector $v$ in the same base, stride and power represents $G$. If **any** unit position is nonzero then

$$
\liminf_N N^{-1}\log d_N(v)\ge \frac92,\qquad
\liminf_N N^{-1}\log T_N(v;\varnothing,S_2)\ge 9-\log4096>0
$$

for every fixed finite denominator-prime set $S_2$. Thus escaping the denominator-weighted test requires vanishing at all eight unit positions. This necessary condition does not assert that such a representation exists or would work. The arbitrary numerator-weight conclusion in §2 uses the larger number of active positions in that family.

Here is a three-band proof. Let $a_h$ count the unit classes $r$ for which **exactly one** of $r,2r,\ldots,hr\bmod24$ indexes a nonzero entry, counting multiples with their multiplicity. For primes in $(24N/(h+1),24N/h]$ there are exactly $h$ possible multiples. Whenever just one term contributes, its $p^{-2}$ factor survives for all sufficiently large $N$ and fixed $h$. The first three bands thus contribute a lower logarithmic rate of

$$
3a_1+a_2+\tfrac12a_3.
$$

If $a_1\ge2$, the first term already gives six. Suppose $a_1=1$, at residue $r_0$. The classes $r$ with $v_{2r\bmod24}\ne0$ come in pairs $r,r+12\bmod24$. Each such pair disjoint from $r_0$ creates two singleton classes at cutoff two. The pair containing $r_0$, if active, moves its singleton to $r_0+12$ and gives $r_0$ two hits. Hence $a_2\ge1$. If $a_2\ge2$, the rate is already at least five.

It remains to consider $a_2=1$. Either no pair was active, or only the pair containing $r_0$ was active. In the former case there is one singleton and every other class has zero hits. At cutoff three the classes receiving a new hit come in pairs with the same value of $3r\bmod24$. If the singleton receives a hit, its partner becomes a singleton. In the latter case only $r_0$ has two hits and $r_0+12$ is the singleton. These two classes have different values of $3r\bmod24$, so if the singleton receives a hit, its new partner had zero hits and becomes a singleton. In both cases $a_3\ge1$, giving $3+1+1/2=9/2$. The [finite check](certificate.json) enumerates the 2,048 possible support patterns visible in the first three bands with $a_1=1$.

Finally, with no numerator weights, $q_N^2\prod_{\ell\in S_2}|q_N|_\ell$ is at least $d_N(v)^2$ divided by a polynomial in $N$, by the fixed odd-prime bound and $q_N\ge d_N(v)$. Combining this with (8) proves the score bound. Different bases, cutoffs or coefficients depending on $N$ require their own analysis.
