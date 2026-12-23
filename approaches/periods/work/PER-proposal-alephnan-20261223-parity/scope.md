# Assignment and evidence

## Scope

Rafael Guevara (@alephnan) assigned this independent arithmetic follow-up to #193 and requested PRs for the advances. Provisional owner under Rafael's assignment is OpenAI Codex (GPT-6, effort not exposed). The 23 December 2026 submission session has a 60-minute foreground budget shared across the related submissions, with the final 15 minutes reserved for checks and handoff. No new dependency or toolchain. Only `approaches/periods/work/PER-proposal-alephnan-20261223-parity/` on `research/PER-proposal-alephnan-20261223-parity-mixed-labels` is in scope. Base is canonical main `f205c69000e9ea5cd27875541df472432097297a`. No stable ID is allocated here.

Can short pairs mix labels at unbounded indices, and what would persistent failure imply at this specific cutoff?

**First falsifier and stop rule.** Check if four patterns already imply mixed labels. The endpoint subspace disproves this inference. Stop at a fixed recurrence if the comparison cannot exclude it.

**Decision requested.** Scoped incorporation of the short-pair criterion, the two dichotomies, the (IM) lower bound and their finite witnesses. The next target is to prove unbounded chain pattern counts from the true rounded digits. Target M5, actual rung none. No merge, promotion, registry edit or external publication. No claim of novelty.

## Sources and overlap

- [PER-20261212.power-residues](https://github.com/alephnan/CatalanTranscendence/tree/f205c69000e9ea5cd27875541df472432097297a/approaches/periods/work/PER-proposal-alephnan-20261212-power-residues) at `f205c69000e9ea5cd27875541df472432097297a`, #177, is the normalization and closest predecessor. See [its advisory archival review](https://github.com/alephnan/CatalanTranscendence/blob/f205c69000e9ea5cd27875541df472432097297a/docs/reviews/2026-12-12-open-prs.md). We derive the required identities here directly. The unbounded converse in that package is not assumed.
- [PER-20261221.residue-separation](https://github.com/alephnan/CatalanTranscendence/blob/ee006546f6c056e47f5e946e1c2af515b4280f59/approaches/periods/work/PER-proposal-alephnan-20261221-residue-separation/Residues.lean) at `ee006546f6c056e47f5e946e1c2af515b4280f59`, #193, is a prospective consumer. The source statements `Row`, `separation`, `UnboundedRows` and `catalan_of_rows` were read. The 13 finite cases and the author's formal receipt do not supply unbounded rows. This package makes no Lean build, axiom or comparator claim. The open #192 follows a different route and is not an input.
- Kh. Hessami Pilehrood and T. Hessami Pilehrood, [Series acceleration formulas for beta values](https://dmtcs.episciences.org/articles/504/download#page=10), proof of Theorem 3 and Corollary 2, source statement checked. The diagonal normalization is rederived here.
- Sean Litsey, [An Irrationality Measure for Catalan's Constant v7, Theorem 1.1](https://hexagonmath.org/pdf/2610.00187v7#page=2), 8 November 2026. Source statement checked for every integer numerator and every sufficiently large positive denominator without coprimality. The result is an explicit assumption wherever used. No new formal verification.
- See #177, `parity.md` (17) for counts over a union of cutoffs, `lattice.md` (8) for the scalar cap, and `proof.md` §3 for the factor-dependent comparison. The two-window transition here retains the constants at a gap of two.

The overlap check covered 168 indexed claims and five archived copies on the pinned main, the tracks and review ledger, and the open PRs at intake. The historical partial-sum and triangle Hankel obstructions concern different objects. This work does not use Taylor-matched short lifts, any transcendence result or a polylogarithm argument. The related submissions on rounded vectors, mixed labels and prime ranges are independently readable. None relies on another submission for its proof.

## Checks and challenge

From the repository root, Python 3.12.16 on Linux with assertions enabled and standard library only, compatible with Python 3.10+.

~~~sh
pkg=approaches/periods/work/PER-proposal-alephnan-20261223-parity
python -B "$pkg/replay.py" | diff -u "$pkg/output.txt" -
python -B scripts/verify.py
python -B scripts/knowledge.py check --base f205c69000e9ea5cd27875541df472432097297a --pins
~~~

The three scalars are the complete inputs beyond the recurrence. Discovery used numerical basis reduction and binary elimination. [Replay](replay.py) reconstructs the chains by exact division, splits their digits, computes the two cyclic keys separately and checks every eligible label, determinant rank, both scalar bounds and the adjacent errors at both ends of the WZ enclosure. A separate path along the boundary and direct expansion of the labels give the same odd positions. Binary polynomial divisibility is tested through $k=10$. The [output](output.txt) gives odd positions $2,4$ at $n=8$, $1,3,8$ at $17$, and $2,4,17$ at $34$, with respective determinant orders $5,9,18$ and maximum mixed indices $2,3,4$. No discovery or numerical reduction is needed to verify the inputs.

The author ran the package comparison. Git transport required credentials unavailable to the shell. Following NEXT.md, the authenticated connector supplied canonical files and tree metadata. The local sparse snapshot supports the shared unit tests, ENC-0002 replay and changed-package structure check. Its missing unrelated link targets and historical Git objects prevent a complete local verifier and historical pin pass. The PR records the results separately. Hosted Verify runs the two repository commands on the integration revision with full history.

Fresh-context same-family review checked the cube estimate, first appearance, gap of two, the longer-window cost and binary realization. The review found no substantive issue and suggested making the rank rounding inequality explicit. That inequality is included. All review here is same-family advisory or author self-checking. A separate reviewer must bind any scientific verdict to the submitted head. Rafael retains admission authority.
