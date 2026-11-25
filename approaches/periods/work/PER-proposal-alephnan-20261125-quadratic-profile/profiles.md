# Degree 28 for one Taylor condition and degree 61 for two

Use the definitions in the [determinant estimate](determinant.md). Fix $\lambda=8/5$, $M=\lfloor\lambda n\rfloor$ and $h=43/60$. The numerical endpoint is $W(X)=P(0,X)$, and every height in the argument is taken in the true centered monomial basis $y^iX^a$. Let
$$
 L=\lambda\log(3+\sqrt8)-\log4,\qquad
 c_{b,s}=\frac{2\lambda^2 S_{b,s+1-b}+b(\delta_\lambda-J_\lambda)}
                 {s+1-b\lambda}.
$$
The exact rational logarithm replay proves
$$
 0.7162<c_{1,28}<0.7163,\quad
 0.7129<c_{2,61}<0.7130,\quad
 0.7170<L/2<0.7171 .
$$
Thus $c_{b,s}<h<L/2$ for both indicated pairs.

For each pair and every sufficiently large $n$, there exists a nonzero integral form with these $b$ Taylor conditions, $\deg_y P\le n$, $\deg_X P\le s$, $H(P)\le e^{hn}$ and $W\ne0$ as a polynomial. Indeed the kernel rank is $(s+1)(n+1)-bM$. Minkowski's theorem, or a Euclidean-ball volume argument, gives a nonzero vector of Euclidean norm at most twice the square root of this rank times the covolume to its reciprocal rank power. The [new bound (1)](determinant.md) and the strict height margin apply. Divide the result by its greatest common power of $y$. The height is preserved, the endpoint becomes a nonzero polynomial, and the Taylor orders survive because $y=u-1$ is a unit at $u=0$.

If $G$ has exact degree two and primitive minimal polynomial $A$, **every** form with these same height and Taylor bounds satisfies $A^b\mid W$ for all sufficiently large $n$. To verify the quantifiers, [PR #50, direct matching estimate](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md) bounds $|W^{[j]}(G)|\le H(P)\exp[-Ln+o(n)]$ for each divided derivative $0\le j<b$ with the prescribed contact, uniformly in the matching forms at fixed $s,b$. If a derivative polynomial is nonzero at $G$, its nonzero integer resultant with $A$ is bounded by $C_{A,s}H(P)|W^{[j]}(G)|$. The second factor comes from the distinguished real zero and the first controls the other conjugate and fixed leading coefficient of $A$. This tends to zero because $2h<L$. Hence $G$ has multiplicity at least $b$ in $W$ when $W\ne0$, and $A^b\mid W$ by separability. Dividing the endpoint by its integer content would preserve this conclusion.

At $s=61$ and $b=2$, a sequence of squarefree nonzero qualifying endpoints at unbounded $n$ would exclude quadratic $G$. It is enough that they avoid every squared irreducible quadratic factor. At $n=3$, the degree-60 finite squarefree endpoint constructed in [PR #50, Proposition 2, finite example](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md) fits the new box. Its two orders are $6$ and $4$, its height is $3$ and here $M=4$. This use of an earlier finite witness does not extend it to later indices.

## One attainable residue for degree 28

For $s=28$, $b=1$ put $C_3=X^3+X+1$ and prescribe the raw endpoint
$$
 S=C_3^9\bmod 5.
$$
This single residue excludes every primitive rational quadratic factor of $W$. Indeed $C_3$ takes the nonzero values $1,3,1,1,4$ modulo 5, so is irreducible of degree three. If $A$ is a primitive integral quadratic factor of $W$, its reduction is nonzero. A nonconstant reduction of $A$ cannot divide $C_3^9$. A constant reduction would lose two degrees in $A$ while $\deg W\le28$ and $\deg (W\bmod5)=27$ lose at most one in the whole product. Gauss's lemma and additivity of the degree losses justify the latter case even for a nonmonic $A$. An infinite subsequence of qualifying short lifts of this residue would therefore exclude exact degree two.

The local congruence and Taylor requirements are simultaneously attainable for **every** $n=(5^k-1)/2$, $k\ge1$, without a height restriction. For completeness let $d=5^{2k}$. Through the first $M$ coefficients of $f$ in $u$, $df$ is integral at 5 with first nonzero reduced coefficient in degree $n$. In the defining $z$-series the first denominator divisible by $5^{2k}$ in this sense comes from $2j+1=5^k$, and $2M-1<5^{k+1}$. The substitution $z=u/(2-u)$ has a unit linear term at 5, so it preserves the first reduced order.

In the truncated series ring modulo $u^M$, form $M$ columns from $y u^i$ for $0\le i<n$ and $y u^i(df)$ for $0\le i<M-n$. Their leading degrees after reduction modulo 5 are precisely $0,\ldots,M-1$, with unit leading entries. Their matrix has determinant a unit in $\mathbb Z_{(5)}$. Solve for a combination equal to $-1$ through order $M-1$ and add $1$. The corresponding polynomial in $y,X$, replacing $df$ by $dX$, has exact constant endpoint $1$, $X$-degree at most one, and $y$-degree at most $n$ since $M<2n$. After clearing the denominators with an integer prime to 5 and multiplying by an appropriate unit integer, the constant endpoint is $1\bmod5$. Multiplying by $C_3(X)^9$ preserves the contact and fits full degree $28$. This is the fixed-prime pivot argument of [PR #55, one-contact raw lifting](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/trace.md) at the new ratio. The solvability statement is independent of any estimate on the resulting height.

## Short lifts at two selected indices

At $n=2$, use the centered lift $P=(1+y)(W+yB)$ specified in the [witness data](witnesses.json). Its $W$ is the coefficientwise representative of $S$ in $[-2,2]$. One checks $W(1)=B(1)=-7$, $W'(1)=-19$ and $B'(1)=107$. With $f'(0)=-1/18$ the inner factor has order at least two and the whole form at least three. The exact replay gives order three and height two. The residue at $X^3$ is 3, so every lift has height at least two. This proves the optimum at this index.

At $n=12$ the first factor is the archived $A$ in [PR #55, second-index cubic certificate](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/witnesses-12.json). The second factor is the $7$ by $14$ matrix in the new witness data. They have contact ten each, and their endpoint residues are $C_3^5$ and $C_3^4$. Their product has true centered height $1733<e^{(43/60)12}$ and contact $20\ge19$. An exact expansion checks the entire form as well as the two factors. This certifies a second selected index, leaving the first unbounded-height obligation open.

| $n$ | $M$ | Exact order | True form height | Primitive endpoint degree, height, length | Rational interval for $W(G)$ |
| ---: | ---: | ---: | ---: | --- | --- |
| 2 | 3 | 3 | 2 | $27,\ 2,\ 35$ | $(-479/100,-478/100)$ |
| 12 | 19 | 20 | 1,733 | $27,\ 830,\ 7299$ | $(-115/10^9,-114/10^9)$ |

Both endpoints are primitive with positive leading coefficient. The [exact output](output.txt) lists every coefficient in ascending powers. Endpoint signs were computed with ENC-0001 and interval Horner evaluation. The two examples meet all finite height, modular and contact requirements, and the asymptotic theorem still needs qualifying representatives at unbounded indices.
