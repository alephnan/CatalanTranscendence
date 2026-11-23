# Series attaining the bounds

Use $F,A,D$, the fourth-power index $Kp+h_4$, and the denominator rate $\lambda$ from the [growth theorem](denominators.md). All examples have the same value $G^2$ at $x=-1$ in the same Taylor variable.

| Series | First third power for sufficiently large $p$ | First fourth power | $\lambda$ |
| --- | --- | --- | --- |
| Ordinary square $F^2$ | $p-1$ | $p-1$ | $6$ |
| Degree-two arctangent correction $V_*$ below | $3(p-1)/2+1$ | $3p-1$ | $5$ |
| Diagonal construction $V^{\rm diag}_K$ | $Kp-1$ | $Kp-1$ | $4+2/K$ |
| $V^{\rm diag}_3+(1+x)A(x)^2 A(x^3)^2$ | $5(p-1)/2$ | $3p-1$ | $71/15$ |
| $V^{\rm diag}_5+A(x)^2A(x^5)A(x^7)-A(x)A(x^3)^2A(x^7)$ | $9(p-1)/2$ | $5p-1$ | $199/45$ |

## A diagonal construction attaining the minimum for every $K$

We use the gcd decomposition from the concurrent square-series contribution, with its parameter equal to $K-1$. The following argument verifies the input and determines its least-common-denominator growth. The source's admission is pending. [PER-proposal-alephnan-20261123-square-poles, §2, submitted head 2852e00](https://github.com/alephnan/CatalanTranscendence/blob/2852e00f32b448a93149b5b6d8ab055fd578fb1d/approaches/periods/work/PER-proposal-alephnan-20261123-square-poles/denominators.md)

For $h\ge1$ set
$$
 E_h(x)=x^{h-1}D(x^h),\qquad
 c_h=\sum_{\substack{a,b>0\ {\rm odd}\\a+b=2h\\\gcd(a,b)=1}}\frac{1}{a^2b^2}>0.
$$
The pairs are ordered, and $(1,2h-1)$ occurs. In the square $F^2$, factor each pair of odd denominator bases uniquely as $(da,db)$ with $\gcd(a,b)=1$. Its exponent is $hd-1$. This partitions the sum coefficientwise as $F^2=\sum_{h\ge1}c_h E_h$.

For any integer $K\ge1$ take
$$
 V^{\rm diag}_K=F^2-\sum_{h<K}c_hE_h+
  \left((-1)^K\sum_{h<K}(-1)^{h-1}c_h\right)E_{K+1},
$$
where both sums start at $h=1$. Since $E_h(-1)=(-1)^{h-1}\pi^4/96$, the endpoint is preserved. The coefficients of degrees below $K-1$ vanish and that of degree $K-1$ is $c_K$. In the fourth-power grouping each term has offset $-1$, so $R_{k,-1}=[x^{k-1}]V^{\rm diag}_K$. Its first nonzero group has $k=K$. All third-power rows are empty because there are no four-factor products of $A$. Formula (5) of the [growth theorem](denominators.md) gives $\lambda=4+2/K$, attaining the lower bound for every $K$. For $K=1$ the two sums are empty and the construction is $F^2$.

## What is attainable using only arctangent products to restore the diagonal?

Fix the diagonal part to $S=F^2-D$. In this smaller family the infimum of $\lambda$ is $14/3$, and every member has a larger rate. More precisely, for each $K\ge3$ every member with that fourth-power slope has rate $14/3+1/K$.

Indeed, at $u=3$, row (3) involves only products with three unit dilations. Its coefficient series is
$$
 4W_{(1,1,1,1)}(x)A(x)+
      \sum_{\substack{d\ge3\\d\ {\rm odd}}}W_{(1,1,1,d)}(x) A(x^d).
$$
If the row vanishes, all these weights vanish. In that case the unequal denominator bases $(p,3p)$ and their reverse give the first fourth power in $S$ at $2p-1$, with scaled residue $2/9$. Every remaining product has total dilation at least eight, hence starts its fourth-power terms later. Thus $K=2$ and $\lambda=5$. If the row is nonzero, the first third power has slope $3/2$ and $\lambda=14/3+1/K$ since $K\ge2$.

The two-polynomial choice from PR #20 is
$$
 V_*=S-\frac{2x}{9}A(x)^4+\frac{22x^2}{9}A(x)^3A(x^3).
$$
All offsets for fourth powers are $-1$. Its coefficients at indices $0,1,2$ are $0,0,1504/675$, respectively, giving $K=3$. The first coefficient of the $u=3$ series is $-8/9$ at degree one. This proves the rate $5$ in the table. The prime $47$ divides $1504$ and the exact certificate records the subsequent fourth-power index there. [PR #20, §1](https://github.com/alephnan/CatalanTranscendence/blob/2852e00f32b448a93149b5b6d8ab055fd578fb1d/approaches/periods/work/PER-proposal-alephnan-20261123-square-poles/denominators.md)

To realize each $K\ge3$ here, put $J=K-1$ and $T_j=x^j A(x)^3 A(x^{2j-1})$ for $j\ge1$. Its coefficient of degree $j$ is one, with all earlier coefficients zero. Starting with $S$, select $b_1,\ldots,b_J$ successively so $S+\sum b_jT_j$ has coefficients zero in degrees $1,\ldots,J-1$ and one in degree $J$. At step $j$ choose the desired coefficient minus the current one. Finally choose $b_{J+1}$ so $\sum_{j=1}^{J+1}(-1)^j b_j=8/3$. This restores $G^2$ while preserving the initial coefficients. Every term has offset $-1$, hence the first fourth-power group is $R_{J+1,-1}=1$. Here $b_1=-2/9$ so the third-power row is nonzero. The rates tend to $14/3$ as $J\to\infty$.

## Two tests of cancellations between different dilations

For the fourth row of the table, the perturbation vanishes at $-1$. Its first fourth-power group has $k=4$, so the diagonal slope $K=3$ survives. The least three dilations in $(1,1,3,3)$ have sum five and there are two choices of the omitted $3$. Thus $u=5$ and $h_3=0$.

In the final row the added products have equal radial endpoint. Their four dilations both sum to $14$, so their first possible fourth-power slope is $7$, past the diagonal slope $5$. At $u=7$ the minimal triples $(1,1,5)$ and $(1,3,3)$ have the same omitted dilation $7$ and cancel exactly. At $u=9$, omitting $5$ from the first product gives $A(x^5)$. In triples omitting $7$, raising the multiplier of a unit dilation from one to three gives a net $xA(x^7)/3$. The resulting sum has constant term one. Thus the entire $u=7$ row disappears and the first third power occurs at $9(p-1)/2$. [Exact prefix checks](certificate.txt)
