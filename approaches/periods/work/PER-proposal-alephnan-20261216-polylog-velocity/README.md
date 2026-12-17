# PER-20261216 · Catalan's constant is transcendental if OpenAI's weight-two polylogarithm velocity holds

**Conditional; no rung advanced.** For $G=L(2,\chi_{-4})$, a derivation $D$ of $\mathbb C$ with $D(\operatorname{Li}_2(\xi))=4(\operatorname{Li}_2(\xi)-\overline{\operatorname{Li}_2(\xi)})$ at $\xi=\pm i$ forces $D(G)=8G\ne0$, so $G$ is transcendental (target M5). The reduction is **proved here** and kernel-checked. Its hypothesis is an instance of a declaration in OpenAI's December 2026 Lean library, **source statement checked** only: that library's proof was not fully replayed.

**Statement.** Hypothesis $V_2$: such a $D$ exists. Then $D(\pi)=0$, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$, and $G-c\pi^2\notin\mathbb Q$ for every rational $c$ (M2 with Legendre's $\pi^2\notin\mathbb Q$). Conversely $V_2$ follows from transcendence of $G$ over $\mathbb Q(\pi)$, so the reduction removes no difficulty. [Proof](proof.md).

**Predecessors; no novelty claimed.** The bibliography at `d1de315fc0a75cb6862ac40a2e39c02a0685a940` records irrationality (M0) and "no proof of transcendence". Seven preprints and repositories of 12–16 December 2026 (e.g. arXiv:2612.21001) state the transcendence of $G$ from the same OpenAI release ([source audit](source-audit.md) §7, unverified), whose library names the constant (§2). The project's M2 manuscripts (`DET-20261212.all-slopes`, `.laurent-uniform`; unreviewed) are not used.

**Decision changed.** openai/math at `d8a83e95f2784780115951f4e26343f0de305676` contains the closed declaration `PolylogVelocityTheorem.assembled`. Its weight-two case at $\sigma=\mathrm{id}$, $\xi=\pm i$ is $V_2$. "Is $G$ transcendental?" becomes one verification task: an independent kernel replay and axiom audit of that declaration.

**Evidence.** Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. [replay.md](replay.md) separates statement, declaration, build, axioms and comparator. Compiled and replayed from scratch with `leanchecker`, axioms `propext`, `Classical.choice`, `Quot.sound`: the Mathlib-only reduction, its converse, the bridge from a copy of OpenAI's statement, and cross-checks against OpenAI's Dirichlet statements. Not compiled: OpenAI's proof (3,517 of 3,665 modules compiled; seven exceeded this session's 14.3 GB), hence the closing file (stub dry run only). No Comparator run. The OpenAI statement is undocumented in the release, unreviewed, and used only as an explicit hypothesis.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
~~~

**Challenge and limit.** Attacked: vacuity of OpenAI's `pathLi` at $\pm i$ (their `hasSum_pathLi` gives $-\pi^2/48\pm iG$) and drift of the constant (final statements use Mathlib definitions only; $8/9\le G\le209/225$ proved). Limit: the hypothesis carries the whole problem. Claims: `PER-20261216.velocity-reduction`, `.oai-velocity-statement`, `.catalan-transcendence-conditional` in [knowledge.json](knowledge.json).

**Provenance and handoff.** Assigned by Rafael Guevara to one Claude Code session with subagents; base `d1de315fc0a75cb6862ac40a2e39c02a0685a940`; owner alephnan; scope this directory. Checks: author self-checks, same-family advisory. Requested: scoped incorporation of reduction and source audit; the conditional row stays conditional. First obligation: independent replay of `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` (over 128 GiB, by outside reports), with axiom audit of `CatalanVelocity.catalan_transcendental`.
