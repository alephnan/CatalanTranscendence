# PER-20261216 · Catalan's constant is transcendental if OpenAI's weight-two polylogarithm velocity holds

**Conditional, no rung advanced.** For $G=\beta(2)=L(2,\chi_{-4})$, a derivation $D$ of $\mathbb C$ with $D(\operatorname{Li}_2(\xi))=4(\operatorname{Li}_2(\xi)-\overline{\operatorname{Li}_2(\xi)})$ at $\xi=\pm i$ forces $D(G)=8G\ne0$, so $G$ is transcendental (target M5). The reduction is **proved here**. The hypothesis follows from an OpenAI declaration (**source statement checked**). The author’s proof replay was incomplete.

**Statement.** Hypothesis $V_2$: such a $D$ exists. Then $D(\pi)=0$, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$, and $G-c\pi^2\notin\mathbb Q$ for every rational $c$ (M2 with Legendre's $\pi^2\notin\mathbb Q$). Conversely $V_2$ follows from transcendence of $G$ over $\mathbb Q(\pi)$, so the reduction removes no difficulty. [Proof](proof.md).

**Predecessors.** No novelty claimed. The bibliography at `d1de315fc0a75cb6862ac40a2e39c02a0685a940` records irrationality (M0) and "no proof of transcendence". Seven preprints and repositories of 12–16 December 2026 (e.g. arXiv:2612.21001) state the transcendence of $G$ from the same OpenAI release ([source audit](source-audit.md) §7, unverified), whose library names the constant (§2). The project's M2 manuscripts (`DET-20261212.all-slopes`, `.laurent-uniform`; unreviewed) are not used.

**Review target.** openai/math at `d8a83e95f2784780115951f4e26343f0de305676` contains the closed declaration `PolylogVelocityTheorem.assembled`. Its formula implies $V_2$ at weight two, $\sigma=\mathrm{id}$, $\xi=\pm i$. A proof of transcendence over $\mathbb Q$ alone would not give the converse.

**Evidence.** Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. [replay.md](replay.md) separates statement, declaration, build, axioms and comparator. The author reports fresh `leanchecker` replay for the Mathlib-only reduction, the converse via one OpenAI lemma, the copied-statement bridge and Dirichlet cross-checks. The axiom logs list `propext`, `Classical.choice`, `Quot.sound`. Only 3,517 of 3,665 upstream modules compiled. `Velocity.lean` ran against a stub structure. `Closed.lean` additionally assumed the velocity theorem as an axiom. No Comparator run. The upstream proof remains unreviewed.

These commands run Python controls only. Lean instructions are in [replay.md](replay.md).

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
~~~

**Challenge.** Checked OpenAI’s `pathLi` at $\pm i$ (their `hasSum_pathLi` gives $-\pi^2/48\pm iG$) and drift of the constant (final statements use Mathlib definitions only; $8/9\le G\le209/225$ proved). Claims: `PER-20261216.velocity-reduction`, `.oai-velocity-statement`, `.catalan-transcendence-conditional` in [knowledge.json](knowledge.json).

**Provenance and handoff.** Assigned by Rafael Guevara to one Claude Code session with subagents; base `d1de315fc0a75cb6862ac40a2e39c02a0685a940`; owner alephnan; scope this directory. Checks: author self-checks, same-family advisory. Requested: scoped incorporation of reduction and source audit; the conditional row stays conditional. Next, independently replay `PolylogVelocityTheorem.assembled` at the pin, build both bridges and audit `CatalanVelocity.catalan_transcendental` against the actual series. [Sutherland’s earlier run](source-audit.md) covered a different revision.
