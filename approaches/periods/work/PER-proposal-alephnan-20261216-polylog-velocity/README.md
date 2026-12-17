# PER-20261216 · Catalan's constant is transcendental if OpenAI's weight-two polylogarithm velocity holds

**Conditional; no rung advanced.** For $G=L(2,\chi_{-4})$, a derivation $D$ of $\mathbb C$ with $D(\operatorname{Li}_2(\xi))=4(\operatorname{Li}_2(\xi)-\overline{\operatorname{Li}_2(\xi)})$ at $\xi=\pm i$ forces $D(G)=8G\ne0$, so $G$ is transcendental (target M5). The reduction is **proved here** and kernel-checked. Its hypothesis is an instance of a declaration in OpenAI's December 2026 Lean library, **source statement checked** only: that library's proof was not replayed.

**Statement and predecessor.** Hypothesis $V_2$: such a $D$ exists. Then $D(\pi)=0$, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$, and $G-c\pi^2\notin\mathbb Q$ for every rational $c$ (M2 with Legendre's $\pi^2\notin\mathbb Q$). Conversely $V_2$ follows from transcendence of $G$ over $\mathbb Q(\pi)$, so the reduction removes no difficulty. [Proof](proof.md). Predecessor: the bibliography's OpenAI entry at `d1de315fc0a75cb6862ac40a2e39c02a0685a940` records irrationality (M0) and "no proof of transcendence".

**Decision changed.** openai/math at `d8a83e95f2784780115951f4e26343f0de305676` contains the closed declaration `PolylogVelocityTheorem.assembled`. Its weight-two case at $\sigma=\mathrm{id}$, $\xi=\pm i$ is $V_2$. "Is $G$ transcendental?" becomes one verification task: an independent kernel replay and axiom audit of that declaration. The steward can decide whether to commission it before further M2–M5 sessions.

**Dependencies and evidence.** Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. [replay.md](replay.md) separates statement, declaration, build, axioms and comparator. Compiled, with axioms `propext`, `Classical.choice`, `Quot.sound`: the Mathlib-only reduction, and the bridge from a verbatim copy of OpenAI's statement. Not compiled: OpenAI's statement file and proof, where one module exceeds this session's 14.3 GB memory limit, hence the closing file. No Comparator run. The OpenAI statement is undocumented in the release notes, outside every Comparator challenge and absent from the manuscripts: [source audit](source-audit.md). Unreviewed input, used only as an explicit hypothesis.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
~~~

**Challenge and limit.** Attacked: vacuity of OpenAI's `pathLi` at $\pm i$ (their `hasSum_pathLi` gives $-\pi^2/48\pm iG$), drift of the constant (final statement uses Mathlib definitions only; $8/9\le G\le209/225$ proved), and consistency of the formula with distribution and inversion relations. Limit: the hypothesis carries the whole problem, and rests on an unpublished claim that would also settle long-open cases of the period conjecture. Claims: `PER-20261216.velocity-reduction`, `.oai-velocity-statement`, `.catalan-transcendence-conditional` in [knowledge.json](knowledge.json).

**Provenance and handoff.** Assigned by Rafael Guevara to one Claude Code session with read-only reader agents; base `d1de315fc0a75cb6862ac40a2e39c02a0685a940`; owner alephnan; scope this directory. Checks are author self-checks and same-family advisory. Requested: scoped incorporation of the reduction and source audit; the conditional row stays conditional. First obligation: independent replay of `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` on a larger machine, with axiom audit of `CatalanVelocity.catalan_transcendental`.
