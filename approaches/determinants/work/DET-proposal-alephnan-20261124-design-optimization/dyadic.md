# The exact dyadic leading denominator

Use the monic $Q$ and primitive leading coefficient $h_n$ in [the odd-prime calculation](arithmetic.md). For every $n\ge1,l\ge0$ except $(1,0)$, the following local polynomial is integral with specified reduction:
$$2^n Q(Y/2)\equiv(Y+1)^n\pmod{2}.$$
In particular $v_2(h_n)=n$. Every root $\beta$ of $Q$ over $\overline{\mathbb Q}_2$ has $v_2(\beta)=-1$ and $2\beta$ reduces to $1$ in its residue field. In the exception $Q=X$, $h_1=1$.

Let $D=\operatorname{diag}(4^i)_{0\le i<n}$, so $DCD$ is the integer moment matrix of the arcsine law rescaled to $[0,4]$. Its moments are $B_d=4^d c_d=\binom{2d}{d}$. Use the monic orthogonal polynomials $1$ and $2T_j(x/2-1)$ for $j\ge1$. They have integer coefficients by the Chebyshev recurrence, and the positive-degree polynomials have even constant coefficients $2(-1)^j$. Their change-of-basis matrix $U$ is unit lower triangular and $C'=UDCDU^{\mathsf T}=\operatorname{diag}(1,2,\ldots,2)$ by cosine orthogonality.

We claim that $DAD-2DCD$ has entries in $8\mathbb Z_2$ except possibly at $(0,0)$, where the entry lies in $4\mathbb Z_2$. For $d=i+k\ge1$, the exact boundary formula is
$$ 4^d M^0(2d,0)=B_d\sum_{j=1}^d\frac{2}{(2jc_j)^2}. $$
This follows by dividing the even boundary recurrence of the cited moment calculation by $c_d$ and telescoping. The first summand is $2$. Write $s_2(j)$ for binary digit sum. For $j\ge2$ one has $v_2(1/(2jc_j))=2j-s_2(j)-1-v_2(j)\ge1$. Indeed $s_2(j)+v_2(j)\le j$ by writing $j=2^r m$ with $m$ odd and using $s_2(m)+r\le m+r\le 2^r m$. Every later summand therefore lies in $8\mathbb Z_2$. The translated terms $4^d m_{2(d+s-1)}/(2s-1)$ in (2) of the arithmetic note each lie in $8\mathbb Z_2$, since $d\ge1$ and $m_{2j}=2/((2j+1)c_j)$ has positive valuation. At $d=0$ the shift sum begins with $-2$ whenever $n-1+l\ge1$. All subsequent terms have valuation at least two. This proves the claim at $(0,0)$ as well.

The exceptional error at $(0,0)$ is multiplied by an even constant coefficient in any positive-degree row or column of $U$. Thus $A'=UDADU^{\mathsf T}$ satisfies $(2C')^{-1} A'\equiv I\pmod2$. Now $2^nQ(Y/2)=\det(YI+(2C')^{-1}A')$, which proves both its integrality and its reduction. The constant term of $Q$ has valuation $-n$ and the coefficient at degree $j$ has valuation at least $j-n$. The root statement follows because the scaled polynomial is monic, integral and has reduction with sole root $1$.

The following exact replay compares all coefficients with the recurrence-based moment reconstruction and includes $(1,0)$.
