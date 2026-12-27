# How small can a polynomial at Catalan’s constant be?

Let $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$ and let $H(P)$ be the largest absolute coefficient of an integer polynomial. Use total degree in two variables. The [fixed-coordinate proof](fixed-loop.md) proves that the following minima are positive for $H\ge1$. This note determines their decay as $H$ tends to infinity.

| Minimum | Exponent $w$ |
| --- | --- |
| $\min_{0\ne P,\ \deg P\le d,\ H(P)\le H}\vert P(G)\vert$ for $d\ge1$ | $d$ |
| $\min_{0\ne P,\ \deg P\le d,\ H(P)\le H}\vert P(\pi,G)\vert$ for $d\ge0$ | $\binom{d+2}{2}-1$ |
| $\min_{1\le q\le H,\ p\in\mathbb Z^d}\max_{1\le j\le d}\vert qG^j-p_j\vert$ with $q\in\mathbb Z$ and $d\ge1$ | $1/d$ |

For every fixed $d$ and $\varepsilon>0$, each minimum lies between $H^{-w-\varepsilon}$ and $H^{-w+\varepsilon}$ for **all sufficiently large real** $H$. Nearest integers attain the minimum over $p$. The two polynomial minima range over nonempty finite sets. We also prove $\mu(G-c\pi^2)=2$ for every rational $c$, including $0$. These results give no effective threshold or rate uniform in $d$ or $c$.

## One exceptionally good fraction

Let $S_n$ denote the sum of the first $n$ terms. The alternating series estimate gives $S_{1024}\le G\le S_{1025}=S_{1024}+1/2049^2$. The [standalone Lean proof](../lean/Examples/NearFraction.lean) computes two integer sums by kernel reduction.

$$A=\sum_{k=0}^{511}\left\lfloor\frac{10^{11}}{(4k+1)^2}\right\rfloor=107471093967,\qquad B=\sum_{k=0}^{511}\left\lfloor\frac{10^{11}}{(4k+3)^2}\right\rfloor=15874546470.$$

Each difference loses at most one unit in either direction. Thus

$$\frac{A-B-512}{10^{11}}\le G\le\frac{A-B+512}{10^{11}}+\frac1{4198401}.$$

This proves $1<119^3(109/119-G)<2$. Such an estimate at one denominator is compatible with irrationality exponent two. The exponent concerns unbounded denominators.

## The curve period field

Let $E$ be the subfield of $\mathbb C$ generated over the algebraic numbers by iterated integrals of regular one-forms on smooth affine curves over the algebraic numbers, with algebraic endpoints and piecewise $C^1$ paths. See the [formal definition](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodDefs.lean) and the [real part](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Projective/Spec.lean) $E_\mathbb R=E\cap\mathbb R$.

If $\exp(\ell)$ is algebraic, integrating $dz/z$ along $s\mapsto\exp(s\ell)$ gives $\ell\in E$. This gives $\tau=2\pi i$, $L=\operatorname{Log}(1+i)$ and hence $\pi$ in $E$. See the [logarithm proof](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodBasic.lean).

On the line punctured at $0,1$ put $z(r)=(1-r^2)/2+ir$ for $-1\le r\le1$. The endpoints are $-i,i$. The only real point on the arc is $1/2$, so it avoids both poles. The length-two integral

$$W=\int_{-1}^{1}\frac{z'(r)}{z(r)}\left(\int_{-1}^{r}\frac{z'(u)}{1-z(u)}\,du\right)dr$$

belongs to $E$. In [Membership.lean](../lean/Approximation/Membership.lean), `poleHolonomy_period` from the [line integral theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/Integrals/Line.lean) gives the coefficient of the word with poles $[0,1]$. The first letter is integrated last. The second standard form is $dz/(z-1)$, so the coefficient is $-W$. The [analytic identity](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Iterated.lean) $2W-\tau L=4iG$ now places $G$ in $E_\mathbb R$. This step uses neither transcendence nor the approximation theorem.

## The arithmetic input

Use the following case of OpenAI’s curve-period subspace theorem. For $k\ge2$, let $L_1,\ldots,L_k$ be real linearly independent linear forms in $k$ variables with coefficients in $E_\mathbb R$. For each $\delta>0$ all $x\in\mathbb Z^k\setminus\{0\}$ with

$$\prod_{i=1}^k |L_i(x)|\le\|x\|_\infty^{-\delta}$$

lie in finitely many proper rational linear subspaces. This is [IntegerProduct](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Geometry/Local.lean) with the finite-place set empty, [IQReal](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Projective/Spec.lean). The [local assembly](../lean/Approximation/Laws.lean) chooses the empty set of finite places first. Then [transfer](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Projective/Integer.lean#L243-L255) needs only the isometry $\mathbb R\hookrightarrow\mathbb C$. To describe the generators of the period field, [Paths.lean](../lean/Approximation/Paths.lean) descends one cover and its base point to a number field. A path basis and a basis of differential forms give a comparison matrix. Its rows generate the required loop integrals. This step works one pointed cover at a time.

## One linear form

Let $a=(a_1,\ldots,a_k)$ be a list in $E_\mathbb R$ linearly independent over $\mathbb Q$. For each $\varepsilon>0$ there are only finitely many nonzero integer $x$ with

$$|a\cdot x|\le\|x\|_\infty^{-(k-1)-\varepsilon}.$$

Induct on $k$. For $k=1$ this follows from $a_1\ne0$. Otherwise combine $a\cdot x$ with $x_2,\ldots,x_k$. Their product has absolute value at most $\|x\|_\infty^{-\varepsilon}$. The subspace theorem gives finitely many proper rational subspaces. Ignore the zero subspace. In each of dimension $r$ choose an integer basis for its lattice of integral points and put these columns in $U$. Write $x=Uy$. Then $\|Uy\|_\infty$ is comparable to $\|y\|_\infty$ and the entries of $aU$ remain rationally independent. For large $y$ the displayed bound implies

$$|aUy|\le\|y\|_\infty^{-(r-1)-\varepsilon}$$

because $r<k$ absorbs the fixed norm constant. The induction hypothesis leaves only finitely many exceptions. All their values are nonzero. Thus the minimum for $0<\|x\|_\infty\le H$ is eventually at least $H^{-(k-1)-\varepsilon}$.

For the upper bound, sort the $(1+\lfloor H\rfloor)^k$ distinct values $a\cdot x$ for $0\le x_i\le\lfloor H\rfloor$. Their range has length at most $H\sum |a_i|$. A difference of adjacent values therefore gives a nonzero integer vector of norm at most $H$ with value $O_a(H^{1-k})$ in absolute value. The constant is eventually at most $H^\varepsilon$.

Apply this argument to $1,G,\ldots,G^d$ or to the $\binom{d+2}{2}$ monomials $\pi^jG^l$ with $j+l\le d$. For [one variable](../lean/Approximation/OneVariable.lean), [transcendence of $G$ over the rationals](../lean/FixedLoop/Core.lean) gives linear independence of its powers. The [two-variable proof](../lean/Approximation.lean) uses [algebraic independence of the pair](../lean/CatalanTranscendence.lean) to obtain linear independence of the monomials. Integer coefficient vectors preserve the height and the evaluation. In two variables at $d=0$ the minimum is $1$.

## Simultaneous approximation and the irrationality exponent

The same subspace theorem applies to the independent forms $q,qG-p_1,\ldots,qG^d-p_d$. If the last $d$ absolute values are at most $H^{-1/d-\varepsilon}$ with $1\le q\le H$, the product is at most $H^{-d\varepsilon}$. The vector $(q,p)$ has norm at most $C_d H$, so for large $H$ we may apply the theorem with $\delta=d\varepsilon/2$. If this happened for arbitrarily large $H$, one proper rational subspace would contain a sequence of such vectors with $H$ tending to infinity. Divide by $q$. The normalized vectors tend to $(1,G,\ldots,G^d)$, which would satisfy the same nontrivial rational equation, contradicting rational linear independence.

Conversely, put $N=\lfloor H^{1/d}\rfloor$. Divide the unit cube into $N^d$ equal half-open cubes and take fractional parts of $j(G,\ldots,G^d)$ for $0\le j\le N^d$. Two land in the same cube. Their difference gives $1\le q\le H$ and maximum error below $1/N$. For large $H$, $1/N\le 2H^{-1/d}\le H^{-1/d+\varepsilon}$. This proves the simultaneous upper bound.

For $x=G-c\pi^2$ we know $x\in E_\mathbb R$ and $x$ is irrational. The $d=1$ argument uses just these two facts, so it applies to $x$. With $H=b$ and error exponent $\varepsilon/2$, division by $b$ gives

$$b^{-2-\varepsilon}<|x-a/b|\quad\text{for all sufficiently large }b\text{ and every integer }a.$$

The pigeonhole argument with integer $H$ gives $|x-a/b|<1/(bH)\le b^{-2}$, with unbounded denominators since $x$ is irrational. Hence the supremum of strict approximation exponents is $2$.

## Relation to Lean

For the shift $x=G-c\pi^2$, the formal proof specializes simultaneous approximation to one coordinate. Write $E(q)=\min_{m\in\mathbb Z}|qx-m|$. For $q>0$ the inequality $E(q)<q^{-w}$ is equivalent to the existence of an integer $m$ with $|x-m/q|<q^{-(w+1)}$. Irrationality excludes equality of $x$ and $m/q$. Infinitely many positive integer denominators are equivalent to arbitrarily large natural denominators. Translating the supremum by one gives the irrationality exponent $1+1=2$.

[Exponent.lean](../lean/Approximation/Exponent.lean) proves the change of exponent for any irrational real number using only Mathlib. [OneVariable.lean](../lean/Approximation/OneVariable.lean) identifies the norm in one coordinate with absolute value. For the polynomial bound it applies the list estimate to real powers. Transcendence identifies the condition $P(G)\ne 0$ with $P\ne 0$.

The [five one-variable statements](../lean/Approximation/OneVariable.lean) and [the joint polynomial bound](../lean/Approximation.lean) apply the [real list estimates](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Approx/Results.lean) via [`FixedLoop.Approximation.periodLists`](../lean/Approximation/Laws.lean). The local argument uses the real subspace theorem and the integral box and rank estimates. It avoids the general applications to logarithms and uses the local proof of independence for the two-variable case.

The [definitions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Approx/Defs.lean) use the [minimum quantifiers](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/Exponent/Defs.lean). The [separate specification](../verification/approximation/Specification.lean) writes the series, coefficient suprema, inequalities and approximation quantifiers using only Mathlib. Its simultaneous norm is the sup norm on functions from `Fin d` to the reals. The rational denominator lower bound in Lean is extracted directly from the supremum and irrationality.
