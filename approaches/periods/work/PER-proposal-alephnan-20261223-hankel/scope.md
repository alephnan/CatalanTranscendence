# Assignment and evidence

## Scope

Rafael Guevara (@alephnan) assigned this independent arithmetic follow-up to #193 and requested PRs for the advances. Provisional owner under Rafael's assignment is OpenAI Codex (GPT-6, effort not exposed). The 23 December 2026 submission session has a 60-minute foreground budget shared across the related submissions, with the final 15 minutes reserved for checks and handoff. No new dependency or toolchain. Only `approaches/periods/work/PER-proposal-alephnan-20261223-hankel/` on `research/PER-proposal-alephnan-20261223-hankel-power-windows` is in scope. Base is canonical main `f205c69000e9ea5cd27875541df472432097297a`. No stable ID is allocated here.

How much Hankel rank can one homogeneous rounded power vector supply at the prescribed cutoff? Here the minors concern integer coordinates of a simultaneous approximation.

**First falsifier and stop rule.** Check whether all adjacent minors can survive on one grid and whether a quadratic recurrence can survive that test. Stop short of any claim about higher order if only the local grid argument works.

**Decision requested.** Scoped incorporation of the transfer, Theorem A conditional on (IM), Theorem B as an alternative, and their finite controls. A subsequent proof can target failure of a common recurrence instead of separate numerical minors. Target M5, actual rung none. No merge, promotion, registry edit or external publication. No claim of novelty.

## Sources and overlap

- [PER-20261212.power-residues](https://github.com/alephnan/CatalanTranscendence/tree/f205c69000e9ea5cd27875541df472432097297a/approaches/periods/work/PER-proposal-alephnan-20261212-power-residues) at `f205c69000e9ea5cd27875541df472432097297a`, #177, is the normalization and closest predecessor. See [its advisory archival review](https://github.com/alephnan/CatalanTranscendence/blob/f205c69000e9ea5cd27875541df472432097297a/docs/reviews/2026-12-12-open-prs.md). We derive the required identities here directly. The unbounded converse in that package is not assumed.
- [PER-20261221.residue-separation](https://github.com/alephnan/CatalanTranscendence/blob/ee006546f6c056e47f5e946e1c2af515b4280f59/approaches/periods/work/PER-proposal-alephnan-20261221-residue-separation/Residues.lean) at `ee006546f6c056e47f5e946e1c2af515b4280f59`, #193, is a prospective consumer. The source statements `Row`, `separation`, `UnboundedRows` and `catalan_of_rows` were read. The 13 finite cases and the author's formal receipt do not supply unbounded rows. This package makes no Lean build, axiom or comparator claim. The open #192 follows a different route and is not an input.
- Kh. Hessami Pilehrood and T. Hessami Pilehrood, [Series acceleration formulas for beta values](https://dmtcs.episciences.org/articles/504/download#page=10), proof of Theorem 3 and Corollary 2, source statement checked. The diagonal normalization is rederived here.
- Sean Litsey, [An Irrationality Measure for Catalan's Constant v7, Theorem 1.1](https://hexagonmath.org/pdf/2610.00187v7#page=2), 8 November 2026. Source statement checked for every integer numerator and every sufficiently large positive denominator without coprimality. The result is an explicit assumption wherever used. No new formal verification.
- In #177 see endpoints (1)–(2), lattice (8), scalar test (22) and the basis generator in `replay.py`. Its finite basis produces the three control inputs. We do not assume any all-index bound on the output of that generator.

The overlap check covered 168 indexed claims and five archived copies on the pinned main, the tracks and review ledger, and the open PRs at intake. The historical partial-sum and triangle Hankel obstructions concern different objects. This work does not use Taylor-matched short lifts, any transcendence result or a polylogarithm argument. The related submissions on rounded vectors, mixed labels and prime ranges are independently readable. None relies on another submission for its proof.

## Checks and challenge

From the repository root, Python 3.12.16 on Linux with assertions enabled and standard library only, compatible with Python 3.10+.

~~~sh
pkg=approaches/periods/work/PER-proposal-alephnan-20261223-hankel
python -B "$pkg/replay.py" | diff -u "$pkg/output.txt" -
basis=$(mktemp)
python -B approaches/periods/work/PER-proposal-alephnan-20261212-power-residues/replay.py --details > "$basis"
python -B "$pkg/replay.py" "$basis" | diff -u "$pkg/output.txt" -
rm -f "$basis"
python -B scripts/verify.py
python -B scripts/knowledge.py check --base f205c69000e9ea5cd27875541df472432097297a --pins
~~~

The [output](output.txt) reproduces 16, 20 and 25 nonzero contiguous minors at $L=n=8,9,10$ respectively. For each $2\le r\le\lfloor n/2\rfloor+1$, test all shifts $0\le s\le n-2r+2$ modulo 157, 197 and 251 respectively. The scalar, both real WZ endpoints and every determinant are checked exactly. The optional provenance comparison was run on the 13-case JSONL from #177. The vectors equal its zero-based rows 1, 7 and 7 up to a single overall sign. The rational margin tests do not assert a limiting result from these examples.

The author ran the package comparison. Git transport required credentials unavailable to the shell. Following NEXT.md, the authenticated connector supplied canonical files and tree metadata. The local sparse snapshot supports the shared unit tests, ENC-0002 replay and changed-package structure check. Its missing unrelated link targets and historical Git objects prevent a complete local verifier and historical pin pass. The PR records the results separately. Hosted Verify runs the two repository commands on the integration revision with full history.

Fresh-context same-family readers challenged the anchor, slope denominator, failed-grid recovery, padded relations, lattice count, resultant costs and stabilization. A fresh reading of the two proof files and the replay found no substantive defect. (IM) is used in Theorem A only. All review here is same-family advisory or author self-checking. A separate reviewer must bind any scientific verdict to the submitted head. Rafael retains admission authority.
