# Review and improve the Lean proof

[Find a file](lean/README.md) · [Read the mathematics](docs/fixed-loop.md) · [Check the proof](verification/README.md) · [Review template](templates/pr-review.md)

## Catalan's constant in Lean

The [core theorem](lean/FixedLoop/Core.lean) proves transcendence over $\overline{\mathbb Q}(\pi)$. The [joint theorem](lean/CatalanTranscendence.lean) addresses algebraic independence. The [one-variable results](lean/Approximation/OneVariable.lean) include the irrationality exponent and polynomial minima at $G$. The [two-variable result](lean/Approximation.lean) bounds polynomial values at $(\pi,G)$. The earlier research-status table in [AGENTS.md](AGENTS.md) predates these results. Its workflow and Rafael’s assignments still apply.

## Choose a contribution

1. **Review one step independently.** Compare its quantifiers with the [isolated statements](verification/Specification.lean). Check the sign of the length-two integral, the right action on the matrix, the odd displacement or the passage to the coefficient field. For a Mathlib-only review, check the [integer estimate for π](docs/lindemann.md). Record the tested commit, commands, scope and reviewer independence.
2. **Reduce an external dependency.** The matrix argument needs [one dyadic orbit](lean/FixedLoop/Dyadic.lean). Use the [reference report](verification/README.md#trace-a-single-theorem) to see where the proof calls OpenAI’s results. Begin with [Readiness](lean/FixedLoop/Readiness.lean) or [Rigidity](lean/FixedLoop/Rigidity.lean). Pick a specific imported lemma. Identify the hypotheses used by the Catalan specialization and try proving just that statement with fewer inputs. [Trace its declarations](verification/README.md#trace-a-single-theorem) before and after the edit, then check the full [replay](verification/README.md#read-the-results).
3. **Improve the estimates.** The [approximation proof](docs/approximation.md) gives eventual bounds for fixed degree and error exponent. It supplies no computable starting height. An effective bound should state its dependence on the degree, shift and error, and identify where effectivity enters the argument.

Keep individual changes small enough to check separately. Run the affected Lake target and the downstream statement checks. Keep the independent specifications fixed when simplifying a proof. A stronger statement should be introduced separately with its own review evidence.

## Start from the fetched revision

From the repository root, check that `git remote get-url origin` names `alephnan/CatalanTranscendence`. The Git Bash/POSIX shell example opens a sibling worktree for an individual proof review. Choose an unused branch and directory for your assignment. The two `rev-parse` outputs should match. Record that SHA as the base. In PowerShell, omit the trailing `&&` and run each command only after the preceding command succeeds.

```sh
git fetch origin main &&
git rev-parse --verify FETCH_HEAD &&
git worktree add -b review/fixed-coordinate ../catalan-proof-review FETCH_HEAD &&
cd ../catalan-proof-review &&
git rev-parse --verify HEAD &&
git grep -n -F transcendental_of_fixed_coordinate -- lean/
```

Read the proof and [verification record](verification/receipt.md) in that checkout. Where the claim index is available, `python -B scripts/knowledge.py show PER-20261225.fixed-loop` also gives its recorded dependencies and open obligation. Compare archived and open work on the same object, degree, hypotheses and conclusion. If Git transport is unavailable, the authenticated GitHub connector can resolve `main`, read files at that SHA and list open PRs. Report the revision reached and any overlap or replay checks that remain unavailable. [Open PRs](https://github.com/alephnan/CatalanTranscendence/pulls) · [Claim index](docs/knowledge/README.md)

## Earlier work

Consult the [research archive](approaches/INDEX.md) and [review ledger](docs/reviews/INDEX.md) for overlapping work before starting a new line of research. The [previous session guide](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/NEXT.md) preserves earlier assignments, the priority reviews and the outstanding questions about the December submissions. See the [research workflow](autoresearch.md) for those packages.
