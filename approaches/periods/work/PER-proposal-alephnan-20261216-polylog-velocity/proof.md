# Catalan's constant and the weight-two polylogarithm velocity

Result IDs `PER-20261216.velocity-reduction` (proved here), `PER-20261216.oai-velocity-statement` (source statement checked) and `PER-20261216.catalan-transcendence-conditional` (conditional). Throughout

$$
G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4}),\qquad
\operatorname{Li}_2(\xi)=\sum_{k\ge1}\frac{\xi^k}{k^2}\quad(|\xi|\le1),
$$

and a *derivation of $\mathbb C$* is an additive map $D:\mathbb C\to\mathbb C$ with $D(xy)=x\,D(y)+y\,D(x)$. Such a map is automatically $\mathbb Q$-linear. Its *constants* are the numbers $z$ with $D(z)=0$.

## 0. Criterion and rate check

This package introduces no approximating family, so none of the three rate templates of the project applies. The criterion is the derivation criterion (Lemma 1): a derivation $D$ of $\mathbb C$ with $D(z)\ne0$ certifies that $z$ is transcendental over $\mathbb Q$, indeed over the whole field of constants of $D$. It has no heights, no denominators and no asymptotic parameter. Its only threshold is $D(G)\ne0$.

| Quantity | Value | Source |
| --- | --- | --- |
| Criterion | $D(G)\ne0$ for one derivation $D$ of $\mathbb C$ | Lemma 1 |
| Value of $D(G)$ under the hypothesis | $8G$, exactly | Theorem A(i) |
| Margin | $8G\ge 64/9>0$, since $8/9\le G\le 209/225$ | Lemma 3 |
| Cost of the hypothesis | equivalent to "$G$ is transcendental over $\mathbb Q(\pi)$" | Proposition B |

**Decision.** The margin is positive, so the reduction goes through. The last row is the honest price: the hypothesis is exactly as strong as the conclusion over $\mathbb Q(\pi)$. The reduction removes no difficulty. What it does is isolate one precisely stated sentence, written with elementary objects only, whose truth is equivalent to the algebraic independence of $\pi$ and $G$, and show that this sentence is an instance of a declaration in OpenAI's released Lean library. Everything that remains to be believed is in Section 4.

## 1. Statements

**Hypothesis $V_2$ (weight-two velocity at $\pm i$).** There is a derivation $D$ of $\mathbb C$ with

$$
D\bigl(\operatorname{Li}_2(\xi)\bigr)=4\Bigl(\operatorname{Li}_2(\xi)-\overline{\operatorname{Li}_2(\xi)}\Bigr)\qquad\text{for }\xi=i\text{ and }\xi=-i. \tag{V}
$$

**Theorem A (proved here).** Let $D$ be a derivation of $\mathbb C$ satisfying (V). Then:

1. $D(G)=8G$, $D(\pi)=0$, and $D(\alpha)=0$ for every algebraic number $\alpha$.
2. $G$ is transcendental over $\mathbb Q$. More precisely $G$ is transcendental over the field of constants of $D$, which contains $\overline{\mathbb Q}(\pi)$.
3. For every $c\in\mathbb Q$ the number $G-c\pi^2$ is irrational. Consequently $1,\pi^2,G$ are linearly independent over $\mathbb Q$, using the classical irrationality of $\pi^2$ (Legendre).

**Proposition B (proved here, not formalized).** If $G$ is transcendental over $\mathbb Q(\pi)$, then $V_2$ holds. Hence $V_2$ is equivalent to "$G$ is transcendental over $\mathbb Q(\pi)$", and, by Lindemann's theorem, to the algebraic independence of $\pi$ and $G$ over $\mathbb Q$.

**Source statement S (source statement checked).** The Lean library of [openai/math](https://github.com/openai/math) at commit `d8a83e95f2784780115951f4e26343f0de305676` contains a proposition `PolylogVelocityTheorem` and a closed declaration `PolylogVelocityTheorem.assembled` of that type. Section 4 quotes them.

**Lemma C (bridge, proved here).** `PolylogVelocityTheorem` implies $V_2$: specialize to weight $k=2$, the identity automorphism, index $d=1$ and $\xi=\eta=\pm i$. The Lean check of this step is made against a verbatim copy of OpenAI's statement over OpenAI's own definitions. Section 6 says why, and what remains to identify the copy with the original.

**Theorem D (conditional).** If the declaration `PolylogVelocityTheorem.assembled` of the pinned OpenAI library is a valid proof of its statement, then $G$ is transcendental, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$, and $1,\pi^2,G$ are $\mathbb Q$-linearly independent.

Theorem D is Lemma C followed by Theorem A. Its hypothesis is not established here: the OpenAI proof was neither reviewed nor fully compiled for this package. The checks actually performed are listed in [replay.md](replay.md).

## 2. Proof of Theorem A

**Lemma 1 (derivation criterion).** Let $K\subset L$ be fields of characteristic zero and $D:L\to L$ a derivation vanishing on $K$. If $z\in L$ is algebraic over $K$, then $D(z)=0$. Equivalently, $D(z)\ne0$ implies that $z$ is transcendental over $K$.

*Proof.* Let $p\in K[X]$ be the minimal polynomial of $z$. The Leibniz rule gives $D(z^n)=nz^{n-1}D(z)$, and $D$ kills the coefficients of $p$, so $0=D(p(z))=p'(z)\,D(z)$. In characteristic zero $p'\ne0$ and $\deg p'<\deg p$, so $p'(z)\ne0$ by minimality. Hence $D(z)=0$. $\square$

**Lemma 1′ (constants).** The constants $C_D=\{z:D(z)=0\}$ of a derivation $D$ of $L$ form a subfield, $D$ is $C_D$-linear, and $D(z)\ne0$ implies that $z$ is transcendental over $C_D$.

*Proof.* Sums, products and inverses of constants are constants by additivity, the Leibniz rule and $D(a^{-1})=-a^{-2}D(a)$. For $c\in C_D$, $D(cx)=cD(x)+xD(c)=cD(x)$. So $D$ is a derivation vanishing on $C_D$ and Lemma 1 applies with $K=C_D$. $\square$

**Lemma 2 (the dilogarithm at $\pm i$).**

1. $\overline{\operatorname{Li}_2(\xi)}=\operatorname{Li}_2(\bar\xi)$ for $|\xi|\le1$.
2. $\operatorname{Li}_2(i)-\operatorname{Li}_2(-i)=2iG$.
3. $\operatorname{Li}_2(i)+\operatorname{Li}_2(-i)=-\pi^2/24$.

*Proof.* The series converges absolutely for $|\xi|\le1$, by comparison with $\sum1/k^2$, so it may be conjugated termwise and split into even and odd indices. Part 1 is termwise conjugation. For part 2, $i^k-(-i)^k$ vanishes for even $k$ and equals $2i(-1)^j$ for $k=2j+1$, so the difference is $2i\sum_j(-1)^j/(2j+1)^2=2iG$. For part 3, $i^k+(-i)^k$ vanishes for odd $k$ and equals $2(-1)^j$ for $k=2j$, so the sum is $\tfrac12\sum_{j\ge1}(-1)^j/j^2$. Splitting Euler's $\sum1/n^2=\pi^2/6$ into even and odd $n$ gives $\sum_{n\text{ even}}1/n^2=\pi^2/24$ and $\sum_{n\text{ odd}}1/n^2=\pi^2/8$, hence $\sum_{j\ge1}(-1)^j/j^2=\pi^2/24-\pi^2/8=-\pi^2/12$. $\square$

In particular $\operatorname{Li}_2(\pm i)=-\pi^2/48\pm iG$.

**Lemma 3 (enclosure).** $8/9\le G\le 209/225$. In particular $G\ne0$.

*Proof.* The terms $1/(2j+1)^2$ decrease to zero, so the partial sums of the alternating series bracket its sum: $1-\tfrac19\le G\le1-\tfrac19+\tfrac1{25}$. $\square$

*Proof of Theorem A.* Put $a=\operatorname{Li}_2(i)$ and $b=\operatorname{Li}_2(-i)$. By Lemma 2.1, $\bar a=b$ and $\bar b=a$, so (V) reads

$$
D(a)=4(a-b),\qquad D(b)=4(b-a).
$$

Subtracting and adding,

$$
D(a-b)=8(a-b),\qquad D(a+b)=0 .
$$

By Lemma 1 with $K=\mathbb Q$, $D$ kills every algebraic number, in particular $2$, $24$ and $i$. With Lemma 2.2 the first identity becomes $2i\,D(G)=D(2iG)=16iG$, that is,

$$
D(G)=8G .
$$

With Lemma 2.3 the second identity becomes $D(\pi^2)=0$, so $2\pi\,D(\pi)=0$ and $D(\pi)=0$. This proves part 1.

By Lemma 3, $D(G)=8G\ne0$. Lemma 1 gives transcendence over $\mathbb Q$. Lemma 1′ gives transcendence over $C_D$, and $C_D$ contains every algebraic number and $\pi$ by part 1, hence the field $\overline{\mathbb Q}(\pi)$. This proves part 2.

For part 3 suppose $G=r+c\pi^2$ with $r,c\in\mathbb Q$. Applying $D$ gives $8G=D(r)+c\,D(\pi^2)=0$, contradicting $G\ne0$. If $x+y\pi^2+zG=0$ with rational $x,y,z$, then $z=0$ by what was just proved, and then $y=0$ and $x=0$ because $\pi^2$ is irrational. $\square$

## 3. The hypothesis is as strong as the conclusion

*Proof of Proposition B.* Assume $G$ is transcendental over $k_0=\mathbb Q(\pi)$. Then $k_1=k_0(G)$ is a rational function field in $G$ over $k_0$, and $\delta=8G\,\frac{d}{dG}$ is a derivation of $k_1$ which vanishes on $k_0$ and satisfies $\delta(G)=8G$. In characteristic zero a derivation of a field extends to any extension field: choose a transcendence basis of $\mathbb C$ over $k_1$, send its elements to $0$, and extend uniquely along the remaining algebraic extension (Lang, *Algebra*, Chapter VIII, §5). Let $D$ be such an extension to $\mathbb C$. Then $D(\pi)=0$, $D(i)=0$ and $D(G)=8G$, so by Lemma 2

$$
D\bigl(\operatorname{Li}_2(\pm i)\bigr)=D\bigl(-\tfrac{\pi^2}{48}\pm iG\bigr)=\pm 8iG=4\bigl(\operatorname{Li}_2(\pm i)-\operatorname{Li}_2(\mp i)\bigr),
$$

which is (V). The converse is Theorem A.2. $\square$

So nothing is gained in strength. A proof of $V_2$ is a proof that $\pi$ and $G$ are algebraically independent, no more and no less. The value of the reduction is that $V_2$ is the shape in which the OpenAI library asserts it.

## 4. The imported statement

### 4.1 Text

File `lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean`, Git blob `bfe08dd1be3b6414ab0ea839b80752a515fffe1f`, lines 81–98, first present in commit `2c4c41bc28c6b9ea621a8ca587988cfff55c269c` (12 December 2026) and unchanged at `d8a83e95f2784780115951f4e26343f0de305676` (14 December 2026):

```lean
/-- A family of derivations for weight k, indexed by all automorphisms. -/
structure PolylogVelocity (k : ℕ) (V : GalC → CDer) : Prop where
  one (σ) : F1 ≤ (V σ).constField
  mzv (σ τ) : mzvField ≤ (V σ - V τ).constField
  formula (σ : GalC) (d : ℕ) {ξ η : ℂˣ} (he : σ ξ = η)
      (hq : ξ.val ∈ qbar) (ho : IsOfFinOrder ξ) :
    V σ (pathLi d ξ) =
      if d+1 = k then 2 * (d+1 : ℂ) *
        (pathLi d η - (-1 : ℂ)^(d+1) * conj (pathLi d η)) else 0

@[expose] def PolylogVelocityTheorem : Prop :=
  ∀ k, 2 ≤ k → ∃ V, PolylogVelocity k V

theorem PolylogVelocityTheorem.assemblyStep [FreeLine] [GeometricGeneric] [HComparisonTheorem]
    (hs : ShortF1) (hp : PathConjugates) (hr : Hoffman.Realization) :
    PolylogVelocityTheorem
```

Here `CDer` abbreviates `Derivation ℚ ℂ ℂ`, `GalC` abbreviates `ℂ ≃+* ℂ`, `qbar` is `algebraicClosure ℚ ℂ`, `F1` is OpenAI's field of periods of one-motives, `mzvField` its field of multiple zeta values, and `constField` the field of constants. `pathLi d ξ` is defined as a regularized iterated-integral coefficient. OpenAI's theorem `hasSum_pathLi` (file `.../Dirichlet/Li.lean`) identifies it, for $|\xi|\le1$ and $d\ge1$, with $\sum_k\xi^k/k^{d+1}$. In Lean that sum runs over $k\ge0$, and the term $k=0$ is $0$ by the convention $x/0=0$.

The closed declaration is in `lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean`:

```lean
theorem OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled :
    OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem :=
  @OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assemblyStep
    (@OAI.NumberTheory.Transcendence.Curves.FreeLine.assembled)
    (@OAI.NumberTheory.Transcendence.MixedTate.GeometricGeneric.assembled)
    (@OAI.NumberTheory.Transcendence.MumfordTate.HComparisonTheorem.assembled)
    (@OAI.NumberTheory.Transcendence.MixedTate.ShortF1.assembled)
    (@OAI.NumberTheory.Transcendence.Curves.PathConjugates.assembled)
    (@OAI.NumberTheory.Transcendence.MixedTate.Hoffman.Realization.assembled)
```

### 4.2 Specialization (Lemma C)

Take $k=2$ and let $V$ be a family as in `PolylogVelocity 2 V`. Put $D=V(\mathrm{id})$. In `formula` take $\sigma=\mathrm{id}$, $d=1$ and $\xi=\eta=i$. The side conditions hold: $i$ is algebraic, $i^4=1$, and $\mathrm{id}(i)=i$. Since $d+1=k$, the formula reads

$$
D(\texttt{pathLi}\ 1\ i)=2\cdot2\cdot\bigl(\texttt{pathLi}\ 1\ i-(-1)^2\,\overline{\texttt{pathLi}\ 1\ i}\bigr),
$$

and `hasSum_pathLi` gives $\texttt{pathLi}\ 1\ i=\operatorname{Li}_2(i)$. This is (V) at $\xi=i$. The case $\xi=-i$ is identical. So `PolylogVelocityTheorem` implies $V_2$. $\square$

The specialization is not vacuous. By Lemma 2 the number OpenAI's formula speaks about is $\texttt{pathLi}\ 1\ i=-\pi^2/48+iG$ (Lean: `pathLi_one_unitI`), whose imaginary part is the constant of this project.

Only the field `formula` is used, at two points. The fields `one` and `mzv` are not needed: $D(\pi)=0$ is a consequence of (V) by Theorem A.

### 4.3 What the OpenAI library itself concludes

The same directory derives from `PolylogVelocityTheorem` the proposition `DirichletOverOne` (algebraic independence over `F1` of the values $L(n,\chi)$ for primitive $\chi$ with $\chi(-1)=(-1)^{n-1}$, $n\ge2$). The file `Proof.lean` combines the derivations $V_\sigma$ over all automorphisms $\sigma$ with Dirichlet characters, obtains for each index a derivation with $D(L(n,\chi))=4n\,L(n,\chi)$ that kills the other values, and concludes by a triangularity lemma. At $n=2$ the factor $4n$ is the $8$ of Theorem A. From `DirichletOverOne` and two further inputs the library derives the proposition `DirichletBounds`, whose field

```lean
catalan : IntegerBound (∑' m : ℕ, (-1 : ℂ)^m / (2*m+1)^2)
```

is a quantitative transcendence statement for $G$: for some $C\ge2$ and every nonzero $f\in\mathbb Z[X]$,
$f(G)\ne0$ and $-\log_2|f(G)|\le 2^{\,C\,(\log_2(3+\deg f+\log_2 H(f)))^{C}}$, with $H(f)$ the largest absolute value of a coefficient. So transcendence of $G$ is asserted inside the library itself, although no theorem there states it for the real number $G$. The bridge `CatalanVelocityOAI/Bounds.lean` checks that this field implies `Transcendental ℚ G` for the same real number $G$. That bound is not of irrationality-exponent strength, so rung M1 is not affected.

The certificate of this package does not follow OpenAI's route. It needs one weight, one automorphism and two points, and no characters, $L$-series or triangularity. This is what makes the hypothesis $V_2$ short enough to state in a few lines of Mathlib vocabulary, and it is why the closed statement of this package depends on the 3,665-module cone of the velocity theorem and not on the 4,806-module cone of `DirichletBounds`.

### 4.4 Standing of the imported statement

Facts established by reading the pinned repository; details and commands are in [source-audit.md](source-audit.md).

- The declaration is not among the results documented for the release. `lean/docs/382.md`, the formalization index and the Comparator challenges do not mention Catalan's constant, Dirichlet $L$-values or the velocity theorem for this family. The only Catalan challenge is the irrationality statement of September 2026.
- No manuscript of the release mentions Catalan's constant, and the labels the Lean docstrings cite for the Dirichlet theorem occur in no released source. The family's stated results are Schanuel's conjecture, algebraic independence of $\pi$ and the odd zeta values, and related statements. The manuscripts rest on a "period orbit bound", and the release note lists the monodromy theorem for period relations as *not* covered by the Comparator statements.
- OpenAI's README describes the manuscripts as "a form of raw research data" and says that "Some of the unformalized results could have issues".
- `PolylogVelocityTheorem.assembled` rests on 289 further named `.assembled` propositions in nine files. Of the 290, 265 lie below `MumfordTate.ArchTheorem`, which asserts that the period point of every "Archimedean geometric" system is Zariski dense in its torsor. Read at face value that is a statement of period-conjecture type. The file has an import cone of 3,665 OpenAI modules and 909,244 lines above Mathlib.
- The cone was not fully compiled for this package. One module in the cone of the statement itself, `Geo.Deligne.AlgHodge`, exceeded the memory limit of the session, and 128 of the 3,665 modules depend on it. [replay.md](replay.md) lists what was compiled.
- Transcendence of $G$ was a well-known open problem before this release, and no published method reaches it. This project's own ladder lists it as having no known method.
- No search for external review of the release was made for this package.

For these reasons Theorem D is labelled **conditional**, and the project ladder is not advanced by it. A reviewer who wants to discharge the hypothesis has one precise task: replay the kernel check of `PolylogVelocityTheorem.assembled` at the pinned commit and audit its axioms. The closing file `lean/CatalanVelocityOAI/Closed.lean` then turns that replay into a statement about $G$ that mentions Mathlib definitions only.

## 5. Why a derivation of this shape is expected

This section is orientation. Nothing in it is used in the proofs above, and none of it was verified here.

**The extension.** For a root of unity $\xi$ the number $\operatorname{Li}_2(\xi)$ is a period of a mixed Tate structure which is an extension of $\mathbb Q(0)$ by $\mathbb Q(2)$, with period matrix

$$
P=\begin{pmatrix}(2\pi i)^2&\operatorname{Li}_2(\xi)\\0&1\end{pmatrix}
$$

in rational Betti and algebraic de Rham bases. This is the matrix `TMatrix.step 1 y` of the OpenAI sources with $y=\operatorname{Li}_2(\xi)$.

**The conjugate weight operator.** The Hodge filtration splits the weight filtration of a mixed Tate structure. This gives a grading operator, $\operatorname{diag}(-4,0)$ in the de Rham basis, and transported to the Betti basis it becomes the complex matrix $W=P^{-1}\operatorname{diag}(-4,0)\,P$. Its entrywise complex conjugate $\overline W$ agrees with $W$ exactly when the extension splits over $\mathbb R$. For the matrix above $\overline W-W$ is a multiple of

$$
\frac{y-\bar y}{(2\pi i)^2}\begin{pmatrix}0&1\\0&0\end{pmatrix},
$$

and $y-\bar y=2i\operatorname{Im}\operatorname{Li}_2(\xi)$ is, up to the factor $2i$, the Bloch–Wigner dilogarithm of $\xi$, which computes the Borel regulator of the corresponding class in $K_3$. In weight $n$ the same computation gives $y-(-1)^n\bar y$, which is the combination in `formula`. The private lemma `Paths.step_formula` of the OpenAI file carries out this $2\times2$ computation: transporting $\overline W$ back to the de Rham frame gives the matrix $P\,\overline W P^{-1}$ with upper right entry $2n\,(y-(-1)^n\bar y)$.

**From group elements to derivations.** The period conjecture predicts that the period matrix $P$ is a generic point, over $\overline{\mathbb Q}$, of a torsor under the motivic Galois group $H$ acting on the Betti side. Granting this, every $X$ in the Lie algebra of $H$ gives a derivation of the field generated by the periods, with $D_X(P)=PX$ up to the convention for the action, and such a derivation extends to $\mathbb C$. The Lie algebra is defined over $\mathbb Q$ in the Betti frame and it contains $W$. A subspace defined over $\mathbb Q$ is stable under applying any $\mathbb Q$-linear map of $\mathbb C$ to the entries, so it contains $\overline W$ as well. The derivation attached to $\overline W$, cut down to its part of weight $-2n$ so that it kills $2\pi i$, is the derivation of (V).

This is how the OpenAI Lean sources are organized, as far as their statements were read. The lemma `Pred.IsHGeneric.velocity_map_weight` produces, for every $\mathbb Q$-linear $\varphi:\mathbb C\to\mathbb C$, a derivation whose "velocity" on each generic system is $\varphi$ applied to the weight operator. `velocity_bridge_tate` isolates one weight and transports along an automorphism $\sigma$. Genericity of the systems is the content of the class `GeometricGeneric`, which the library derives from `ArchTheorem`.

**Where $G>0$ enters.** For $\xi=\pm1$ the value $\operatorname{Li}_2(\xi)$ is a rational multiple of $\pi^2$, it is real, the formula gives $D=0$, and nothing follows, as it must. For $\xi=i$ the imaginary part is $G$. The elementary inequality $G\ge8/9$ plays the role of the non-vanishing of the regulator on $K_3(\mathbb Q(i))$, and it is the only analytic input of Theorem A.

**Gaps between the prose and the Lean.** The released manuscripts state a "period orbit bound": relations over $\overline{\mathbb Q}$ among periods of a compatibly presented system are preserved by the identity component of the Zariski closure of the dyadic Galois image. The odd-zeta manuscript applies it to the motivic fundamental groupoid of $\mathbb P^1\setminus\{0,1,\infty\}$ with rational base points. Neither manuscript contains derivations of $\mathbb C$, complex conjugation of periods, or an extension of $\mathbb Q(0)$ by $\mathbb Q(2)$ at a root of unity. A reader who wants a prose proof of $V_2$ must therefore supply (a) a presentation of the $\operatorname{Li}_2(i)$ system of the kind the theorem allows, (b) genericity of its period point for a group whose Lie algebra contains the weight operator, and (c) the passage from the group to a derivation of $\mathbb C$ that kills $2\pi i$. In the Lean library these appear as the six inputs of `PolylogVelocityTheorem.assemblyStep`: `PathConjugates` and `FreeLine` for (a), `GeometricGeneric` and `HComparisonTheorem` for (b), and `ShortF1` and `Hoffman.Realization` for the fields `one` and `mzv`, which this package does not use. Their definitions were not audited here, so this dictionary is a reading of names and docstrings and nothing more.

## 6. Lean certificate

The certificate is written for this proof and follows its structure. It is not a copy of OpenAI's files. Layout under [lean/](lean/lakefile.toml):

| Step of this note | Lean declaration | File | Depends on |
| --- | --- | --- | --- |
| Lemma 1 | `derivation_eq_zero_of_isAlgebraic`, `transcendental_of_derivation_ne_zero` | `CatalanVelocity/Derivation.lean` | Mathlib |
| Lemma 1′ | `constants`, `overField`, `transcendental_of_le_constants`, `transcendental_over_constants`, `algebraicClosure_le_constants` | same | Mathlib |
| Lemma 2.1 | `conj_li2`, `conj_li2_I`, `conj_li2_neg_I` | `CatalanVelocity/Dilogarithm.lean` | Mathlib |
| Lemma 2.2 | `li2_I_sub_li2_neg_I` | same | Mathlib |
| Lemma 2.3 | `hasSum_alternating_inv_sq`, `li2_I_add_li2_neg_I`, `li2_I` | same | Mathlib (`hasSum_zeta_two`) |
| Lemma 3 | `catalan_lower`, `catalan_upper`, `catalan_pos` | same | Mathlib |
| Hypothesis $V_2$ | `IsWeightTwoVelocityAtI`, `WeightTwoVelocity` | `CatalanVelocity/Main.lean` | Mathlib |
| Theorem A.1 | `IsWeightTwoVelocityAtI.map_catalan`, `.map_pi_sq`, `.map_pi`, `derivation_I` | same | Mathlib |
| Theorem A.2 | `.transcendental_catalan`, `.transcendental_catalan_over_constants`, `.transcendental_catalan_over_algebraicClosure_adjoin_pi`, `transcendental_catalan_of_weightTwoVelocity`, `transcendental_catalan_series_of_velocity` | same | Mathlib |
| Theorem A.3 | `.irrational_catalan_sub`, `.linearIndependent_one_pi_sq_catalan` (hypothesis `Irrational (π ^ 2)`) | same | Mathlib |
| Lemma C, for the copy | `PolylogVelocityStatement`, `pathLi_one_eq_li2`, `pathLi_one_unitI`, `isWeightTwoVelocityAtI_of_statement`, `weightTwoVelocity_of_statement`, `transcendental_catalan_of_statement`, `irrational_catalan_sub_of_statement` | `CatalanVelocityOAI/Statement.lean` | 122 light OpenAI modules |
| Lemma C, copy to original | `statement_of_polylogVelocity`, `transcendental_catalan_of_polylogVelocityTheorem`, `irrational_catalan_sub_of_polylogVelocityTheorem` | `CatalanVelocityOAI/Velocity.lean` | OpenAI statement cone, 434 modules |
| Section 4.3 | `oai_catalan_series_eq`, `transcendental_catalan_of_dirichletBounds` | `CatalanVelocityOAI/Bounds.lean` | 2 OpenAI statement modules |
| Theorem D | `catalan_transcendental`, `catalan_sub_rat_mul_pi_sq_irrational` | `CatalanVelocityOAI/Closed.lean` | OpenAI proof cone, 3,665 modules |

**Conventions.** `catalan` is the real series $\sum_j(-1)^j/(2j+1)^2$, written as in OpenAI's Comparator challenge for the irrationality of $G$. `li2 ξ` is $\sum_{k\ge0}\xi^k/k^2$ with the term $k=0$ equal to $0$, which is the convention of `hasSum_pathLi`. Derivations are `Derivation ℚ ℂ ℂ`.

**Why Lemma C is checked on a copy.** OpenAI's file `Velocity.lean` contains the structure `PolylogVelocity` together with a proof step, so importing it means compiling 434 modules. One of them needs more memory than this session had. Everything the *statement* mentions is defined in light files, and so is `hasSum_pathLi`. `Statement.lean` imports only those (122 modules, 33,056 lines, all inside the proof cone), declares `PolylogVelocityStatement` with the three fields of OpenAI's structure repeated character for character, and proves Lemma C for it. `Velocity.lean` then passes from OpenAI's structure to the copy by the anonymous constructor `⟨h.one, h.mzv, h.formula⟩`, which type-checks only if the field types agree. That file and `Closed.lean` were not compiled here. Until they are, the identification of the copy with the original rests on two textual checks: the texts are identical (`replay.py`), and each identifier in them has a single definition in the 434-module cone of OpenAI's file (`oai_audit.py`).

**Comparator challenges.** `Challenge/Reduction.lean` states Theorem A with every definition unfolded, for the solution module `CatalanVelocity.Main`. `Challenge/Closed.lean` states Theorem D for the solution module `CatalanVelocityOAI.Closed`. Both use Mathlib vocabulary only and permit the axioms `propext`, `Quot.sound` and `Classical.choice`. Neither was run.

Proposition B is not formalized. The final statements of `Closed.lean` are

```lean
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
```

and its companion for $G-c\pi^2$. They contain no OpenAI definition and none from this package, so reading them requires trust in Mathlib's definitions only. The series is written exactly as in OpenAI's Comparator challenge for the irrationality of $G$.

Which of these files were compiled, with which toolchain, and the axioms reported, is recorded in [replay.md](replay.md). That file separates statement, declaration, kernel build, axiom audit and comparator run, and lists only checks that were performed. In short: the Mathlib-only library, `Statement.lean` and `Bounds.lean` were compiled and their axioms audited. `Velocity.lean` and `Closed.lean` were not compiled.

## 7. Scope, limits and what to attack

**Rungs.** No rung is advanced. Conditional on S the statements reach M5 (hence M0, M3, M4) and M2 for every rational slope $c$, including Litsey's four. M1 is untouched.

**Strongest inference attacked.** The step most likely to hide an error is the identification of the two sides of Lemma C: a formal statement about `pathLi` could be vacuous if `pathLi` took a junk value at $\xi=\pm i$. The bridge therefore goes through OpenAI's own `hasSum_pathLi`, which ties `pathLi 1 ξ` to the convergent series on the closed unit disc, and the hypothesis $V_2$ of the Mathlib-only part mentions the series directly. The second risk is a silent change of constant: `transcendental_catalan_series_of_velocity` states the whole reduction with every definition unfolded, and Lemma 3 pins $G$ between $8/9$ and $209/225$.

**Consistency tests of (V).** The full formula at weight two is $D(\operatorname{Li}_2(\xi))=4(\operatorname{Li}_2(\xi)-\operatorname{Li}_2(\bar\xi))$ for all roots of unity. It is compatible with the distribution relation $\operatorname{Li}_2(\xi^n)=n\sum_{\zeta^n=1}\operatorname{Li}_2(\zeta\xi)$, because that relation commutes with $\xi\mapsto\bar\xi$, and with the inversion relation, which makes $\operatorname{Li}_2(\xi)+\operatorname{Li}_2(\bar\xi)$ a rational multiple of $\pi^2$ and is sent to $0=D(\pi^2)$. At $\xi=\pm1$ it gives $D(\pi^2)=0$. So (V) contradicts no known relation. This is a sanity check, not evidence.

**Not done.** No independent review. No Comparator run. No compilation of `Velocity.lean`, of `Closed.lean` or of the full OpenAI proof cone. No reading of the 909,244 lines of that cone beyond the files named in the audit. No search for external review of the release. Proposition B is not formalized. The irrationality of $\pi^2$ is an explicit hypothesis of the formal M2 statement.

**First remaining obligation.** An independent kernel replay of `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` at the pinned commit, on a machine with more memory than this session's limit, with an axiom audit of `CatalanVelocity.catalan_transcendental`, by someone other than this package's author. The command is `OPENAI_MATH=/path/to/openai/math sh lean/replay.sh velocity closed`. After that, a human-readable account of points (a)–(c) of Section 5.

## 8. Reproduce

```sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
```

The second command is a standard-library check of Lemmas 2 and 3 in exact rational arithmetic, of the statement texts that must agree, and of the recorded hashes of the Lean sources. It runs no Lean. The Lean builds need the pinned toolchain and Mathlib revision, and the bridges need a checkout of openai/math at the pinned commit:

```sh
cd approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity
sh lean/replay.sh reduction challenge
OPENAI_MATH=/path/to/openai/math sh lean/replay.sh bridge
python -B -I oai_audit.py /path/to/openai/math --check
```

Commands, timings and outputs of the runs made for this package are in [replay.md](replay.md).
