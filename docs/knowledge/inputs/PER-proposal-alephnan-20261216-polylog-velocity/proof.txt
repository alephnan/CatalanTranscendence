# Catalan's constant and the weight-two polylogarithm velocity

Result IDs `PER-20261216.velocity-reduction` (proved here), `PER-20261216.oai-velocity-statement` (source statement checked) and `PER-20261216.catalan-transcendence-conditional` (conditional). Throughout

$$
G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4}),\qquad
\operatorname{Li}_2(\xi)=\sum_{k\ge1}\frac{\xi^k}{k^2}\quad(|\xi|\le1),
$$

and a *derivation of $\mathbb C$* is an additive map $D:\mathbb C\to\mathbb C$ with $D(xy)=x\,D(y)+y\,D(x)$. Such a map is automatically $\mathbb Q$-linear. Its *constants* are the numbers $z$ with $D(z)=0$. There is no continuity assumption. A continuous derivation would vanish on the dense subfield $\mathbb Q(i)$ and hence everywhere. We never differentiate a series term by term or assume that $D$ commutes with complex conjugation.

The character $\chi_{-4}$ vanishes at even integers and has $\chi_{-4}(2j+1)=(-1)^j$, so the absolutely convergent $L$-series above is precisely the Dirichlet beta value $\beta(2)$.

This note revises the proof submitted in PR #190 at `85184502865739a88eab2305b4b2f5940af74eb7` by alephnan’s Claude Code session. The statements of Theorem A and Proposition B are unchanged.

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

**Proposition B (proved here).** If $G$ is transcendental over $\mathbb Q(\pi)$, then $V_2$ holds. Hence $V_2$ is equivalent to "$G$ is transcendental over $\mathbb Q(\pi)$", and, by Lindemann's theorem, to the algebraic independence of $\pi$ and $G$ over $\mathbb Q$.

**Source statement S (source statement checked).** The Lean library of [openai/math](https://github.com/openai/math) at commit `d8a83e95f2784780115951f4e26343f0de305676` contains a proposition `PolylogVelocityTheorem` and a closed declaration `PolylogVelocityTheorem.assembled` of that type. Section 4 quotes them.

**Lemma C (bridge, proved here).** `PolylogVelocityTheorem` implies $V_2$: specialize to weight $k=2$, the identity automorphism, index $d=1$ and $\xi=\eta=\pm i$. The Lean check of this step is made against a verbatim copy of OpenAI's statement over OpenAI's own definitions. Section 6 says why, and what remains to identify the copy with the original.

**Theorem D (conditional).** If the declaration `PolylogVelocityTheorem.assembled` of the pinned OpenAI library is a valid proof of its statement, then $G$ is transcendental, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$, $G-c\pi^2$ is irrational for every $c\in\mathbb Q$, and $1,\pi^2,G$ are $\mathbb Q$-linearly independent (the last with Legendre's theorem, as in Theorem A.3).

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

Both equations use the **same** derivation. Conjugating the numerical series gives $\bar a=b$, but conjugating the equation for $D(a)$ would only give a formula for $\overline{D(a)}$. We use the separate equation for $D(b)$ supplied by (V).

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

Proposition B is also checked in Lean (Section 6). There the extension step is taken from a lemma of the OpenAI library, in a file that imports Mathlib only, and not from the textbook.

Thus $V_2$ is equivalent to transcendence over $\mathbb Q(\pi)$, or equally over $\overline{\mathbb Q}(\pi)$ since the latter extension is algebraic. Transcendence over $\mathbb Q$ alone would not justify the construction. For example $\pi$ is transcendental over $\mathbb Q$ but no derivation fixing $\pi$ can send it to $8\pi$. Proposition B concerns only the two equations of (V). It gives no converse to the full OpenAI statement about all weights and automorphisms.

## 4. The imported statement

### 4.1 Text

File `lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean`, Git blob `bfe08dd1be3b6414ab0ea839b80752a515fffe1f`, lines 81–96 (the block ends where the proof of the last declaration begins, and `:= by` is omitted), first present in commit `2c4c41bc28c6b9ea621a8ca587988cfff55c269c` (12 December 2026) and unchanged at `d8a83e95f2784780115951f4e26343f0de305676` (14 December 2026):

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

Both signs use the same $V(\mathrm{id})$ from the same witness $V$. The formula at an arbitrary $\sigma$ evaluates the right hand side at $\sigma(\xi)$.

The series identification is nontrivial. By Lemma 2 the number OpenAI's formula speaks about is $\texttt{pathLi}\ 1\ i=-\pi^2/48+iG$ (Lean: `pathLi_one_unitI`), whose imaginary part is the constant of this project.

Only the field `formula` is used, at two points. The fields `one` and `mzv` are not needed: $D(\pi)=0$ is a consequence of (V) by Theorem A.

### 4.3 What the OpenAI library itself concludes

The same directory derives from `PolylogVelocityTheorem` the proposition `DirichletOverOne` (algebraic independence over `F1` of the values $L(n,\chi)$ for primitive $\chi$ with $\chi(-1)=(-1)^{n-1}$, $n\ge2$). The file `Proof.lean` combines the derivations $V_\sigma$ over all automorphisms $\sigma$ with Dirichlet characters, obtains for each index a derivation with $D(L(n,\chi))=4n\,L(n,\chi)$ that kills the other values, and concludes by a triangularity lemma. At $n=2$ the factor $4n$ is the $8$ of Theorem A. From `DirichletOverOne` and two further inputs the library derives the proposition `DirichletBounds`, whose field

```lean
catalan : IntegerBound (∑' m : ℕ, (-1 : ℂ)^m / (2*m+1)^2)
```

is a quantitative transcendence statement for $G$: for some $C\ge2$ and every nonzero $f\in\mathbb Z[X]$,
$f(G)\ne0$ and $-\log_2|f(G)|\le 2^{\,C\,(\log_2(3+\deg f+\log_2 H(f)))^{C}}$, with $H(f)$ the largest absolute value of a coefficient. So transcendence of $G$ is asserted inside the library itself. That bound is not of irrationality-exponent strength, so rung M1 is not affected.

The library also names the constant. `MixedTate/Dirichlet/Index.lean` defines the index `DLIndex.catalan` under the heading "Catalan's constant" and proves `catalan_val_eq`, which identifies the value at that index with the real series. So `DirichletOverOne` contains the transcendence of $G$ over `F1`, one projection away. Among the lines mentioning `catalan`, the audit found the bound above and no explicit `Transcendental ℚ G` declaration ([source-audit.md](source-audit.md) §2). Two bridges of this package check that both OpenAI statements speak about the real number of Theorem A. `CatalanVelocityOAI/Bounds.lean` derives `Transcendental ℚ G` from the field `catalan`. `CatalanVelocityOAI/Dirichlet.lean` derives it, and transcendence over `F1`, from `DirichletOverOne`. Each takes OpenAI's proposition as a hypothesis, and neither is used by the reduction.

The certificate of this package does not follow OpenAI's route. It needs one weight, one automorphism and two points, and no characters, $L$-series or triangularity. This is what makes the hypothesis $V_2$ short enough to state in a few lines of Mathlib vocabulary. It does not make the dependency lighter. The closed statement depends on the 3,665-module cone of `Proofs/CommonPeriodFields.lean`, which also contains OpenAI's qualitative `DirichletOverOne.assembled`. Only the quantitative `DirichletBounds` needs the 4,806-module cone of `Proofs/JointPeriods.lean`.

### 4.4 Standing of the imported statement

Facts established by reading the pinned repository; details and commands are in [source-audit.md](source-audit.md).

- The declaration is not among the results documented for the release. `lean/docs/382.md`, the formalization index and the Comparator challenges do not mention Catalan's constant, Dirichlet $L$-values or the velocity theorem for this family. The only Catalan challenge is the irrationality statement of September 2026.
- The scan of the twelve 11 December manuscripts found neither “Catalan” nor the two labels cited in the Dirichlet docstrings. The family's stated results are Schanuel's conjecture, algebraic independence of $\pi$ and the odd zeta values, and related statements. The manuscripts rest on a "period orbit bound", and the release note lists the monodromy theorem for period relations as *not* covered by the Comparator statements.
- OpenAI's README describes the manuscripts as "a form of raw research data" and says that "Some of the unformalized results could have issues".
- `PolylogVelocityTheorem.assembled` rests on 289 further named `.assembled` propositions in nine files. Of the 290, 265 lie below `MumfordTate.ArchTheorem`, which asserts that the period point of every "Archimedean geometric" system is Zariski dense in its torsor. Read at face value that is a statement of period-conjecture type. The file has an import cone of 3,665 OpenAI modules and 909,244 lines above Mathlib.
- The cone was not fully compiled for this package. One module in the cone of the statement itself, `Geo.Deligne.AlgHodge`, exceeded the memory limit of the session, and 128 of the 3,665 modules are that module or import it. Six further modules of the proof cone exceeded the limit when compiled alone, and 14 more import one of those. The other 3,517 modules compiled. [replay.md](replay.md) has the lists.
- The project ladder at `d1de315fc0a75cb6862ac40a2e39c02a0685a940` lists transcendence of $G$ as having no known method.
- Others read the release in the same way, and earlier. Between 12 and 16 December 2026 seven parties state the transcendence of $G$, or its algebraic independence from $\pi$, as a consequence of the December release: two preprints, one of them formalized in Lean, and five further public Lean projects. Three more give conditional versions. Four of the seven name OpenAI's theorem on Dirichlet $L$-values (`DirichletOverOne.assembled`) as their input, and the library derives that theorem from the velocity theorem. All of them rest on the same unreviewed release, so they do not confirm the hypothesis of Theorem D independently. [source-audit.md](source-audit.md) §7 lists them as source statements. None was compiled or reviewed here.
- Searches on 17 December 2026 found no erratum, no issue in OpenAI's tracker, and no statement by a named mathematician that confirms or refutes the mathematics of the family. Outside builds of the import closure of the declaration are reported, one of them of OpenAI's modules as released, on a machine with 256 GiB of memory. The later review checked Sutherland's primary logs for a whole-closure replay at the earlier `0a7d702ba75d` revision (see [source-audit.md](source-audit.md) §7). His challenges did not include this package's Catalan theorem. Press coverage could not be read from this session. Expert reception is not known to this package.

For these reasons Theorem D is labelled **conditional**, and the project ladder is not advanced by it. No novelty is claimed for it. A reviewer must replay `PolylogVelocityTheorem.assembled` at the pin, check its axioms and compile both bridges against the real upstream files. The final target is the explicit real series in `CatalanVelocity.catalan_transcendental` in `lean/CatalanVelocityOAI/Closed.lean`. Its statement, axioms and proof require their own checks.

## 5. Why a derivation of this shape is expected

Nothing in this section is used in the proofs above. Sections 5.1 and 5.3 are orientation. Section 5.2 paraphrases Lean statements of the pinned OpenAI library. Those statements were read, and the audit script pins their text, but they were not compiled or checked here.

### 5.1 Heuristic

**The extension.** For a root of unity $\xi$ the number $\operatorname{Li}_2(\xi)$ is a period of a mixed Tate structure which is an extension of $\mathbb Q(0)$ by $\mathbb Q(2)$, with period matrix

$$
P=\begin{pmatrix}(2\pi i)^2&\operatorname{Li}_2(\xi)\\0&1\end{pmatrix}
$$

in rational Betti and algebraic de Rham bases. This is the matrix `TMatrix.step 1 y` of the OpenAI sources with $y=\operatorname{Li}_2(\xi)$.

**The conjugate weight operator.** The Hodge filtration splits the weight filtration of a mixed Tate structure. This gives a grading operator, $\operatorname{diag}(-4,0)$ in the de Rham basis, and transported to the Betti basis it becomes the complex matrix $W=P^{-1}\operatorname{diag}(-4,0)\,P$. Its entrywise complex conjugate $\overline W$ agrees with $W$ exactly when the extension splits over $\mathbb R$. For the matrix above $\overline W-W$ is a multiple of

$$
\frac{y-\bar y}{(2\pi i)^2}\begin{pmatrix}0&1\\0&0\end{pmatrix},
$$

and $y-\bar y=2i\operatorname{Im}\operatorname{Li}_2(\xi)$ is, up to the factor $2i$, the Bloch–Wigner dilogarithm of $\xi$, which computes the Borel regulator of the corresponding class in $K_3$. In weight $n$ the same computation gives $y-(-1)^n\bar y$, which is the combination in `formula`.

**From group elements to derivations.** The period conjecture predicts that the period matrix $P$ is a generic point, over $\overline{\mathbb Q}$, of a torsor under the motivic Galois group $H$ acting on the Betti side. Granting this, a complex Lie algebra element $X$ gives a tangent vector, hence a derivation of the period field **with values in $\mathbb C$**, with $D_X(P)=PX$ up to the convention for the action. Its values need not lie in the period field. It extends to a derivation of $\mathbb C$ by the same transcendence-basis and separability argument as in Section 3. The Lie algebra is defined over $\mathbb Q$ in the Betti frame and it contains $W$. A subspace defined over $\mathbb Q$ is stable under applying any $\mathbb Q$-linear map of $\mathbb C$ to the entries, so it contains $\overline W$ as well. The derivation attached to $\overline W$, cut down to its part of weight $-2n$ so that it kills $2\pi i$, is the derivation of (V).

**Where $G>0$ enters.** For $\xi=\pm1$ the value $\operatorname{Li}_2(\xi)$ is a rational multiple of $\pi^2$, it is real, the formula gives $D(\operatorname{Li}_2(\xi))=0$, and hence $D(\pi^2)=0$. This alone says nothing about $D$ outside the field algebraic over $\mathbb Q(\pi)$. For $\xi=i$ the imaginary part is $G$. The elementary inequality $G\ge8/9$ plays the role of the non-vanishing of the regulator on $K_3(\mathbb Q(i))$, and it is the only inequality used. The other analytic inputs of Theorem A are the absolute convergence of the series and Euler's value of $\sum1/n^2$ (Lemma 2.3). The linear independence statement also uses Legendre's theorem.

### 5.2 The last step of OpenAI's argument, as read

The proof of `PolylogVelocityTheorem.assemblyStep` has fourteen lines, and the lemmas it calls directly are short. This paraphrase was made by reading `MixedTate/Dirichlet/Velocity.lean`, `MixedTate/ArchVelocity.lean`, `MixedTate/MZVPaths.lean`, `Groups/Velocity/{Defs,Lie,Weight}.lean` and `Groups/RSys/Defs.lean`. Names in parentheses are Lean declarations of those files.

**Vocabulary.** A *system* over a field $K\subset\overline{\mathbb Q}$ (`RSys`) is an invertible complex matrix $P$, read as the period matrix from a rational Betti frame to a de Rham frame over $K$, together with a family of invertible operators on the Betti side. In this section the operators are an action of the torus $\mathbb C^\times\times\mathbb C^\times$, which stands for the Deligne splitting of a mixed Hodge structure. A set of matrices is *defined over $\mathbb Q$* when it is stable under every field automorphism of $\mathbb C$ applied to the entries (`DefinedOver`). The *group* of the system is the smallest Zariski closed subgroup of $\mathrm{GL}_n(\mathbb C)$, defined over $\mathbb Q$, that contains every operator and every jump $P^{-1}\sigma(P)$ for $\sigma\in\operatorname{Aut}(\mathbb C/K)$. The system is *generic* (`Generic`) if the Zariski closure of the conjugates $\sigma(P)$, $\sigma\in\operatorname{Aut}(\mathbb C/K)$, is the whole coset $P\cdot\text{group}$. In particular the transcendence degree over $K$ of the entries of $P$ is then the dimension of the group. For a derivation $D$ of $\mathbb C$, applied entrywise, the *velocity* of the system is $P^{-1}D(P)$ and its *right velocity* is $D(P)P^{-1}$.

**Step 1: derivations from genericity** (`Generic.velocity_mem`, `Generic.exists_velocity`, `simultaneous_velocity`). For a generic system the velocity of every derivation lies in the Lie algebra of the group, and every element of the Lie algebra is the velocity of some derivation. For a class of generic systems closed under direct sums, one derivation realizes prescribed Lie algebra elements on all systems of the class at once, provided the prescription is compatible with sums.

**Step 2: the conjugate weight operator** (`velocity_map_weight`). The weight operator $W$ of a system is the derivative at $t=1$ of the action of $(t,t)$. It lies in the Lie algebra. The Lie algebra is defined over $\mathbb Q$, so it is stable under any $\mathbb Q$-linear map of $\mathbb C$ applied to the entries (`DefinedOver.entrywise_mem`). With complex conjugation, Step 1 gives one derivation $D$ with $P^{-1}D(P)=\overline W$ on every system of the class.

**Step 3: one weight, one automorphism** (`velocity_bridge_tate`). Fix $k\ge2$ and an automorphism $\sigma$ of $\mathbb C$. There is a derivation $E_\sigma$ with two properties. It vanishes on the periods of all systems of the class whose weights lie in an interval of width two. And for triangular mixed Tate period matrices $p,q$ of equal degrees that are matched under $\sigma$ (`HConjugate`), the right velocity of $E_\sigma$ at $p$ is the part of degree $k$ of the right velocity of $D$ at $q$. The proof takes the part of weight $-2k$ of $D$, transports it from $q$ to $p$ through $P_p\,\sigma(P_p)^{-1}$, takes the part of weight $-2k$ again and rescales by a power of $2\pi i/\sigma(2\pi i)$. The transport uses the second field of `HComparisonTheorem`: matched systems have groups that correspond under the bridge $P_q^{-1}\sigma(P_p)$.

**Step 4: the polylogarithm matrix** (`pathLi_match`, `Paths.step_formula`, `Paths.shifted`). For a root of unity $\xi$ and $\eta=\sigma(\xi)$, the matrices

$$
p=\begin{pmatrix}(2\pi i)^{d+1}&\texttt{pathLi}\ d\ \xi\\0&1\end{pmatrix},\qquad
q=\begin{pmatrix}(2\pi i)^{d+1}&\texttt{pathLi}\ d\ \eta\\0&1\end{pmatrix}
$$

are matched under $\sigma$. This comes from the input `PathConjugates`: the path matrices of a line with algebraic punctures, between algebraic base points, are matched with those of the conjugate configuration, and $p$, $q$ are quotients of the path matrices of the lines punctured at $0,\xi^{-1}$ and at $0,\eta^{-1}$, from the tangential base point at $0$ to the point $1$. A match makes both systems members of the class (`HConjugate.fst`, `HConjugate.snd`). Write $y=\texttt{pathLi}\ d\ \eta$ and $t=(2\pi i)^{d+1}$, so $\bar t=(-1)^{d+1}t$. The weight operator of $q$ is $W=\bigl(\begin{smallmatrix}w&t^{-1}wy\\0&0\end{smallmatrix}\bigr)$ with $w=-2(d+1)$, and a direct multiplication gives

$$
P\,\overline W\,P^{-1}=\begin{pmatrix}w&2(d+1)\bigl(y-(-1)^{d+1}\bar y\bigr)\\0&0\end{pmatrix}.
$$

The part of degree $k$ keeps the upper right entry exactly when $d+1=k$ and removes the diagonal. Reading the upper right entry of $E_\sigma(P_p)=(\text{right velocity})\cdot P_p$ gives `formula`.

**The other two fields.** `one` holds because OpenAI's field `F1` lies in the field of periods of systems with weights in an interval of width two (`ShortF1`). `mzv` holds because the path matrices of the line punctured at $0$ and $1$ are matched with themselves under every $\sigma$ (`liMatrix_match`), so $E_\sigma-E_\tau$ has zero right velocity on them, and multiple zeta values are rational combinations of their entries (`Hoffman.Realization`).

**Where the depth is.** Steps 1 to 4 are algebra once three things are granted for the class `ArchGeometric` of systems, which the sources describe as generated from cells over $\mathbb Q$ by sums, tensor products, duals, subquotients and the unit. First, every system of the class is generic (`GeometricGeneric`, which the library derives from `MumfordTate.ArchTheorem`). Second, matched systems have corresponding groups (`HComparisonTheorem`). Third, the polylogarithm matrices at $\xi$ and $\sigma(\xi)$ are matched members of the class (`PathConjugates`, with the topological input `FreeLine`). This package needs only $\sigma=\mathrm{id}$, $k=2$, $d=1$ and $\xi=\pm i$, but the library proves no statement restricted to that case.

**What this amounts to for one matrix.** The following computation is mine, in prose only, from the definitions as read and with the Zariski topology in its usual sense. Take the system of $p$ at $d=1$, $\xi=i$ over $\overline{\mathbb Q}$, and put $c=\operatorname{Li}_2(i)/(2\pi i)^2=\tfrac1{192}-\tfrac{G}{4\pi^2}\,i$. By the definition `TMatrix.toSys` its operators are the matrices $\bigl(\begin{smallmatrix}z&(z-1)c\\0&1\end{smallmatrix}\bigr)$, $z\in\mathbb C^\times$. The group is defined over $\mathbb Q$, so it is stable under complex conjugation of the entries and contains the same matrices with $\bar c$ in place of $c$. Since $\operatorname{Im}c=-G/(4\pi^2)\ne0$, the products

$$
\begin{pmatrix}z&(z-1)c\\0&1\end{pmatrix}\begin{pmatrix}z&(z-1)\bar c\\0&1\end{pmatrix}^{-1}=\begin{pmatrix}1&(z-1)(c-\bar c)\\0&1\end{pmatrix}
$$

generate every matrix $\bigl(\begin{smallmatrix}1&b\\0&1\end{smallmatrix}\bigr)$. So the group contains the whole group $B$ of matrices $\bigl(\begin{smallmatrix}a&b\\0&1\end{smallmatrix}\bigr)$, $a\ne0$, and it equals $B$, because $B$ is closed, defined over $\mathbb Q$ and contains the operators and the jumps. Genericity of this one system says that the conjugates of $P$ over $\overline{\mathbb Q}$ are Zariski dense in $P\cdot B=B$, a surface. That holds exactly when $\pi^2$ and $\operatorname{Li}_2(i)$ are algebraically independent, that is, when $\pi$ and $G$ are. For $\xi=1$ the same computation gives $c=-\tfrac1{24}$, a one-dimensional group, and genericity is the transcendence of $\pi$.

So two assertions of the library carry the transcendence of $G$: the matrix of $\operatorname{Li}_2(i)$ belongs to the class, and every member of the class is generic. The second is a period conjecture for the class, in the form: the transcendence degree of the periods is the dimension of the group generated over $\mathbb Q$ by the Hodge torus and the Galois jumps. The derivation of (V) is the way this algebraic independence is read off, and Proposition B says that nothing is lost in reading it off.

### 5.3 Gaps between the prose and the Lean

The released manuscripts state a "period orbit bound": relations over $\overline{\mathbb Q}$ among periods of a compatibly presented system are preserved by the identity component of the Zariski closure of the dyadic Galois image. The odd-zeta manuscript applies it to the motivic fundamental groupoid of $\mathbb P^1\setminus\{0,1,\infty\}$ with rational base points. Neither manuscript contains derivations of $\mathbb C$, complex conjugation of periods, or an extension of $\mathbb Q(0)$ by $\mathbb Q(2)$ at a root of unity. A reader who wants a prose proof of $V_2$ must therefore supply (a) a presentation of the $\operatorname{Li}_2(i)$ system of the kind the theorem allows, (b) genericity of its period point for a group whose Lie algebra contains the weight operator, and (c) the passage from the group to a derivation of $\mathbb C$ that kills $2\pi i$. In the Lean library (a) and (b) are among the six inputs of `PolylogVelocityTheorem.assemblyStep`: `PathConjugates` and `FreeLine` for (a), `GeometricGeneric` and `HComparisonTheorem` for (b). The remaining two, `ShortF1` and `Hoffman.Realization`, serve the fields `one` and `mzv`, which this package does not use. Point (c) is Steps 1 to 3 of Section 5.2. The statements of the six inputs were read for Section 5.2. What lies under them was not: the cells and frames that define `ArchGeometric`, the Deligne splitting, the path matrices and the Zariski topology of the library. So the dictionary goes no deeper than the statements quoted in [source-audit.md](source-audit.md), and (a) and (b) have no prose proof anywhere in the release.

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
| Theorem A.1 | `IsWeightTwoVelocityAtI.map_catalan`, `.map_pi_sq`, `.map_pi`, `derivation_I`, `derivation_catalan_series_and_pi_of_velocity` | same | Mathlib |
| Theorem A.2 | `.transcendental_catalan`, `.transcendental_catalan_over_constants`, `.transcendental_catalan_over_algebraicClosure_adjoin_pi`, `transcendental_catalan_of_weightTwoVelocity`, `transcendental_catalan_series_of_velocity`, `transcendental_catalan_series_over_qbar_pi_of_velocity` | same | Mathlib |
| Theorem A.3 | `.irrational_catalan_sub`, `irrational_catalan_series_sub_of_velocity`, `.linearIndependent_one_pi_sq_catalan`, `linearIndependent_one_pi_sq_catalan_series_of_velocity` (the last two with the hypothesis `Irrational (π ^ 2)`) | same | Mathlib |
| Proposition B | `weightTwoVelocity_of_transcendental_over_adjoin_pi`, `weightTwoVelocity_iff_transcendental_over_adjoin_pi`, `velocity_iff_transcendental_catalan_series_over_adjoin_pi` | `CatalanVelocityOAI/Converse.lean` | Mathlib and one OpenAI module that imports Mathlib only |
| Lemma C, for the copy | `PolylogVelocityStatement`, `pathLi_one_eq_li2`, `pathLi_one_unitI`, `isWeightTwoVelocityAtI_of_statement`, `weightTwoVelocity_of_statement`, and the four conclusions `transcendental_catalan_of_statement`, `transcendental_catalan_over_qbar_pi_of_statement`, `irrational_catalan_sub_of_statement`, `linearIndependent_one_pi_sq_catalan_of_statement` | `CatalanVelocityOAI/Statement.lean` | 122 light OpenAI modules |
| Lemma C, copy to original | `statement_of_polylogVelocity`, `statementTheorem_of_polylogVelocityTheorem`, and the same four conclusions with the suffix `_of_polylogVelocityTheorem` | `CatalanVelocityOAI/Velocity.lean` | OpenAI statement cone, 434 modules |
| Section 4.3 | `oai_catalan_series_eq`, `transcendental_catalan_of_dirichletBounds` | `CatalanVelocityOAI/Bounds.lean` | 2 OpenAI statement modules |
| Section 4.3 | `oai_catalan_index_val_eq`, `transcendental_catalan_over_F1_of_dirichletOverOne`, `transcendental_catalan_of_dirichletOverOne` | `CatalanVelocityOAI/Dirichlet.lean` | 51 light OpenAI modules |
| Theorem D | `catalan_transcendental`, `catalan_transcendental_over_qbar_pi`, `catalan_sub_rat_mul_pi_sq_irrational`, `one_pi_sq_catalan_linearIndependent` | `CatalanVelocityOAI/Closed.lean` | OpenAI proof cone, 3,665 modules |

**Conventions.** `catalan` is the real series $\sum_j(-1)^j/(2j+1)^2$, written as in OpenAI's Comparator challenge for the irrationality of $G$. `li2 ξ` is $\sum_{k\ge0}\xi^k/k^2$ with the term $k=0$ equal to $0$, which is the convention of `hasSum_pathLi`. Derivations are `Derivation ℚ ℂ ℂ`.

**Why Lemma C is checked on a copy.** OpenAI's file `Velocity.lean` contains the structure `PolylogVelocity` together with a proof step, so importing it means compiling 434 modules. One of them needs more memory than this session had. Everything the *statement* mentions is defined in light files, and so is `hasSum_pathLi`. `Statement.lean` imports only those (122 modules, 33,056 lines, all inside the proof cone), declares `PolylogVelocityStatement` with the three fields of OpenAI's structure repeated character for character, and proves Lemma C for it. `Velocity.lean` then passes from OpenAI's structure to the copy by the anonymous constructor `⟨h.one, h.mzv, h.formula⟩`, which requires the three projected values to have the expected types. That file and `Closed.lean` were not compiled against OpenAI's modules here. Until they are, the identification of the copy with the original rests on three weaker checks. The texts are identical (`replay.py`). Each identifier in them has a single definition in the 434-module cone of OpenAI's file (`oai_audit.py`). And a dry run compiles both files against stand-ins (`replay.sh dryrun`). The stand-in for OpenAI's `Velocity.lean` keeps its namespace and `open` commands and its lines 81 to 92, taken from the checkout by line number, over five modules of OpenAI's own import cone (121 modules with their imports). The stand-in for `Proofs.CommonPeriodFields` declares `PolylogVelocityTheorem.assembled` as an axiom. The dry run shows that the two files are well formed and that OpenAI's statement text, elaborated in its own namespace, yields the field types of the copy. It is not a replay. The real `Velocity.lean` has 312 more modules in its cone and could elaborate differently if one of them changed the meaning of a name or a notation of the statement, and the axiom says nothing about OpenAI's proof.

**Comparator challenges.** `Challenge/Reduction.lean` states Theorem A with every definition unfolded, in five statements: the two values $D(G)=8G$ and $D(\pi)=0$, transcendence over $\mathbb Q$, transcendence over $\overline{\mathbb Q}(\pi)$, the irrationality of $G-c\pi^2$, and the linear independence of $1,\pi^2,G$. Its solution module is `CatalanVelocity.Main`. `Challenge/Closed.lean` states the four conclusions of Theorem D for the solution module `CatalanVelocityOAI.Closed`. `Challenge/Converse.lean` states Proposition B for the solution module `CatalanVelocityOAI.Converse`. All three use Mathlib vocabulary only and permit the axioms `propext`, `Quot.sound` and `Classical.choice`. None was run.

**Proposition B in Lean.** `Converse.lean` proves both directions. The converse needs a derivation of $\mathbb C$ with a prescribed value at one transcendental element. That step is OpenAI's `FieldDerivation.derivation_of_independent`, from a 254-line file of the pinned library that imports Mathlib only. The file was compiled here, and the axiom report of the equivalence lists the three standard axioms. This is the only place where a statement labelled *proved here* has a Lean check that runs through an OpenAI proof. The prose proof in Section 3 does not: it cites the textbook fact. Theorem A and Lemma C do not use this file.

The final statements of `Closed.lean` are

```lean
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)

theorem catalan_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((Real.pi : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)
```

and their companions `catalan_sub_rat_mul_pi_sq_irrational` for $G-c\pi^2$ and `one_pi_sq_catalan_linearIndependent` for $1,\pi^2,G$, the latter with the hypothesis `Irrational (Real.pi ^ 2)`. They contain no OpenAI definition and none from this package, so reading them requires trust in Mathlib's definitions only. The series is written exactly as in OpenAI's Comparator challenge for the irrationality of $G$.

Which of these files were compiled, with which toolchain, and the axioms reported, is recorded in [replay.md](replay.md). That file separates statement, declaration, kernel build, axiom audit and comparator run, and lists only checks that were performed. In short: the Mathlib-only library, `Statement.lean`, `Bounds.lean`, `Dirichlet.lean` and `Converse.lean` were compiled, their axioms audited, and their whole dependency closure replayed from scratch with the toolchain's `leanchecker`. `Velocity.lean` and `Closed.lean` were compiled against stubs only.

## 7. Scope, limits and what to attack

**Rungs.** No rung is advanced. If `PolylogVelocityTheorem.assembled` is a valid proof of its statement (the hypothesis of Theorem D, which is not established here), the statements reach M5 (hence M0, M3, M4) and M2 for every rational slope $c$, including Litsey's four. M1 is untouched.

For M2 the project already holds author manuscripts that do not need this hypothesis: `DET-20261212.all-slopes` and `DET-20261212.uniform-triples` ([package](../../../determinants/work/DET-proposal-alephnan-20261212-all-slopes/README.md)) and `DET-20261212.laurent-uniform` ([package](../../../determinants/work/DET-proposal-alephnan-20261212-laurent-poles/README.md)), merged on 12 December 2026 and awaiting independent review. They are determinant arguments. Where they cite OpenAI, it is the release of September 2026 and not the one of December. Nothing in this package uses them, and they say nothing about transcendence.

**Strongest inference attacked.** The step most likely to hide an error is the identification of the two sides of Lemma C: a formal statement about `pathLi` could be vacuous if `pathLi` took a junk value at $\xi=\pm i$. The bridge therefore goes through OpenAI's own `hasSum_pathLi`, which ties `pathLi 1 ξ` to the convergent series on the closed unit disc, and the hypothesis $V_2$ of the Mathlib-only part mentions the series directly. The second risk is a silent change of constant: `transcendental_catalan_series_of_velocity` states the whole reduction with every definition unfolded, and Lemma 3 pins $G$ between $8/9$ and $209/225$.

**Consistency tests of (V).** With the identity automorphism, the weight-two formula for $d=1$ is $D(\operatorname{Li}_2(\xi))=4(\operatorname{Li}_2(\xi)-\operatorname{Li}_2(\bar\xi))$ for all roots of unity. It is compatible with the distribution relation $\operatorname{Li}_2(\xi^n)=n\sum_{\zeta^n=1}\operatorname{Li}_2(\zeta\xi)$, because that relation commutes with $\xi\mapsto\bar\xi$, and with the inversion relation, which makes $\operatorname{Li}_2(\xi)+\operatorname{Li}_2(\bar\xi)$ a rational multiple of $\pi^2$ and is sent to $0=D(\pi^2)$. At $\xi=\pm1$ it gives $D(\pi^2)=0$. Both are instances of one fact. Since $\operatorname{Re}\operatorname{Li}_2(\xi)$ is a rational multiple of $\pi^2$ for every root of unity, the formula says exactly that $D(\pi^2)=0$ and $D(\operatorname{Im}\operatorname{Li}_2(\xi))=8\operatorname{Im}\operatorname{Li}_2(\xi)$. So every $\mathbb Q$-linear relation among the $\operatorname{Li}_2(\xi)$ and $\pi^2$ is preserved automatically. These linear tests alone cannot establish the existence of the derivation. A nonzero algebraic linear combination of the imaginary parts that is algebraic over $\overline{\mathbb Q}(\pi)$ would contradict the formula, since applying $D$ would give both zero and eight times that combination. This is only a sufficient obstruction. Nonlinear relations also matter. For example, if two nonzero imaginary parts $x,y$ satisfied $xy=1$, the rule would give $D(xy)=16$ but $D(1)=0$. This example is hypothetical.

**Limits of the author's build.** No independent review of the upstream proof. No Comparator run and no replay in a second kernel implementation. No compilation of `Velocity.lean` or `Closed.lean` against OpenAI's modules (a dry run against stubs passed), and none of the full OpenAI proof cone. No reading of the 909,244 lines of that cone beyond the files named in the audit. The author did not verify the third-party work or outside builds in [source-audit.md](source-audit.md) §7. The later review there checks the scope of Sutherland’s earlier run. Press and expert commentary were not read: only search snippets were seen. The irrationality of $\pi^2$ is an explicit hypothesis of the formal M2 statement.

**First remaining obligation.** An independent kernel replay of `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` at the pinned commit, with an axiom audit of `CatalanVelocity.catalan_transcendental`, by someone other than this package's author. The command is `OPENAI_MATH=/path/to/openai/math sh lean/replay.sh velocity closed`. By outside reports the sources as released need a machine with more than 128 GiB of memory, because of one module of the cone, and the builds on smaller machines used modified modules ([source-audit.md](source-audit.md) §7). Sutherland’s replay of an earlier revision covered a closure containing OpenAI’s file ([source-audit.md](source-audit.md) §7). The two bridge files of this package still need compilation against the real modules at the exact pin. After that, a human-readable proof of points (a) and (b) of Section 5.3.

## 8. Reproduce

```sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
```

The second command is a standard-library check of Lemmas 2 and 3 in exact rational arithmetic, of the statement texts that must agree, and of the recorded hashes of the Lean sources. It runs no Lean. The Lean builds need the pinned toolchain and Mathlib revision, and the bridges need a checkout of openai/math at the pinned commit:

```sh
cd approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity
sh lean/replay.sh reduction challenge
OPENAI_MATH=/path/to/openai/math sh lean/replay.sh bridge dryrun
python -B -I oai_audit.py /path/to/openai/math --check
```

Commands, timings and outputs of the runs made for this package are in [replay.md](replay.md).
