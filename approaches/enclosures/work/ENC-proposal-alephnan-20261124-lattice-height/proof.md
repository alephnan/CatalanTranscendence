# Degree, height and separation at Catalan’s constant

Write $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$ and $H(P)=\max_j|a_j|$ for $P=\sum a_jX^j$. The first calculation applies to every polynomial in each specified box simultaneously. The second explains a limitation when degree grows.

## 1. The integer lattice test

Let $x_0=1,x_1,\ldots,x_d$ be real, $S=2^s$, and let $t_j$ be certified nearest integers to $Sx_j$. In particular $t_0=S$. The lattice of interest is the graph in $\mathbb Z^{d+2}$ of the map $\boldsymbol a\mapsto\sum a_jt_j$ on $\mathbb Z^{d+1}$. For a unimodular integer matrix $U$, the rows of $B=(U\mid U\boldsymbol t)$ form a basis. Let $D_0=1$ and let $D_k$ be the upper-left $k$-row principal determinant of $BB^{\mathsf T}$. Gram–Schmidt orthogonalization gives $D_k/D_{k-1}=\|b_k^*\|^2$. Put $m=\min_k D_k/D_{k-1}$.

For any nonzero lattice vector choose the largest basis-row index $k$ having a nonzero integer coefficient in its expansion. Projecting perpendicular to the earlier rows gives a nonzero integer multiple of $b_k^*$. Hence the squared norm of the vector is at least $m$. If $|a_j|\le H$ and $|\sum a_jx_j|\le H/S$, rounding gives
$$
\left|\sum a_jt_j\right|\le (1+d/2)H,
\qquad
\| (\boldsymbol a,\boldsymbol a\cdot\boldsymbol t)\|^2
\le ((d+1)+(1+d/2)^2)H^2 .
$$
Thus $4m>(4(d+1)+(d+2)^2)H^2$ proves $|\sum a_jx_j|>H/S$ throughout the box away from zero. Signs, contents, vanishing initial coefficients and degree drops are unrestricted. This is the quantitative version of the test on the [project lattice card](../../../../docs/research-paths/lattice.md).

The exact checker computes the principal minors by fraction-free elimination, checking each division, and verifies $|\det U|=1$. The additional check $D_{d+1}=1+\sum t_j^2$ follows from $\det(I+\boldsymbol t\boldsymbol t^{\mathsf T})$. Only integer or rational arithmetic enters these checks. The optional basis finder can choose its row operations using floating point because the checker tests the complete basis independently.

## 2. Inputs, ordinary polynomials, and reciprocal polynomials

For $x_j=G^j$ the preceding claim gives the seven ordinary boxes in the [claim review](README.md). On each of these profiles the polynomial values exceed $H/S$ in absolute value. In particular any complex root $z$ of any polynomial in the box has $|z-G|>2/(d(d+1)S)$ if $|z|\le1$. Indeed $|G^j-z^j|\le j|G-z|$, and summing over $j$ bounds $|P(G)-P(z)|$.

For the eighth profile use $x_0=1$ and $x_j=G^j+G^{-j}$ for $1\le j\le64$. A reciprocal integer polynomial of even degree $2e\le128$ satisfies
$$
G^{-e}P(G)=a_e+\sum_{j=1}^{e}a_{e+j}(G^j+G^{-j}).
$$
Zero-padding this coordinate row introduces no height loss. Consequently $|P(G)|>G^e 2^{134-9216}$ for every such nonzero $P$ of height at most $2^{134}$. For a reciprocal polynomial of odd degree at most 127, multiply by $1+X$; this gives the nonvanishing consequence through height $2^{133}$.

For any degree-$k$ polynomial $P=c\prod(X-\alpha_j)$ let $M(P)=|c|\prod\max(1,|\alpha_j|)$. The elementary symmetric functions give $H(P)\le\binom{k}{\lfloor k/2\rfloor} M(P)$. A reciprocal minimal polynomial for $G$ of degree at most 128 must have even degree, since an odd reciprocal polynomial has the rational root $-1$. The eighth profile therefore gives $M(P)>2^{134}/\binom{128}{64}>909$. In particular $1/G$ cannot be a Salem number of degree at most 128. A Salem number $s$ has monic reciprocal minimal polynomial, with roots $s,s^{-1}$ and all remaining roots on the unit circle, so its Mahler measure is $s$; here $1/G<2$. [Smyth, *Seventy years of Salem numbers*, §1](https://www.maths.ed.ac.uk/~chris/papers/Salem_survey0814.pdf)

For an ordinary minimal polynomial of degree $k\le d$ in one of the seven ranges, the same coefficient inequality gives $M(P)>2^h/\binom{k}{\lfloor k/2\rfloor}$. In particular if $G$ is quadratic and its primitive minimal polynomial is $a(X-G)(X-G')$ with $a>0$, then $a\max(1,|G'|)>2^{4093}$. This is the conjugate-height factor in DET-0001, since $G<1$. It does not make the actual signed determinant at $G'$ small.

For all eight computations the verifier sets the fixed-point precision to $b=s+64$ and takes $b$ Euler terms in the proof of ENC-0001, using $a=1$. It propagates lower and upper integers in units $2^{-b}$, with floor and ceiling at each positive rational operation in the moment recurrence. For the logarithmic moment the combined update is $I_n=2n((2n+1) I_{n-1}+J_{n-1})/(2n+1)^2$. Every omitted moment lies between zero and one, so the entire Euler tail is at most one fixed-point unit. Multiplication of the positive outward intervals then encloses all powers. For $G^{-j}$, divide one by both endpoints of the interval for $G^j$ in reverse order. The checker demands that both endpoints used to round $Sx_j$ lie strictly inside the same nearest-integer cell. [ENC-0001, positive moments and geometric remainder](../../README.md)

## 3. The precision ceiling

For the ordinary profile, $D_{d+1}$ is the product of all the Gram–Schmidt ratios, so every unimodular basis satisfies $m^{d+1}\le1+\sum t_j^2\le1+(d+1)(S+1/2)^2$. At fixed $d$ this certificate architecture requires $S\gg_d H^{d+1}$ to exclude a height-$H$ box by the norm test above. Printing more accurate digits or extrapolating the table establishes no uniform-in-$S$ lower bound.

There is an exact limiting criterion. For a fixed $d$ let $\lambda_s$ be the length of a shortest nonzero graph-lattice vector at scale $2^s$. A degree-at-most-$d$ relation at $G$ gives a single coefficient row whose lifted vector stays bounded as $s$ grows. Conversely, if $\lambda_s$ stays below any fixed threshold on an infinite subsequence, only finitely many integer coefficient rows are possible. A constant nonzero row recurs infinitely often; dividing its bounded last coordinate by $2^s$ forces its evaluation to vanish. Thus $\lambda_s\to\infty$ for every $d$ is equivalent to transcendence. The computations bound finitely many $\lambda_s$. Proving this divergence at each fixed $d$, using the arithmetic of $G$, is open.

### 3.1. A fixed-degree alternative using Schmidt's theorem

For any real $x$ and integer $d\ge1$, $w_d(x)$ denotes the supremum of real $w$ such that infinitely many distinct integer polynomials of degree **at most** $d$ satisfy $0<|P(x)|\le H(P)^{-w}$. This is the ordinary polynomial (dual linear-form) exponent. The nonzero condition is essential. It is neither the simultaneous rational exponent for $(x,\ldots,x^d)$ nor an exponent requiring witnesses at every large height. Schmidt's Subspace Theorem gives $w_d(x)=\min(d,D-1)$ for every real algebraic $x$ of exact degree $D$. Bugeaud states this consequence on p. 2166 after Definition 1.1, phrased using arbitrarily large $X$ with $H(P)\le X$ and $0<|P(x)|\le X^{-w}$. For positive $w$, these two formulations agree: bounded height leaves finitely many nonzero values, and conversely one may choose $X=H(P)$. This is the only external Diophantine input in this section. [Bugeaud, *On simultaneous rational approximation to a real number and its integral powers*, §1](https://www.numdam.org/item/AIF_2010__60_6_2165_0.pdf)

In the graph-lattice definition allow either nearest integer in ties. Fix $d$, and first assume there is **no** nonzero polynomial of degree at most $d$ vanishing at $x$. With $S=2^s$ and the liminf through positive integral $s$,
$$
 \liminf_{s\to\infty}\frac{\log\lambda_s}{\log S}=\frac1{1+w_d(x)}
$$
with right-hand side zero when $w_d=\infty$. To prove the lower bound when $w_d$ is finite, choose $w>w_d$. By the definition and the absence of exact zeros, $|P(x)|\ge c_{x,w,d}H(P)^{-w}$ for every nonzero $P$ of degree at most $d$, after accounting for finitely many exceptions. A shortest vector of length $L$ has coefficient height at most $L$, and $S|P(x)|\le (1+d/2)L$. Hence $L^{1+w}\gg_{x,w,d} S$. Let $w$ decrease to $w_d$. For infinite exponent the lower bound is immediate since $L\ge1$.

For the other direction, for $0<w<w_d$ take infinitely many nonzero evaluations with $|P(x)|\le H^{-w}$ and $H=H(P)\to\infty$. Choose $S$ to be the least dyadic scale at least $H/|P(x)|$. The lifted vector then has length $O_d(H)$ since $S|P(x)|<2H$. Along these scales $\log S\ge(1+w)\log H$. Increasing $w$ gives the upper liminf bound, also when $w_d=\infty$. Here $w_d\ge d$ in the no-relation case by the elementary pigeonhole argument below.

In fact for all $x$ and every large $S$ one has $\lambda_s\ll_{x,d}S^{1/(d+1)}$. Put $T=\lceil S^{1/(d+1)}\rceil$ and sort the fractional parts of $\sum_{j=1}^d b_j x^j$ for $b_j\in\{0,\ldots,T\}$. Two differ by at most $1/((T+1)^d-1)$, including possible ties. Subtraction and an integer constant give a nonzero polynomial of height $O_{x,d}(T)$ and absolute value $O(T^{-d})$. Its lifted vector has length $O_{x,d}(T+ST^{-d})$. With no exact relation, the same argument as $T\to\infty$ gives distinct nonzero values and $w_d\ge d$ (absorb fixed constants using exponents strictly below $d$).

We obtain a dichotomy for *algebraic* $x$ at fixed $d$. If its exact degree is at most $d$, the graph minimum stays bounded by the exact relation. If its degree exceeds $d$, Schmidt and the bounds above give the full limit $\log\lambda_s/\log S\to1/(d+1)$. Hence for just **one** $d$, proving that the minima are unbounded along one subsequence and that their lower exponent is strictly less than $1/(d+1)$ would establish transcendence. A direct alternative is to exhibit at one fixed $d$ infinitely many distinct $P$ with **nonzero** evaluations $|P(G)|\le H(P)^{-d-\epsilon}$ for some $\epsilon>0$: Schmidt excludes every algebraic degree, including those $\le d$. The height crossover is particularly clear for quadratic witnesses. Beating exponent 2 by a fixed positive amount suffices for transcendence, whereas the quadratic-only resultant test can use the weaker $H(P)|P(G)|\to0$ at bounded degree. Neither infinitude or exponent improvement follows from our eight matrices.

## 4. Why height one and exponential decay alone allow an algebraic input

**Proved here from greedy binary expansions.** For each $n\ge128$ there are explicit primitive monic height-one integer polynomials $P_n^-,P_n^+$ of degree exactly $n$ with constant coefficient $-1$. Each has one positive root, respectively $\alpha_-<G<\alpha_+$. Their values satisfy
$$
 2G^n<|\alpha_\pm-G|<7G^n,\qquad 2G^n<|P_n^\pm(G)|<2800G^n .
$$
In particular $|P_n^\pm(G)|\,\|P_n^\pm\|_1^{t-1}$ tends to zero with exact $n$th-root rate $G$ for **each** fixed integer $t\ge1$. The construction applies at every real $x\in(1/2,1)$ with constants and initial index depending on $x$. This is a quantitative two-sided version of the familiar density phenomenon for finite beta expansions. [Parry, *On the β-expansions of real numbers*](https://doi.org/10.4064/am-11-3-401-416)

Here are explicit constants. Put $x=G$. Choose rational $r_-$ between $x-5x^n$ and $x-4x^n$, and $r_+$ between $x+4x^n$ and $x+5x^n$. The interval algorithm gives rationals strictly inside these open bands. From $9/10<x<23/25$ we have $5n(23/25)^{n-1}<1/2$ for $n\ge128$: check the inequality at 128 by rational powers, then use the ratio $(23/25)(1+1/n)<1$. The binomial expansion bounded by a geometric series gives $(1+5x^{n-1})^n<2$. In particular $r_\pm^n<2x^n$, and $x\pm7x^n$ are both between $1/2$ and $19/20$.

For either rational $r$, start with residual $R_0=1$. For $j=1,\ldots,n-1$ select $b_j=1$ if $R_{j-1}\ge r^j$ and zero otherwise, and set $R_j=R_{j-1}-b_jr^j$. The induction $0\le R_j<r^j$ holds since $r>1/2$; the first step has $b_1=1$ and $R_1=1-r<r$. Choose the final digit to be one unconditionally and form
$$
 P(X)=-1+\sum_{j=1}^{n-1} b_jX^j+X^n .
$$
Then $|P(r)|=|r^n-R_{n-1}|\le r^n$. This polynomial increases with derivative at least one on the positive axis, is negative at zero and positive at one, so its unique positive root $\alpha$ satisfies $|\alpha-r|\le r^n$. Inserting the two bands proves the claimed root bounds. On the segment from $x$ to $\alpha$ the derivative lies between one and $\sum_{j\ge1}j(19/20)^{j-1}=400$. The asserted bounds for $P(x)$ follow. Its coefficient norm is at most $n+1$, and the orientation of each nonzero value is determined by the side of its root.

For any hypothetical primitive minimal polynomial $Q=a\prod_{j=1}^t(X-\alpha_j)$ with $\alpha_1=G$, the conjugate factor in DET-0001 is $C_Q=|a|\prod_{j>1}\max(1,|\alpha_j|)$. Its nonzero integer constant term gives $1\le |Q(0)|\le G C_Q$. Thus at the universal lower barrier $C_Q\ge1/G$, this family's lower bound $|P_n^\pm(G)|>2G^n$ already exceeds $C_Q^{-n}$. None of these witnesses can contradict the resultant inequality by its coefficient-norm estimate, whatever their observed decay. The opposite-side roots also prove that no positive-width neighborhood about $G$ separates all height-one candidates across unbounded degrees. This last statement concerns the power of an interval test and leaves open whether any such polynomial actually vanishes at $G$. [DET-0001, resultant criterion](../../../determinants/README.md) · [Six exact examples](frontier.jsonl)
