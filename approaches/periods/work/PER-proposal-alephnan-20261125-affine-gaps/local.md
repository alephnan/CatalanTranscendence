# Two digits of each moment row

For integers $a,b\ge0$, $m=a+b$ and $d_n(q)=\binom{n+q-1/2}{n}$, put
$$
 w(k)=\binom mk d_a(k)d_b(k),\quad B=\sum_{k=0}^m w(k),\quad
 H_q^{(s)}=\sum_{j=0}^{q-1}\frac{(-1)^j}{(2j+1)^s},\quad
 A_s=\sum_{k=0}^m w(k)H_k^{(s)} .
$$
For every odd prime the weights are integral, by continuous extension of the integer-valued binomial polynomial to $\mathbb Z_p$. Let $C$ be the odd part of the gcd of the integers $4^m w(k)$. For even $m$ use $L=\operatorname{lcm}(1,3,\ldots,2m-1)$ and the normalized integers
$$
 t_b=\frac{2^{v_2(a!b!)}}{C},\qquad U_b=t_b B,\quad V_b=L t_b A_1,\quad
 P_b=2L^2t_b A_2 .
$$
Here $U_b,P_b$ are odd at all sufficiently large even $m$. The dyadic argument in [the height proof](height.md) gives integrality of $V_b$. These definitions agree with the multiindex approximants because $v_2(B)=-v_2(a!b!)$.

Fix an odd prime $p\le2m-1$ with $p^2>4m+1$, put $h=(p-1)/2,\ \chi=(-1)^h$, and write
$$
 m=Mp+u,\quad a=Ap+i,\quad b=Dp+j,\quad 0\le u,i,j<p.
$$
We apply the formulas as $p\to\infty$ with $M$ bounded. In particular assume $p>4M+5$. Define rational vectors whose high arguments are bounded independently of $p$ when $M$ is fixed:
$$
 Z_e(N;c,d)=\sum_{q=0}^{N}\binom Nq d_c(q+e)d_d(q+e)
   \big(1,H_{q+e}^{(1)},H_{q+e}^{(2)}\big),\qquad e=0,1 .          \tag{1}
$$
Their first coordinates are positive. Their last coordinates are positive if $e=1$ or $N\ge1$, since all nonempty alternating partial sums $H_r^{(2)}$ are positive.

Write $\kappa=v_p(C)$. Up to a nonzero row factor and fixed nonzero column factors, the reduction of $(U_b,V_b,P_b)$ is exactly the reduction of
$$
 p^{-\kappa}\big(B,\ \chi p A_1,\ \chi p^2 A_2\big).               \tag{2}
$$
For $k=qp+r$ the odd multiples $2j'+1=p(2d+1)$ below the summation cutoff $j'<k$ occur at $j'=h+dp$. Their signs are $\chi(-1)^d$. Thus the final two moments in (2) use $H_q^{(s)}$ for $r\le h$ and $H_{q+1}^{(s)}$ for $r>h$. Other terms disappear modulo $p$, also after content removal since each $w(k)/p^\kappa$ is integral.

**Digit lemma.** Over $\mathbb F_p$, (2) is a sum of the indicated directions. Each coefficient depends on the low digits alone, apart from the displayed high multipliers in case 3.

1. If $i+j=u$, one has $\kappa=0$. The lower and upper directions are $Z_0(M;A,D)$ and $Z_1(M;A,D)$. The upper coefficient vanishes when $u\le h$. The lower coefficient vanishes when $\max(i,j)>h$.
2. If $i+j=p+u$ and $u>h$, one has $\kappa=0$. Both $i,j>h$. The only direction is $Z_1(M;A,D)$.
3. If $i+j=p+u$ and $u\le h$, one has $\kappa=1$. The upper direction is $M Z_1(M-1;A,D)$. If $i>h\ge j$, the lower direction is $(A+1)Z_0(M;A+1,D)$. If $j>h\ge i$, interchange the parts. If both $i,j>h$, the lower coefficient vanishes.

For a binomial $\binom{vp+x+wp+y}{vp+x}$ with $0\le x,y<p$ and no second digit carry, its reduction when $x+y<p$ is $\binom{v+w}v\binom{x+y}{x}$. When $x+y\ge p$, division by $p$ gives modulo $p$
$$
 - (v+w+1)\binom{v+w}v\,\frac{(x+y-p)!}{x!y!}.                    \tag{3}
$$
For ordinary integers this follows by splitting the factorials into complete residue blocks, whose products of units are $-1\bmod p$. For a binomial with $v$ fixed and $w\in\mathbb Z_p$, choose nonnegative $p$-adic integer approximants to the upper parameter, keeping these two digits fixed. Factors beyond the second digit cancel since the second digit has no carry. Equivalently the resulting high factor is $(v+w+1)\binom{v+w}v$ in $\mathbb F_p$, where $v<p$. Here all uses with a half-integer high parameter have second digit in $h+[-1,2M+2]$, away from a further carry.

For $d_a(qp+r)$ add the digits of $a$ and $qp+r-1/2$. When $r\le h$, the latter has low digit $r+h$ and high parameter $q-1/2$. When $r>h$, these are $r-h-1$ and $q+1/2$. In either range a unit half-binomial contributes high factor $d_A(q+e)$, where $e=0,1$ indicates the range. A single low carry in the lower range instead gives $(A+q+1/2)d_A(q)=(A+1)d_{A+1}(q)$ times a low factor from (3). In the ordinary binomial, the unit case is $r\le u$, with high factor $\binom Mq$. When $r>u$, apply (3) to the digits of $k$ and $m-k$. The quotient after removing $p$ has high factor $M\binom{M-1}q$, with low part independent of $M,q$. The term $q=M$ is absent there since $k\le m$.

If $i+j=u\le h$, $r=0$ makes all factors units. If $u>h$, $r=h+1$ does so. In case 3 every ordinary binomial unit has $r\le u\le h$, and at least one half-binomial has a carry there. At $r=h+1$ only the ordinary binomial contributes a carry, proving $\kappa=1$. The single-carry lower and upper terms are precisely those listed. This gives all coefficients after removal of the common content. The coefficient of each displayed direction is universal in the low digits because every remaining factor in (3) has only low arguments. [Multiindex content, equation (12)](https://github.com/alephnan/CatalanTranscendence/blob/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/heights.md)

## Rank of the low coefficients

We use three consecutive low shapes well inside a specified open interval of the digit ratios. The needed rank facts follow from the actual consecutive determinant, including its denominator. In that formula the rows have indices $(a,b),(a+1,b-1),(a+2,b-2)$, with $a\ge b\ge2$. One may interchange the symmetric parts or choose the decreasing half of the interval. A zero among $a-b+1,a-b+2,a-b+3\bmod p$ excludes at most three residue classes. [PR 74, Theorems 1 and 2](https://github.com/alephnan/CatalanTranscendence/tree/e566dbf9f8eed0e31e627cff53db8727c36777f4/approaches/periods/work/PER-proposal-alephnan-20261125-pade-lattice)

* In case 1 use the smaller actual total $u$ and parts $i,j$. For $u<h$ its three raw rows $(B,A_1,A_2)$ are integral with unit determinant, so the three lower coefficients do not all vanish. For $u>h$, with both $i,j<h$ separated from $h$, PR 74 gives full projected rank on $(B,p^2 A_2)$ since $u<p$ and $2\max(i,j)<p$. Formula (1) for this low total has $M=A=D=0$. Its two projected high directions are $(1,0),(1,1)$. The three low-coefficient pairs therefore span $\mathbb F_p^2$. If one of $i,j>h$, the lower coefficient is zero. The exceptional lattice in Theorem 2 still projects surjectively onto its first coordinate, so the upper coefficients do not all vanish.
* In case 3 with one residual digit below $h$ and one above, use instead the actual total $p+u$ with parts $i,j$. There is exactly one odd multiple of $p$ up to $2(p+u)-1$ when $u<h$. All coefficients have the common factor $p$. Hence the three rows $(B,p A_1,pA_2-A_1)/p$ are integral. In the consecutive determinant formula the binomial for the larger part has valuation one, the smaller binomial has valuation zero, and $\binom{2(p+u)}{p+u}$ is a unit. All other factors are units for the selected interior triple. The raw determinant has valuation one. The displayed column transformation and the three row divisions add $2-3=-1$. The transformed matrix has unit determinant, so its projection onto $(B,p^2 A_2)/p$ has rank two. By case 3 of the digit lemma at this low total, the coefficient pairs of its two high directions span $\mathbb F_p^2$. Universality of the low factors transfers that span to the original fixed total. The high multipliers $M,A+1,D+1$ are nonzero at the primes used here.

These are rank statements on an open interval of shapes. Such an interval contains an admissible interior triple for all sufficiently large $p$.
