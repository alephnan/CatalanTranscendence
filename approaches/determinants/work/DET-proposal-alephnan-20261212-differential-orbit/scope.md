# One differential orbit of the Catalan kernel

## Assignment and decision

Rafael Guevara assigned parallel best-effort research on the transcendence of Catalan's constant. OpenAI Codex (GPT-6, effort not exposed), one writer in DET-proposal-alephnan-20261212-differential-orbit, determinants track. Fresh checkout of canonical main at 71afe5f6e59bfc298159a2cc0facf61cd9622521, UTC 12 December 2026. The lead coordinates submission. Rafael decides incorporation. The [priority review submission](https://github.com/alephnan/CatalanTranscendence/pull/123) at bdb0e107b6040a39d6309b5e95d8e3ec7dfb28a2 addresses the five source proofs. This assignment makes no new independent review.

The question supporting M3 was whether one short pair in either mixed-moment lattice can supply a linear number of jointly independent coordinates by differential operators of order and degree only $O(\sqrt N)$. The first possible failures were loss of rational contact under the adjoint and exceptional reductions of operator combinations modulo the index prime. Another concern was paying for the row constraints without losing the entire volume margin.

We checked open proposals #138, #143, #144 and #146–151 by family and assertion. The first three concern irrationality exponents, #146 flat transport, #147, #149 and #151 complementary approaches to quadratic exclusion, and #148 and #150 other determinant families. No priority or literature novelty is claimed.

## Closest predecessors and reuse

All repository inputs below are unreviewed for this application. They are cited for provenance. The required proofs and finite certificates are included here, with no assumption of an unreviewed conclusion.

* [DET-20261212.shifts-matching][shift], Theorem 1 and (S3)–(S5), and DET-20261212.shifts-joint-cost, at 13ae1b61a474d070f05f02c0ae4c8377368e9f2a (#149). Theorem 1 proves a prime-index shift statement, and a separate application uses a hypothesis on prescribed columns. We reproduce its simultaneous splitting, including the three determinant witnesses, in [prime.md](prime.md). [The replay](replay.py) adapts the seed and digit code to the new rate controls. [The new rank argument](rank.md) uses the spectrum on two different lattices in the local field. A common multiple of formal differential operators works with either orientation, including the transpose. No irreducibility assumption is imposed on a large determinant.
* [DET-20261212.dual-kernel][dual], theorem and §§2–5, and DET-20261212.mixed-borders at caac4ed7867edf26f0407ce74e529fd7b5f8e1aa (#151). Those estimates produce independent sets in both lattices at all large indices. The present proof instead uses a single generator on each side at prime indices and proves joint independence of three tests per operator. We extend the real and arithmetic bounds to $o(N)$ deleted rows. The analytic transfer uses both types of polynomial evaluation and allows coincidences across types. The weighted row volume now works after restricting the row parameters.
* The three files [surface.md](surface.md), [surface.py](surface.py) and [trial.txt](trial.txt) agree byte for byte with #151 at that revision. They give the trial argument and certificate. The earlier version of [energy.md](energy.md) also agreed at that revision. [analytic.md](analytic.md), [matrix_check.py](matrix_check.py) and [arithmetic.md](arithmetic.md) adapt the corresponding files of #151. That work had two Codex contributors including this writer. Earlier ingredients are the joint gcd calculation in [#147, DET-20261212.companion-minors, (A1)][kernel] at 2f58bf74326546b7a1613616328ebd399a87bd6f and the local determinant and energy method in [#144, DET-20261212.jet-energy][energy] at 1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580. The external mixed-moment sources and design are identified in [the arithmetic proof](arithmetic.md).
* **Source statement checked.** [Lenstra, §§2–3 Theorem 3.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3) gives the Chebotarev density used in [the simultaneous prime argument](prime.md) on a finite Galois extension, with the Frobenius cycles giving the factor degrees. [Sutherland, slide 3](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3) gives the prime number theorem for the log-weighted sum in [the primitive cost](arithmetic.md).

The [local metric estimates](energy.md) in §§3–4 now include the
several-frame comparison (E11a), the integrated trace (E11b) and
the block and core errors (E13a)–(E13b) from the expanded #144
at `e4036d1edd2b5cf176649fa981e08198efa2901e`. The local proof
here uses no ordinary evaluation until the Taylor layers are
complete. Thus $rK-mrh$ remains the dimension used in the mass
calculation. The ordinary evaluations retain the separate cost
in (E3). The new source is unreviewed for this application.

No analytic inequality from #151 is imposed as an additional hypothesis. Its all-index selection theorem is a comparison. The rank argument and simultaneous short products here use the stated prime subsequence, and nonvanishing on those selected orbits remains open.

## Self-checks and first missing step

Use the [four commands](README.md) in the package directory. The [rate output](output.txt) gives the three witnesses, eleven digit examples with 223626 triples and three controls for the rank and height charges. The leading inequalities and trial calculation use rational bounds. The displayed decimal margins use floating point and omit lower-order costs. The [operator output](operator_output.txt) gives both restricted-space checks at $N=1$ through $m=1,2,4$, within $m<g$ in (O2). These examples are outside the prime rank theorem. The [normalization output](matrix_output.txt) records 15 modular comparisons of (M8), including two singular examples and complete borders. The surface checker prints

```text
Trial vertices, cells, flags 6009 5888 15
Energy times 1e8, rounded up 1302362283
Terminal terms times 1e8, rounded up -1522695097
Total times 1e8, rounded up -220332814
```

for the vertex, cell and flag counts and upper bounds in units of $10^{-8}$. The decisive strict comparison is against $-2.203328$. All four replays passed on Linux using Python 3.14.7. The shared verifier and changed-package claim check with pins also passed on the local checkout. No formal proof build was attempted. Self-checks and the lead's same-family cross-checks are advisory.

The result supports a test of a proposed quadratic at unbounded prime indices. It leaves **open** the nonvanishing of one further pairing on short orbits obeying the trace constraints. In particular, rank on the full opposite space does not imply nonvanishing on a given small subset.

[shift]: https://github.com/alephnan/CatalanTranscendence/blob/13ae1b61a474d070f05f02c0ae4c8377368e9f2a/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/proof.md
[dual]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/proof.md
[kernel]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/arithmetic.md
[energy]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/energy.md
