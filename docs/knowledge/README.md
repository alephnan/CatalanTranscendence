# Using the research knowledge index

Name the decision your result could change. The index helps you find a predecessor, inspect its precise assertion, and identify who relies on it. It covers selected historical results and contributions recorded under this workflow. For gaps in coverage, search the [approach registry](../../approaches/INDEX.md), package proofs, [review ledger](../reviews/INDEX.md), and open pull requests. A search miss leaves novelty unresolved.

## Look up a result

Run these commands from the repository root. `find` accepts search terms and flags recorded replacements. `show` writes the source row as JSON and reports replacements on standard error. During an unfinished correction, lookups warn when results may be partial. `check` remains strict. Consult the ledger for Rafael's decision on a replacement.

```sh
python -B scripts/knowledge.py find rounding
python -B scripts/knowledge.py show PR90.rounding
python -B scripts/knowledge.py impact PR90.rounding
python -B scripts/knowledge.py check
python -B scripts/knowledge.py check --base origin/main
python -B scripts/knowledge.py check --pins
```

For example, `PR96.algebraic-slopes` uses the inverse expansion from `PR90.rounding`. Read the precise `use`, its pinned revision, and the cited proof sections before transferring the conclusion. For other questions, `ENC-0001.enclosure` provides the starting point for rational enclosures, `DET-0001.resultant` for resultant tests, and `PR95.height-threshold` for the shifted Hermite–Padé height condition.

## Record the contribution

[legacy.json](legacy.json) is the curated seed. Untouched historical packages can be indexed when a later proof needs them. New or revised research packages, including older drafts brought forward for integration, carry a JSON array in `approaches/<track>/work/<ID>/knowledge.json`. Each row describes one reusable result. Use `show` to inspect an example.

| Fields | What to enter |
| --- | --- |
| `id`, `family` | A stable ASCII identifier and the mathematical construction. Dots are allowed in the ID. |
| `target`, `rung` | Enter M0 through M5 or `none` for each. The target is the intended goal of the source. The rung reports what the result actually advances. A broadly useful lemma may have `none` for both. |
| `evidence`, `statement` | The applicable [project evidence label](../../AGENTS.md) and the precise claim with its hypotheses, domain and quantifiers. |
| `delta`, `decision`, `next` | Identify the closest predecessor and exact difference, the action this changes, and the first remaining obligation. |
| `sources` | Each item has `path` and `locator`. Give existing repository-root-relative files and a theorem, equation or section. A package record must point to at least one source in its own package. |
| `depends_on`, `supersedes` | Each indexed dependency supplies `id`, the full 40-hex `revision`, the source `path` at that revision and the precise `use`. Cite unindexed inputs with revision and theorem in the proof note. In `supersedes`, list IDs actually replaced. Both arrays may be empty. |

## Handle corrections and review

If the inverse expansion changes, run `impact PR90.rounding`. Check the recorded use in #96 and the downstream uses it feeds. Search older packages for unindexed consumers. Preserve prior IDs and evidence when replacing a claim. Document the correction and ask the steward to reopen affected reviews.

A row describes evidence offered by its sources. The [steward’s ledger](../reviews/INDEX.md) records the reviewed commit, scope and admission decision. If there is no review for the cited scope and revision, report that gap. The steward can bind a review to the submitted head after the author commits the record.

Parallel contributors write in their assigned packages. Coordinate moves from the shared seed with the steward so each ID appears once. `check` validates structure and local evidence paths. `check --base` checks the packages changed since the common ancestor with the supplied base. With cited history available, `check --pins` verifies each dependency file at its exact revision. A shallow clone may need more history for either check. Reviewers still read the cited proposition and run its relevant replay.
