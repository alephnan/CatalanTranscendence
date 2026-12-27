# Why one fixed loop is enough

## The criterion

An infinite set of distinct roots contradicts the finite degree of a single nonzero polynomial. The final polynomial argument uses this exact criterion without an asymptotic rate or a limit over degrees. The upstream transfer theorem uses its own auxiliary height estimates.

Let $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$, $\tau=2\pi i$ and $L=\mathrm{Log}(1+i)$ with the principal logarithm. The goal is to move a period expression equal to $4iG$ while keeping the matrix entry $\tau$ fixed. That last condition lets the coefficients of a putative algebraic relation depend on $\tau$.

[The core theorems](../lean/FixedLoop/Core.lean) use the real series itself. [The specification](../verification/Specification.lean) spells out the same targets with Mathlib alone.

## A polynomial lemma

For rational polynomials $T,F$ in finitely many coordinates, let $x$ and $y_n$ be complex points. Suppose

* every rational polynomial vanishing at $x$ vanishes at every $y_n$,
* $T(y_n)=T(x)=t$, and
* the values $F(y_n)$ are pairwise distinct.

Then $F(x)$ is transcendental over $\mathbb Q[t]$. Indeed, take any nonzero $p(Z)=\sum_j a_j Z^j$ over this subring of $\mathbb C$. For each coefficient choose $q_j\in\mathbb Q[U]$ with $q_j(t)=a_j$. The rational polynomial $H=\sum_j q_j(T)F^j$ agrees with $p(F)$ wherever $T=t$. If $p(F(x))=0$, transfer $H$ to every $y_n$. Now $p$ has infinitely many distinct complex roots. The contradiction uses $p\ne0$. There is no need to prove that $H$ is nonzero or that $t$ is transcendental.

[Transfer.lean](../lean/FixedLoop/Transfer.lean) proves the lemma for a commutative base ring $R$, an integral domain $A$ with an $R$-algebra structure, any set of coordinates and any infinite index type for the orbit. It chooses representatives by polynomial induction. The application uses $R=\mathbb Q$, $A=\mathbb C$ and indices in $\mathbb N$.

## Why polynomial relations transfer

We use OpenAI's [qualitative transfer theorem][qual] for the framed curves below. For the number field $K=\mathbb Q(i)$, write $G_K$ for the absolute Galois group. A comparison matrix $P$ has an accompanying continuous action $\Gamma:G_K\to\mathrm{GL}_r(\widehat{\mathbb Z})$. For the matrices here, the framed-curve theorem and closure under direct sums supply the approximation hypothesis called `Ready False`. The proposition `False` allows the initial threshold in these estimates to depend on the chosen data.

Let $\Gamma_2$ be projection to the 2-adic component. For every rational polynomial $h$ in the matrix entries, every $s\in G_K$ and every unital ring map $e:\mathbb Z_2\to\mathbb C$, the theorem gives

$$
h(P)=0\quad\Longrightarrow\quad h\big(P\,e(\Gamma_2(s))\big)=0 .
$$

Apply $e$ entrywise. Such an embedding exists by abstract field theory. It cannot be continuous since $2^n\to0$ in $\mathbb Z_2$ but $e(2^n)=2^n$ in $\mathbb C$. We use the action on the right of the comparison matrix. We never apply $s$ to the complex number $\pi$.

The [orbit calculation](../lean/FixedLoop/Periods.lean) needs only one matrix $A$ over $\mathbb Z_2$ and one embedding $e$. Every rational polynomial relation on $P$ must hold on $P\,e(A^n)$ for all $n\ge0$. In $A-I$ the loop column must vanish, the base column must have a single odd entry in the loop row and zeros elsewhere, and the path column must vanish in the base and loop rows. These are the conditions in [`HasDyadicOrbit`](../lean/FixedLoop/Dyadic.lean) and [`LogBlock`](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Comparison.lean#L29-L34). The current construction uses the powers of a single sign-changing automorphism. Any direct proof of this orbit condition for these period rows would suffice.

The geometric hypothesis uses estimates on a finite cover of a punctured line. [CoverTransfer.lean](../lean/FixedLoop/CoverTransfer.lean) proves the [qualitative estimates](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/Taylor/Transfer.lean#L184-L214) directly. Fix the number field, the line, an embedding into $\overline{\mathbb Q}$, a base point $a$ away from the poles and a finite set of centres. Choose the slope $c$ now. For each cover $A$ and regular cover $T$ splitting $A$, put $x=\deg A+\deg T+2$. The intercept $H$ may depend on both covers.

Pair a frame with its trace dual to form the kernel columns. Multiply the dual columns by the pole polynomial $d$ to clear poles. At the fibre over $a$, keep the Taylor coefficients through order $\deg d+1$. Their joint affine height and the degree of the field they generate enter only into $H$. OpenAI’s local estimates now give two bounds.

- The kernel coefficients through order $m$ at the chosen centres have joint affine height at most $H+cm\log x$.
- For each complex embedding and each $q$ above $a$, the kernel at $(p,q)$ has absolute value at most $\exp(H+cR)$ whenever $R\ge0$, $|z(p)|\le e^R$ and $|z(p)-w|\ge e^{-R}$ for every pole $w$.

This suffices for qualitative transfer. It avoids a polynomial bound on $H$ as the covers vary.

[Readiness.lean](../lean/FixedLoop/Readiness.lean) assembles the six geometric and direct-sum hypotheses. It obtains the path-basis cardinality from the rank formula for covers of the punctured line. [Rigidity.lean](../lean/FixedLoop/Rigidity.lean) assembles the seventh input, `LoopD.DQual`, from OpenAI’s underlying arithmetic results. These are the substantial external theorems in the proof. [Core.lean](../lean/FixedLoop/Core.lean) applies them to Karthigeyan’s blocks. The [dependency audit](../verification/Audit.lean) checks that the earlier Catalan conclusion and OpenAI’s definition of the real series are absent from the proof terms.

## Where the series occurs

Aravind Karthigeyan constructs two blocks over the same field. The first comes from $dz/z$ on the punctured line with the path $t\mapsto\exp(tL)$ and a positive loop. The second uses the twice-punctured line and the path

$$
z(r)=\frac{1-r^2}{2}+ir,\qquad -1\le r\le 1,
\qquad \alpha=\frac{dz}{1-z},\qquad\beta=\frac{dz}{z}.
$$

The functions $A=L-\mathrm{Log}(1-z)$ and $B=\mathrm{Log}(z)-\mathrm{Log}(-i)$ vanish at the start. They integrate $\alpha$ and $\beta$ respectively, with endpoint values $\tau/4$ and $\tau/2$. Inside the interval $|z|=(1+r^2)/2<1$. Differentiating $\mathrm{Li}_2(z)-\mathrm{Li}_2(-i)+LB$ gives $A\beta$. Absolute uniform convergence of the dilogarithm series on the closed disk gives endpoint continuity. The word $[\beta,\alpha]$ integrates $\alpha$ first. Its value is

$$
W=\int A\beta=\mathrm{Li}_2(i)-\mathrm{Li}_2(-i)+\tfrac12\tau L
  =2iG+\tfrac12\tau L.
$$

The difference cancels all even terms. At $2j+1$ the numerator is $2i(-1)^j$. Absolute convergence follows by comparison with $\sum n^{-2}$. This proves $2W-\tau L=4iG$ with the sign and factor used below. See [Series][series], [Orbit][orbit] and [the path comparison][arc].

## Why the step cannot vanish

The two blocks of $P$ are

$$
P_{\log}=\begin{pmatrix}\tau&L\\0&1\end{pmatrix},
\quad
P_{\rm path}=\begin{pmatrix}U&0\\H&\tau^2 I_4\end{pmatrix},
\quad
U=\begin{pmatrix}1&0&0\\\tau/4&\tau&0\\\tau/2&0&\tau\end{pmatrix}.
$$

The first column of the path block is the reference path. Its row for $[\beta,\alpha]$ contains $W$. The free generators are a clockwise loop around 1 and a counterclockwise loop around 0. With these choices the first-period matrix is $\tau I_2$. The integral word coordinates send each chosen generator to $1+X_j$. The length-two diagonal is the tensor square of the first-period matrix. In particular there is no factor of $1/2$ there. For those four columns, [`PeriodRows`](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Comparison.lean#L17-L27) only requires integral multiples of $\tau^2$ in the chosen word row, along with zeros in the first three path rows.

Choose an automorphism $g$ fixing $i$ and negating $\sqrt2$. Extend the nontrivial conjugation of $\mathbb Q(\sqrt2)$ and compose with complex conjugation $c$ if necessary to fix $i$. The commutator $\sigma=(cg)^{-1}gc$ fixes every root of unity since the cyclotomic groups are abelian. For $a^2=1+i$ we have $g(a)=\pm a$ and $(c(a)a)^2=2$. Thus $g(c(a))g(a)=-c(a)a=-c(g(a))g(a)$, so $\sigma(a)=-a$. Restrict to the algebraic numbers.

In the logarithm block the 2-adic action of $\sigma$ is upper triangular with diagonal $(1,1)$ and upper right entry $u$. The Kummer action on $a$ gives $u\equiv1\bmod 2$. Set $D=\Gamma_2(\sigma)-I$ and $M_n=P\,e(\Gamma_2(\sigma)^n)$. The three coordinates $T,L_*,W_*$ select the entries that equal $\tau,L,W$ at $P$. Write $A=\Gamma_2(\sigma)$. Since the loop column of $D$ is zero, the same column of
$$A^n-I=\left(\sum_{j=0}^{n-1}A^j\right)D$$
is zero for every $n$. Hence $T(M_n)=\tau$. The identity $M_{n+1}=M_n+M_ne(D)$ now gives $L_*(M_{n+1})-L_*(M_n)=\tau e(u)$.

Every entry in the first three rows of the path block is a rational polynomial in $T$ at $P$. The same holds in its last four columns. Transfer each of these relations. Those entries stay fixed. At $n=1$ the first three rows of $P_{\rm path}e(D_{\rm path})$ therefore vanish. Since $U$ is invertible, the first three rows of $e(D_{\rm path})$ vanish too. The two blocks are disjoint. Hence the change in $W_*$ uses only the four length-two columns and equals $\tau^2e(m)$ for one $m\in\mathbb Z_2$. We need no formula for the rest of the action.

For $F=2W_*-TL_*$ we obtain

$$
F(M_n)=4iG+n\tau^2 e(2m-u).
$$

The factor $2m-u$ is odd and hence a unit in $\mathbb Z_2$. Its image is nonzero. This proves distinctness. The [sign][sign], [Kummer calculation][kummer] and [progression][moves] are Karthigeyan's. [Periods.lean](../lean/FixedLoop/Periods.lean) retains the fixed entry $T$ alongside the progression and applies the polynomial lemma.

## Passing to the coefficient field

The lemma gives transcendence of $4iG$ over $\mathbb Q[\tau]$. Over the fraction field, $i$ is algebraic, and so is $\pi=\tau/(2i)$. Every algebraic number is algebraic over that field. If $G$ were algebraic over $\overline{\mathbb Q}(\pi)$, transitivity would make $4iG$ algebraic over $\mathbb Q(\tau)$. Clearing denominators contradicts the lemma. This proves transcendence over $\overline{\mathbb Q}(\pi)$ and hence over $\mathbb Q$. Every rational shift $G-c\pi^2$ is transcendental over $\mathbb Q$ by addition of $c\pi^2$ in the larger field.

For joint independence we need the transcendence of $\pi$. [Lindemann.lean](../lean/Lindemann.lean) proves this separately using Mathlib. If $\pi$ were algebraic, then $z=\pi i$ would be algebraic and would satisfy $e^z=-1$. Expand the vanishing product of $1+e^a$ over all conjugates $a$ of $z$. [The exponential approximation and the denominator argument](lindemann.md) turn that relation into a nonzero integer of absolute value less than one.

Now $\pi,G$ are algebraically independent over $\mathbb Q$ and over $\overline{\mathbb Q}$. Indeed, viewing a relation as a polynomial in $G$, all its coefficients must vanish at $\pi$, and therefore vanish identically. A rational relation on $1,\pi^2,G$ is the special case $a+bX^2+cY$. [Coefficients.lean](../lean/FixedLoop/Coefficients.lean) checks the changes of field and the linear consequence.

## A common derivation at i and −i

[WeightTwo.lean](../lean/WeightTwo.lean) needs only the coefficient-field theorem. Take $K=\overline{\mathbb Q}(\pi)$. Since $G$ is transcendental over $K$, the map $G\mapsto G+8G\varepsilon$ defines a $K$-algebra map from $K[G]$ to $\mathbb C[\varepsilon]/(\varepsilon^2)$. The extension from $K[G]$ to $\mathbb C$ is formally smooth. Indeed, passing to $K(G)$ is a localization, and the remaining field extension has characteristic zero. Lift the identity modulo $\varepsilon$ and take the coefficient of $\varepsilon$. This gives a [derivation](../lean/WeightTwo/Derivation.lean) with $D(G)=8G$ and $D|_K=0$. In particular $D(i)=D(\pi)=0$.

[Splitting the two series into even and odd terms](../lean/WeightTwo/Dilogarithm.lean) gives $\mathrm{Li}_2(\pm i)=-\pi^2/48\pm iG$. Thus for both $\xi=i,-i$ the same $D$ satisfies

$$
D(\mathrm{Li}_2(\xi))=4\big(\mathrm{Li}_2(\xi)-\overline{\mathrm{Li}_2(\xi)}\big).
$$

This settles the local hypothesis $V_2$ of [the earlier reduction](../approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/proof.md). The larger theorem about velocities at all weights and roots of unity lies outside the claim. The sum starting at $k=0$ in Lean has zero term there by Lean's convention for division by zero.

[qual]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/LoopD/Qual.lean
[series]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Series.lean
[orbit]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Orbit.lean
[arc]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/upstream/CatalanCurve.lean
[sign]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Sign.lean
[kummer]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Kummer.lean
[moves]: https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Comparison.lean
