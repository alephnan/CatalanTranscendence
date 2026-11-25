# The cyclotomic realization and global Galois action of the Catalan motive

**Result ID** PER-proposal-alephnan-20261125-period-descent, periods track, 2026-11-25. Rafael Guevara directed this OpenAI Codex research assignment. The runtime model variant and reasoning-effort setting were not exposed. The branch starts at canonical main `5bdc0efbb852d3d81a47e25972f5e19c8a44a577`. The contribution owns only this directory.

The Catalan motive $C$ of Eskandari, Murty and Nemoto has the actual constant $G=L(2,\chi_{-4})$ as one entry of its complex period matrix. Over $K=\mathbb Q(i)$ we identify that framed geometric motive with an extension cut out of the dilogarithm at $i$. This gives an unconditional arithmetic description in every $\ell$-adic realization. The numerical transcendence of $G$ remains open.

| Claim and evidence | Precise content |
|---|---|
| **Proved here**, formal period identity | An explicit change of relative chains over $\mathbb Q$ takes the EMN triangle to the square with integrand $1/(1+a^2b^2)$. Over $K$ its formal period satisfies $i\mathfrak g=D(i)-\mathfrak L^2/192$, with Betti coefficients in $\mathbb Q$ and $\operatorname{per}(\mathfrak L)=2\pi i$. [Geometric proof](research.md) |
| **Proved here**, motivic identification | The minimal object of the square coefficient identifies $C_K$ with the Nori realization of an explicit mixed Tate extension. Its Tate twist gives a nonzero element of $K_3(K)^{(2)}_{\mathbb Q}$, a one-dimensional space. It also determines $F^2C_{\rm dR}=\mathbb Q\,\omega_0$ in the EMN coordinates. [Geometric proof, §§2–3](research.md) |
| **Proved here**, arithmetic monodromy | For every prime $\ell$, the global Galois image on $C$ over $K$, and on restriction to any finite extension of $K$, is Zariski-dense in the full two-dimensional affine group. At every sufficiently large level $m$, the relative density of nonidentity unipotent Frobenius modulo $\ell^m$ among prime ideals splitting in $K(\mu_{\ell^m})$ is $1-\ell^{r-m}$, with $r$ determined by the coefficient lattice. [Étale proof, §§1–2](monodromy.md) |
| **Open**, numerical implication | The only possible nonzero de Rham–Betti retraction with rational Betti coefficients has row $(1,0)$ after normalization. For every $\ell$ this row has infinite étale orbit. Proving that a de Rham–Betti retraction of this motive would have finite orbit at even one prime would exclude every finite algebraic degree for $G$. [One-prime criterion](monodromy.md) |

## Claim review

**Bounded question.** Can the comparison obstruction from PR #32 be tested against the global Galois action of the specific EMN motive? The geometric identification makes the global mixed Tate realization map available for precisely that object. It also fixes all three normalizations of the top entry, namely $G$, $2iG$ on the signed pair of dilogarithms and $iG$ on the single corrected dilogarithm. The package excludes no new numerical degree and assumes no numerical period conjecture.

**Dependencies and overlap.** The starting point is EMN v3, Definition 6.2 and (6.3). Their mixed Tate statement over $K$ is made in the Nori or mixed-realization framework. The lift here uses a concrete object of the triangulated mixed Tate category and formal period functoriality. DF already construct the square polylogarithm geometrically. Our assertion identifies its corrected square coefficient with the triangle coefficient, determines the minimal object and applies the arithmetic realization theorem to this particular motive. PR #32 gives the de Rham–Betti row calculation and the two-dimensional *motivic* group, at head `c5bc370a7bc325f9f33b93c5df1e4fa1cdad0fa0`. PR #35 at `44871a941a3fe4b8ee085bd5da897688ab92f60b` concerns a parameter jet of a Legendre family. Its specialization theorem is not an input. The two papers and project submissions were compared for scope. No priority claim is made. [EMN v3](https://arxiv.org/html/2510.20648v3) · [DF, published 2025](https://epiga.episciences.org/15277) · [PR #32](https://github.com/alephnan/CatalanTranscendence/pull/32) · [PR #35](https://github.com/alephnan/CatalanTranscendence/pull/35)

**Source statements checked.** The geometric proof identifies the hypotheses of DF (1.7), Proposition 3.8 and Lemma 3.10, Brown's minimal-object Lemma 2.4, the Nori realization of relative motives, and Deligne–Goncharov's identification of degree-one extensions with motivic cohomology. The arithmetic proof uses Voevodsky's finite-coefficient comparison in bidegree $(1,2)$ over a characteristic-zero field and Mazza–Voevodsky–Weibel's identification of the étale coefficient complex. It gives the localization argument from the ring of integers to the field, the inverse-limit argument including $\ell=2$, and the separate passage to every finite extension. Each proof links its sources. Verification is an author check of statements and deductions. Independent review and maintainer admission remain pending.

**Finite certificate and adversarial cases.** The replay tests the change of variables and both corner charts on rational grids, including the exceptional edge. It checks the sign of the pure Tate correction independently using rational bounds from the cube and Machin's formula. It also tests the group count after a nonintegral change of splitting in four explicit finite-quotient models. In one early-level example the kernel contains nine translations although the eventual count at that level would be one. This demonstrates the purpose of “sufficiently large”. The examples supply no empirical information about the actual lattice index $r$. [Exact output](output.txt) · [Replay](replay.py)

For the independent triangular bounds in the replay, the $n$th moment of $x^2+y^2$ is
$$
 M_n=\sum_{j=0}^n \binom nj\frac{(2j)!(2n-2j)!}{(2n+2)!}
 =\frac1{n+1}\int_0^1\frac{(1-2t/(1+t)^2)^n}{(1+t)^2}\,dt.
$$
The moment identity follows first from the simplex monomial integral and then from $y=xt$. Since $2t/(1+t)^2\ge t/2$ for $0\le t\le1$, $M_n\le2/(n+1)^2$. The positive remainder from $n=N$ is less than $2/N$. The two square integrations use $u=(ab)^2$ and $u=ab$. Expanding $1/(1+u)$ in powers of $(1-u)/2$ through $N-1$ gives a positive remainder bounded by $2^{-N}$, and each moment is rational. With $N=96$ this encloses $G$ and $-4\operatorname{Re}\operatorname{Li}_2(i)$ respectively. No polynomial search, degree cutoff or height parameter enters these checks.

Run from the repository root with Python 3.10 or later. Author verification used CPython 3.12.14 and Git 2.56.1.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261125-period-descent/replay.py
~~~

**Integration and credit.** Proposed registry entry “Cyclotomic identification of the EMN Catalan motive and full global affine étale monodromy at every prime”. Credit EMN for the original triangle and its motive, DF for the cube polylogarithm, the PR #32 contributors for the one-row reduction, and Rafael Guevara for directing the investigation. The requested disposition is scoped mathematical review. The coordinator owns the PR and integration record. The proposal changes no shared code and has no dependent submissions.

**First open obligation.** For the specific rational Betti row $(1,0)$ of $C$, derive a finite Galois orbit at one prime from the hypothesis that its de Rham row has algebraic coordinates, or establish algebraicity of that de Rham row by another method. The first would prove transcendence and the second would prove algebraicity. Global nonsplitting already supplies the opposing conclusion about the orbit in the first alternative.
