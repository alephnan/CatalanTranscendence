# What the two-place resultant tests decide

Let $P=P_{n,l}=h_nQ_{n,l}$, $R=|Q_{n,l}(G)|$, $V=v_2(P_{n,l}(\eta))$, and $H=\|P\|_1$. Both special values are nonzero at every index. For a fixed primitive irreducible polynomial $M\in\mathbb Z[X]$ of degree $d$, a resultant $Z=\operatorname{Res}(M,P)$ is a nonzero integer whenever $P$ is nonzero at a root of $M$. The product over the roots, in each completion, bounds all factors except those singled out at the relevant places. For example, $|P(z)|\le H\max(1,|z|)^n$ and $|P(z)|_2\le\max(1,|z|_2)^n$ because its coefficients are integers. The leading coefficient of $M$ contributes only a fixed exponential in $n$.

| Fixed algebraic hypothesis | Necessary bound, with a constant depending only on the minimal polynomial(s) |
|---|---|
| $\eta$ has degree $d$ | $1\le e^{O(n)}H^d2^{-V}$ |
| $G$ and $\eta$ are roots of one polynomial irreducible over $\mathbb Q$ of degree $d$ | $1\le e^{O(n)}|P(G)|H^{d-1}2^{-V}$ |
| $G,\eta$ have separate minimal polynomials of degrees $r,t$ | $1\le e^{O(n)}|P(G)|H^{r+t-1}2^{-V}$ |

In the middle row apply $1\le|Z|\,|Z|_2$ to the same integer. The last row uses the product of two integer resultants. Having two local periods does not identify their minimal polynomials. For $l=0$ the [primitive upper bound](height.md) and [exact dyadic valuation](proof.md) settle the first row with $d=1$. They leave the $d=2$ estimate unresolved. The real $G$ is already known irrational by OpenAI's 2026 result.

## A limitation uniform in the shift

For the middle row define $S_d=\log(|P(G)|H^{d-1}2^{-V})$. For all $d\ge9$ and **every** shift sequence $l_n\ge0$,
$$ \liminf_{n\to\infty} S_d/n^2 > 0.006.                              \tag{1} $$
The same holds for the last row whenever $r+t\ge9$. These conclusions concern sufficiency of the displayed coefficient-length estimates. For the first row, $\liminf (d\log H-V\log2)/n^2>0$ for every shift sequence when $d\ge8$.

To check the narrowest margin in (1), slightly sharpen the real integral lower bound in the companion note. In its two-variable Jensen computation on $x=(1+\cos\theta)/2$ keep the $x$ density $1+\cos\theta$, and for $y$ choose $1+\frac12\cos\phi+\frac15\cos(2\phi)$, both against uniform measure on $[0,\pi]$. The second density is bounded below by $3/10$. The arcsine logarithmic interaction energy of a cosine density $1+\sum a_m\cos(m\theta)$ is $-\log4-\sum a_m^2/(2m)$, and its integral of $\log x$ is $-2\log2+\sum (-1)^{m-1}a_m/m$ by the Fourier identities in the companion note. The second Fourier moment of $x^j$ is $c_j j(j-1)/((j+1)(j+2))$, by expansion of $\cos^{2j}(\theta/2)$. Thus with $u_j=j/(j+1)$, $w_j=j(j-1)/((j+1)(j+2))$,
$$ T=\sum_{j=1}^{128}\frac{c_j^2}{j}(1+u_j)(1+u_j/2+w_j/5)>0.959615. $$
The same strictly positive Cauchy determinant and Jensen bound give
$$
 \log R \ge n^2(-4\log2+3/8-1/100+T)
             +nl(-4\log2+7/5)-O(n\log(n+1))
 \ge -1.4481 n^2-1.373nl-O(n\log(n+1)).
$$
The constants in the error term are independent of the shift. [Companion real determinant proof, equations (1)–(2)](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md)

For $l/n\to\kappa\in[0,1]$, the companion prime spectrum gives $\liminf\log h_n/n^2\ge (16\kappa^2+4\kappa+7)/9$. For $1\le\kappa<\infty$ it gives $4\kappa-2$. Since $H\ge h_n$, the exact valuation and real bound show
$$
 \liminf S_9/n^2\ \ge \begin{cases}
 16\kappa^2+4\kappa+7-1.4481-1.373\kappa-(8+2\kappa)\log2,&0\le\kappa\le1,\\
 9(4\kappa-2)-1.4481-1.373\kappa-(8+2\kappa)\log2,&1\le\kappa<\infty .
 \end{cases}
$$
Each bound increases on its interval and both endpoint values exceed $0.006$. If $l/n\to\infty$, on the $nl$ scale the respective lower rates of $\log h_n$ and $\log R$ are $2$ and $-1.373$, and $V/(nl)\to2$. This gives a strictly positive rate on the larger scale. Passing to subsequences proves (1). For the first row use $8\log h_n-V\log2$ and the same three shift cases; the minimum on $[0,1]$ is $56/9-8\log2>0$. Even for $d=2$ in the middle row the large-shift bound becomes positive for $\kappa\ge2.1$, because $2(4\kappa-2)-1.4481-1.373\kappa-(8+2\kappa)\log2>0$ there. These bounds leave the small-shift quadratic and other low-degree cases open. [Companion arithmetic proof, equation (7) and superlinear shifts](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/arithmetic.md)
