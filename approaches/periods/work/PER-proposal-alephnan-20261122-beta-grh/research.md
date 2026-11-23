# What the beta value tells us about Catalan's constant

## The character and the reflected value

Let $\chi=\chi_{-4}$ be the primitive, real, odd character of conductor $4$. Its values on $0,1,2,3\bmod 4$ are $0,1,0,-1$. For $\Re s>1$ the Dirichlet series and Euler product converge absolutely, so
$$
G=L(2,\chi)=\beta(2)>0,\qquad
L(s,\chi)=\prod_{p>2}(1-\chi(p)p^{-s})^{-1}.
$$
Positivity also follows by pairing consecutive terms of the defining series. For this odd character the positive odd integers have Euler's special-value formula, for instance $\beta(1)=\pi/4$ and $\beta(3)=\pi^3/32$. The even integer $2$ has the other parity. [DLMF §25.15(i), equations 1–2](https://dlmf.nist.gov/25.15) · [Rivoal and Zudilin, introduction, odd-value formula](https://rivoal.perso.math.cnrs.fr/articles/betacatalan.pdf)

**Proved here from the functional equation.** The character's Gauss sum is $i+(-1)(-i)=2i$. Substitution in DLMF 25.15.5 gives the meromorphic identity
$$
\beta(1-s)=(2/\pi)^s\Gamma(s)\sin(\pi s/2)\,\beta(s).
$$
At $s=2$ the sine has a simple zero with derivative $-\pi/2$. Differentiating both sides, including the minus sign from $1-s$, gives
$$
\beta(-1)=0,\qquad \beta'(-1)=2G/\pi.
$$
Since $G>0$, the zero at $-1$ is simple. The quotient $2G/\beta'(-1)$ is $\pi$, so **at least one of $G$ and $\beta'(-1)$ is transcendental**. If $G$ were algebraic, the derivative would supply that transcendence. The identity leaves that possibility open. [NIST DLMF, version 1.2.8, equation 25.15.5](https://dlmf.nist.gov/25.15.E5)

A second exact check comes from the absolutely convergent series at $i$. Separating odd and even powers gives $\operatorname{Li}_2(i)=-\pi^2/48+iG$. Indeed, the even powers contribute $\frac14\sum_{k\ge1}(-1)^k/k^2=-\pi^2/48$. Thus $\operatorname{Li}_2(i)$ is already transcendental because its real part is transcendental. The Bloch–Wigner dilogarithm has $D(i)=G$, since its correction term contains $\log|i|=0$. The arithmetic question singles out this imaginary part. [DLMF 25.12.1](https://dlmf.nist.gov/25.12.E1) · [Zagier, *The dilogarithm in geometry and number theory*, §3](https://people.mpim-bonn.mpg.de/zagier/files/scanned/DilogarithmInGeometryAndNumberTh/fulltext.pdf)

## What Dirichlet GRH buys for the Euler product

Ordinary RH concerns $\zeta(s)$. The Dirichlet GRH statement includes $\chi_{-4}$ and places its nontrivial zeros on $\Re s=1/2$. Sutherland's verification record for the November 2026 Alpöge release lists the primitive-character declaration `LFunction_eq_zero_re_of_isPrimitive` and the broader nonvanishing declaration `LFunction_ne_zero_of_half_lt_re`. It reports independent kernel checks and comparisons with Mathlib-based statements. We use the zero-location assertion in full in the following estimate. At $s=2$ the Euler factors are positive and their product already converges to a nonzero value. [Sutherland, statements 3–5 and verification log, accessed 22 November 2026](https://math.mit.edu/~drew/grh/)

For real $x\ge3$, write
$$
 R_x=\prod_{2<p\le x}\frac{p^2}{p^2-\chi(p)}=\frac{a_x}{q_x},
 \qquad \gcd(a_x,q_x)=1,\quad q_x>0.
$$
Let $\pi(x;4,r)$ count primes in residue class $r$ and $\pi(x)$ count all primes. Theorem 1 of Ernvall-Hytönen and Palojärvi, applied under GRH at modulus $4$ and to the coprime residues $1,3$, gives
$A(x)=\pi(x;4,1)-\pi(x;4,3)=O(\sqrt x\log x)$. The main terms cancel. The theorem assumes $x\ge q\ge3$, which suffices for this asymptotic. [Ernvall-Hytönen and Palojärvi, arXiv:2003.01925v4, Theorem 1](https://arxiv.org/abs/2003.01925v4)

Taking real logarithms, the terms of exponent at least two contribute $O(\sum_{n>x}n^{-4})=O(x^{-3})$. Partial summation for the first powers gives
$$
 \log(G/R_x)=
 -\frac{A(x)}{x^2}+2\int_x^\infty\frac{A(t)}{t^3}\,dt+O(x^{-3})
 =O(x^{-3/2}\log x).
$$
Exponentiation preserves this order because $R_x\to G>0$. This displays an actual gain over the $O(x^{-1})$ bound from summing absolute values over integers.

**Unconditional denominator obstruction.** The numerator in the unreduced product is odd. Thus every factor of two in the denominator survives all cancellations. Writing $v_2$ for the exponent of two in an integer, we have
$$
 v_2(q_x)=\sum_{2<p\le x}v_2(p^2-\chi(p))\ \ge\ \pi(x)-1 .
$$
For $p\equiv3\bmod4$ the summand is $1$. For $p\equiv1\bmod4$ it is $1+v_2(p-1)\ge3$. Hence $q_x\ge 2^{\pi(x)-1}$. The prime number theorem shows that for every fixed $d>0$, $q_x^d x^{-3/2}\log x\to\infty$. A fixed algebraic number $\alpha$ of degree $d$ satisfies $|\alpha-a/q|\ge c_\alpha q^{-d}$ for distinct nearby rationals $a/q$ in lowest terms. To see this, evaluate its integer minimal polynomial at $a/q$ and use the mean-value theorem on a bounded interval around $\alpha$. The GRH error bound therefore leaves room for algebraic values of every fixed degree. [DLMF, prime number theorem](https://dlmf.nist.gov/27.2.E3)

There is also an unconditional statement about the *actual* errors. Let $p^-$ be the preceding odd prime. At every sufficiently large odd prime $p$,
$$
 |R_p-R_{p^-}|=\frac{R_{p^-}}{p^2-\chi(p)}
 \ge \frac{G}{2(p^2+1)} .
$$
At least one endpoint then has error at least $G/[4(p^2+1)]$. Both denominators are at least $2^{\pi(p)-2}$. It follows that for each fixed real $d>0$,
$$
 \limsup_{p\to\infty,\ p\ \mathrm{prime}}q_p^d\,|G-R_p|=\infty .
$$
This rules out convergence of that product to zero along all prime cutoffs. Exceptional, nonconsecutive subsequences remain open. At the finite checkpoint $x=499$, the reduced denominator has 1,017 binary digits and $v_2(q_x)=223$. [Exact checks](certificate.txt)

**A possible role for GRH in another construction.** Suppose a denominator calculation for auxiliary polynomials leaves a signed sum of $\log p$ over the two odd residue classes modulo $4$. For fixed $0<u<v$, partial summation of the same $A(x)$ gives, under Dirichlet GRH,
$$
 \sum_{un<p\le vn}\chi(p)\log p=O_{u,v}(\sqrt n\log^2 n).
$$
Indeed, the sum up to $x$ is $A(x)\log x-\int_2^x A(t)\,dt/t$. By the prime number theorem, the corresponding unsigned sum is asymptotic to $(v-u)n$. This difference in scales could matter in a height estimate. The first arithmetic obligation would be to derive the signed sum for the **reduced** coefficients of an actual auxiliary polynomial. A bound for the distribution of primes supplies no such cancellation on its own.

## The conjecture for this motive

Work over $\mathbb Q$ in the neutral Tannakian category of Nori motives with rational coefficients, with the Betti fiber functor. In §6 of Eskandari, Murty and Nemoto v3, Definition 6.2 constructs a rank-two motive $C$. Its subobject is $\mathbb Q(0)$ and its rank-one quotient $T$ becomes $\mathbb Q(-2)$ over $\mathbb Q(i)$. In the rational bases of equation (6.3) the Betti–de Rham comparison matrix is
$$
 M=\begin{pmatrix}1&G\\0&\delta\end{pmatrix},
 \qquad \delta=-2i\pi^2 .
$$
The introduction rescales the second row by a nonzero rational number. We use (6.3) throughout. [Eskandari, Murty and Nemoto, arXiv:2510.20648v3, §§2 and 6](https://arxiv.org/html/2510.20648v3#S6)

**1. Irrationality detects nonsplitting over $\mathbb Q$.** If the motive split, its two summands would give compatible rational complementary lines in both realizations. With the unit and quotient bases fixed, a lift of the quotient on the de Rham side changes by $a$ times the unit. A lift of the unit functional on the Betti side changes by $b$ times the quotient functional, with $a,b\in\mathbb Q$. Their off-diagonal pairing in split bases would be $G+a+b\delta=0$. Since $\delta$ is purely imaginary and nonzero, $b=0$ and then $G=-a\in\mathbb Q$. The released irrationality theorem excludes this. The argument uses rational bases over $\mathbb Q$ before any base change. [OpenAI, pinned declaration `OAI.InternalCatalan.catalan_irrational`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/Catalan/Results/Conclusions.lean)

**2. The motivic symmetry group has dimension two.** Let $H$ be the group of the tensor category generated by $C$ and its dual. In an adapted Betti basis its faithful action preserves the unit pointwise, so $H$ is a closed subgroup of the matrices $\bigl(\begin{smallmatrix}1&u\\0&t\end{smallmatrix}\bigr)$. The diagonal character on $T$ has image $\mathbb G_m$. Indeed, $T$ has infinite tensor order since its base change is $\mathbb Q(-2)$ of nonzero weight. A proper algebraic subgroup of $\mathbb G_m$ would be finite and make some power of $T$ trivial. The kernel on the diagonal is a closed subgroup of $\mathbb G_a$. In characteristic zero it is either trivial or all of $\mathbb G_a$. A trivial kernel would make $H$ a torus, whose rational representations split into semisimple representations. Tannakian duality would then split $C$, contradicting step 1. Consequently the kernel and the diagonal each contribute one dimension, giving $\dim H=2$. [Deligne and Milne, *Tannakian Categories*, 1982, Theorem 2.11](https://www.math.columbia.edu/~dejong/tannakian/Deligne-Milne-Tannakian-Categories.pdf)

**3. Conditional consequence.** The field generated by the periods of $C$ is $\mathbb Q(G,\delta)$. It has the same transcendence degree as $\mathbb Q(G,\pi)$ because $\delta=-2i\pi^2$ and $\pi^4=-\delta^2/4$. The numerical Grothendieck period conjecture for this single $C$ asserts that the transcendence degree equals $\dim H$. Steps 1–2 therefore give the equivalence
$$
 \text{period conjecture for }C\quad\Longleftrightarrow\quad
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(\pi,G)=2.
$$
Under that conjecture $G$ and $\pi$ are algebraically independent. In particular $P(G)\ne0$ for every nonzero $P\in\mathbb Z[X]$. The statement is stronger than transcendence of $G$ alone. Bakker and Tsimerman distinguish their arithmetic Conjecture 1.1 from their proved functional Theorem 4.25, whose ground field is a function field of a complex variety. Specializing a varying period to the number $G$ is the arithmetic step still needed here. [Bakker and Tsimerman, published Conjecture 1.1 and Theorem 4.25](https://doi.org/10.1017/fms.2025.10036)

## A first unconditional target

In the symmetric square of $C$, the first row of the period matrix in the monomial bases is $(1,G,G^2)$. It follows directly by evaluating $\eta^2,\eta\omega_0,\omega_0^2$ on the square of the first Betti functional. Thus a rational linear independence result for **these three numerical periods** would exclude exact degree two as well as degree one. Full transcendence would require all degrees. The analogous first row in the $d$th symmetric power is $(1,G,\ldots,G^d)$. The diagonal and unipotent dimensions above determine expected relations of these periods. The conjecture is used precisely in passing to numerical algebraic independence.

The [quadratic pilot](quadratic-pilot.md) tests how much cancellation in the beta series survives conversion to primitive integer coefficients. It supplies a concrete denominator calculation for the next attempt.
