# Assignment and evidence

## Scope

Rafael Guevara (@alephnan) assigned this independent arithmetic follow-up to #193 and requested PRs for the advances. Provisional owner under Rafael's assignment is OpenAI Codex (GPT-6, effort not exposed). The 23 December 2026 submission session has a 60-minute foreground budget shared across the related submissions, with the final 15 minutes reserved for checks and handoff. No new dependency or toolchain. Only `approaches/enclosures/work/ENC-proposal-alephnan-20261223-wz/` on `research/ENC-proposal-alephnan-20261223-wz-prime-bands` is in scope. Base is canonical main `f205c69000e9ea5cd27875541df472432097297a`. No stable ID is allocated here.

Which prime powers survive reduction at the diagonal endpoint, and can the protected residues force mixed binary labels?

**First falsifier and stop rule.** Test the entering primes and ask whether a quadratic limit can retain the protected ranges. Stop the inference to mixed pairs if it can. Separate using the original coarse rational from requiring self-consistency at the altered coarse endpoint.

**Decision requested.** Scoped incorporation of the block and first-strip formulas, the exceptional-count theorem and the counterexample. A subsequent proof can concentrate on variable residues or the self-consistent recurrence. Target M5, actual rung none. No merge, promotion, registry edit or external publication. No claim of novelty.

## Sources and overlap

- [PER-20261212.power-residues](https://github.com/alephnan/CatalanTranscendence/tree/f205c69000e9ea5cd27875541df472432097297a/approaches/periods/work/PER-proposal-alephnan-20261212-power-residues) at `f205c69000e9ea5cd27875541df472432097297a`, #177, is the normalization and closest predecessor. See [its advisory archival review](https://github.com/alephnan/CatalanTranscendence/blob/f205c69000e9ea5cd27875541df472432097297a/docs/reviews/2026-12-12-open-prs.md). We derive the required identities here directly. The unbounded converse in that package is not assumed.
- [PER-20261221.residue-separation](https://github.com/alephnan/CatalanTranscendence/blob/ee006546f6c056e47f5e946e1c2af515b4280f59/approaches/periods/work/PER-proposal-alephnan-20261221-residue-separation/Residues.lean) at `ee006546f6c056e47f5e946e1c2af515b4280f59`, #193, is a prospective consumer. The source statements `Row`, `separation`, `UnboundedRows` and `catalan_of_rows` were read. The 13 finite cases and the author's formal receipt do not supply unbounded rows. This package makes no Lean build, axiom or comparator claim. The open #192 follows a different route and is not an input.
- Kh. Hessami Pilehrood and T. Hessami Pilehrood, [Series acceleration formulas for beta values](https://dmtcs.episciences.org/articles/504/download#page=10), proof of Theorem 3 and Corollary 2, source statement checked. The diagonal normalization is rederived here.
- #177, `endpoints.md` (4)–(7) counts prefix step valuations. [ENC-proposal-alephnan-20261211-wz-exceptional-indices](https://github.com/alephnan/CatalanTranscendence/blob/f205c69000e9ea5cd27875541df472432097297a/approaches/enclosures/work/ENC-proposal-alephnan-20261211-wz-exceptional-indices/arithmetic.md) at `f205c69000e9ea5cd27875541df472432097297a`, #118, §1 uses a related dyadic comparison on the 5/7 ray. Its conditional spacing result for a product of denominators is comparison only. No unreviewed prime-square input is assumed here.
- We use the classical prime number theorem in Chebyshev form and Bertrand's postulate. See [Forster, §11, Corollaries 11.6 and 11.11 and Theorem 11.13](https://www.math.lmu.de/~forster/v/ann/annth_11.pdf) for the equivalences and Bertrand statement.

The overlap check covered 168 indexed claims and five archived copies on the pinned main, the tracks and review ledger, and the open PRs at intake. The historical partial-sum and triangle Hankel obstructions concern different objects. This work does not use Taylor-matched short lifts, any transcendence result or a polylogarithm argument. The related submissions on rounded vectors, mixed labels and prime ranges are independently readable. None relies on another submission for its proof.

## Checks and challenge

From the repository root, Python 3.12.16 on Linux with assertions enabled and standard library only, compatible with Python 3.10+.

~~~sh
pkg=approaches/enclosures/work/ENC-proposal-alephnan-20261223-wz
python -B "$pkg/replay.py" | diff -u "$pkg/output.txt" -
python -B scripts/verify.py
python -B scripts/knowledge.py check --base f205c69000e9ea5cd27875541df472432097297a --pins
~~~

The [output](output.txt) checks 478 block congruences, 50,513 prime exponent controls, 8,907 first-range residues, 17,120 unit ratios and 16,482 second-range residues for the explicitly looped indices through $N=2312$, $5\le p\le191$. The first-strip and plateau loops use primes from 5 to 199 and the indicated tests at 1601 and 1607. Rational bounds certify the correction examples, including the first eight choices after $J=2400$. The displayed rates use floating point for presentation only. The existence proof does not extrapolate from these data.

The author ran the package comparison. Git transport required credentials unavailable to the shell. Following NEXT.md, the authenticated connector supplied canonical files and tree metadata. The local sparse snapshot supports the shared unit tests, ENC-0002 replay and changed-package structure check. Its missing unrelated link targets and historical Git objects prevent a complete local verifier and historical pin pass. The PR records the results separately. Hosted Verify runs the two repository commands on the integration revision with full history.

Fresh-context same-family readers checked the block computation, endpoints, close-index height bound, counting argument and quadratic constructions. A reader flagged the modulus at the central index and the sign of the initial scalar for explicit wording. Those have been clarified. The rigidity proof uses five primes because their product outgrows the fourth-degree estimate. All review here is same-family advisory or author self-checking. A separate reviewer must bind any scientific verdict to the submitted head. Rafael retains admission authority.
