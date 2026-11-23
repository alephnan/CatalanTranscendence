# Which substitutions of the inverse tangent integral can isolate Catalan's constant?

**PER-proposal-alephnan-20261123-dilog-dynamics · Analytic identities and periods · 2026-11-23 UTC**

Let $T(w)=\int_0^w\arctan(t)\,dt/t$ on its initial branch, so $T(1)=G$. A natural strategy is to reduce several $T(R_j)$ to logarithms, fix the integration constant at one point, and then evaluate at a point giving $G$. This contribution determines exactly which pairs of one-parameter algebraic arguments give a functional dependence, and proves an obstruction to extracting $G$ by this two-endpoint strategy.

Writing $D$ for the Bloch–Wigner dilogarithm, a twelve-term functional identity gives the exact specialization

$$
 G=D(i/3)+D(3+6i)+D(2+2i)-D(3+i)-D(2+i).
$$

Each argument lies in $\mathbb Q(i)$. The proof fixes the integration constant at a real parameter and the real-value check independently encloses both sides to 24 decimal places. Inversion gives an explicit convergent rational series plus two logarithm–arctangent products. [Identity, series and remainder](gaussian-identity.md)

## Results for review

| Evidence | Claim |
| --- | --- |
| **Proved here** | For nonconstant meromorphic arguments $R_j$ on a compact connected complex curve, the transcendence degree of the $T(R_j)$ over the field of meromorphic functions and their logarithms is the rank of an explicit integer matrix. Every polynomial relation of germs over that field follows from its affine linear reductions. [Rank proof](proof.md) and [extension to curves](curves.md) |
| **Proved here** | Two such functions $T(R),T(S)$ are algebraically dependent exactly when $S=M\circ R$ for one of eight explicit Möbius maps $M$. Any finite family of distinct affine arguments up to sign yields algebraically independent functions. There is also a rank formula for Möbius arguments sharing a preimage of the four marked points. [Classification and eight maps](proof.md) |
| **Obstructed** | For any finite constant-coefficient logarithmic reduction and any two endpoints whose argument values all belong to $\{0,i,-i,1,-1\}$, subtracting the endpoint values cancels the coefficient of $G$. The continuous Bloch–Wigner version also permits the entire imaginary axis and infinity. This includes algebraic arguments on a common curve. [Signed endpoint count and cubic control](endpoints.md) |
| **Proved here with an exact finite calculation** | Of 1,008 primitive Möbius maps in the specified height-three box, 199 classes remain after the eight pair symmetries. Their rank is 193. One relation among twelve maps has no dependent proper subset and gives the displayed formula for $G$. [Elimination and specialization](gaussian-identity.md) |
| **Finite certificate** | Exact loop actions, all 24 marked Möbius assignments, an elliptic-curve minor of determinant $-4$, and a four-function cubic distribution with rank three check both independence and genuine dependence. [Exact output](certificate.txt) |

These conclusions concern functional identities. The algebraic degree of the **number** $G$ remains open here. The logarithmic coefficient field includes arbitrary complex constants, so the rank theorem alone has no arithmetic specialization implication. The endpoint obstruction uses only $G>0$.

## Assignment, overlap and sources

Rafael Guevara (@alephnan) assigned an unexplored contribution on a dedicated branch. OpenAI Codex derived the proofs, wrote the exact replay and performed the author self-check. Exact model variant and effort were not exposed. The branch is `research/PER-proposal-alephnan-20261123-dilog-dynamics` at base `a59b9c57f13ff8989510f88c367e0181a1ec88d5`. The sole write scope is `approaches/periods/work/PER-proposal-alephnan-20261123-dilog-dynamics/`. The foreground budget was 60 minutes including the final quarter for checking. The first falsifiable test was whether independent orders of logarithms separate different substitutions even when they share branch points. The stopping condition was a classification or an explicitly delimited obstruction with a countercheck on a genuine identity.

The initial main and open-PR check found no assignment on this integral. During the work, PR #22 reserved scalar Mahler iteration after rational pullback. The package here gives the pair classification, the finite-family rank test and the signed endpoint obstruction. PR #23 measures prime denominators in mixed products. Issues #9, #11 and #13 concern determinants, triangle periods and Padé approximants. None is a proof dependency. [Parallel Mahler assignment](https://github.com/alephnan/CatalanTranscendence/pull/22) · [Mixed-product assignment](https://github.com/alephnan/CatalanTranscendence/pull/23) · [Master registry at the base](https://github.com/alephnan/CatalanTranscendence/blob/a59b9c57f13ff8989510f88c367e0181a1ec88d5/approaches/INDEX.md)

| Source and checked scope | Use |
| --- | --- |
| Maximon (2003), §8(a), equations (8.3), (8.5), (8.6). [Author's paper](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=150847) | **Source statement checked.** Real inverse tangent integral, power series and real inversion law for nonzero arguments. We derive the chosen complex germ and verify its normalization at $1$. |
| Zagier, *The Dilogarithm Function* (2007), I §3 and II §§1–2, including Proposition 4 attributed to Wojtkowiak. [Chapter](https://www.maths.dur.ac.uk/users/herbert.gangl/zagier_dilog.pdf) | **Source statement checked.** The Bloch–Wigner function extends continuously to the sphere and vanishes on the real locus. The chapter gives classical exterior-product criteria and treats functional equations for one-variable rational dilogarithm arguments up to constants. We derive the signed count for $D(iR)-D(-iR)$, retaining constant factors in the differential. |
| Stacks Project, Theorem 53.2.6, stable tag 0BY1. [Theorem](https://stacks.math.columbia.edu/tag/0BY1) | **Source statement checked.** Finitely generated one-variable function fields over $\mathbb C$ have nonsingular projective curve models. This justifies the common-curve interpretation for finitely many algebraic functions of one parameter. |
| Brown, *Single-valued hyperlogarithms and unipotent differential equations*, §6. [Author's manuscript](https://www.ihes.fr/~brown/RHpaper5.pdf) | Literature context for monodromy of iterated integrals. The translation and independence argument needed here is derived directly. |

The registry result PER-0001 at the base identifies a triangle period generating $\mathbb Q(G)$. This package uses the defining series for $G$ directly. The analytic claims require no project theorem. As a finite comparison only, ENC-0001 at the stated base provides the strict rational interval for offset zero and 96 terms, using its positive moment remainder. Its registry label is **proved here** and its baseline predates this package. [ENC-0001 at the exact revision](https://github.com/alephnan/CatalanTranscendence/blob/a59b9c57f13ff8989510f88c367e0181a1ec88d5/approaches/enclosures/README.md) The mathematical contribution claimed here is specific to the project. The literature comparison is bounded to the sources listed above.

## Exact replay and adversarial checks

From the project root with Python 3.10 or later, run

```sh
python -B approaches/periods/work/PER-proposal-alephnan-20261123-dilog-dynamics/replay.py
python -B scripts/verify.py
```

The first command recomputes and compares the full saved output, using Python's standard library. Passing `--print` emits a newly computed candidate for comparison. The author ran both commands on Windows with Python 3.12.2 and Git 2.46.0.windows.1. The baseline passed all 16 tests and matched ENC-0002 through height 10 (3,617 certified quadratics). These checks provide finite reproducibility evidence. The universal assertions have prose proofs and await independent review.

[The exact rank routine](rational_rank.py) accepts a list of rational maps $h=N/D$ with integer polynomial coefficient lists in ascending powers. Its integral arguments are $i h(u)$ in a common variable $u$. For each map it evaluates the coefficients of $d\log h$ and $d\log((1-h)/(1+h))$,

$$
 \frac{N'D-ND'}{ND},\qquad \frac{-2(N'D-ND')}{D^2-N^2}.
$$

Their finite residues recover the divisors, since the row at infinity is determined by the finite rows. Let $L=\prod ND(D-N)(D+N)$ over the input list and $m=\deg L$. After multiplication by $L$, each displayed rational function is a polynomial of degree $<m$ because logarithmic derivatives of rational functions vanish at infinity in this coordinate. Evaluation at $m$ distinct nonpoles is injective by interpolation. The induced map on the exterior square is injective too. Consequently `rank(symbol_columns(maps))` computes the exact divisor rank without factoring any polynomial. The replay tests this calculation against direct divisors, including an unreduced presentation and two maps sharing zeros and poles. [Replay source](replay.py)

The elliptic check uses local expansions at four rational points on $6y^2=x^3-x$. The cubic check obtains the same identity by roots-of-unity filtering and verifies coefficients through degree 360. No search for integer polynomials at $G$, formal kernel build or independent review is claimed.

## Integration and next obligation

The proposed registry entry records the eight-map classification, the signed endpoint obstruction and the five-value identity for $G$. Credit Rafael Guevara for the research assignment and OpenAI Codex for derivation, implementation and author checks. Requested admission is scoped mathematical review for validated incorporation. The steward assigns the stable ID and records the full reviewed commit and decision. All proposed evidence is confined to this directory.

The first arithmetic obligation is an independently evaluated value outside the endpoint set. The cubic identity yields $T(\omega)+T(\bar\omega)=-4G/3$ at a primitive cube root $\omega$. An arithmetic theorem for that sum with controlled constants could transfer to $G$. The five-value formula gives a more explicit target. Its rational series has two elementary correction terms, so a rational approximation argument must control those terms together with the reduced denominator and the tail. [Two corrections and tail bound](gaussian-identity.md) · [Endpoint conditions](endpoints.md)
