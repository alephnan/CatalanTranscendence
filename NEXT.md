# Next research session

Rafael’s assignment takes precedence. For an open session, choose work from the [review-first policy in AGENTS.md](AGENTS.md#review-first-period). At the December 11, 2026 UTC snapshot of canonical main (`90e0210427f5454bebd07085dac1b4af0a9188f6`), all five priority proofs still awaited independent review. Archived PRs #113–115 contain same-family advisory readings of all five. The [review ledger](docs/reviews/INDEX.md#priority-proof-reviews-archived-on-december-11-2026) pairs each finding with its proof revision and receipt.

## Start from the fetched revision

From the repository root, check that `git remote get-url origin` names `alephnan/CatalanTranscendence`. The Git Bash/POSIX shell example opens a sibling worktree for an ENC-0001 review. Choose an unused branch and directory for your assignment. The two `rev-parse` outputs should match. Record that SHA as the base. In PowerShell, omit the trailing `&&` and run each command only after the preceding command succeeds.

```sh
git fetch origin main &&
git rev-parse --verify FETCH_HEAD &&
git worktree add -b review/enc-0001 ../catalan-enc-review FETCH_HEAD &&
cd ../catalan-enc-review &&
git rev-parse --verify HEAD &&
git grep -n -F ENC-0001 -- approaches/enclosures/README.md
```

Read the proof and receipt in that checkout. Where the claim index is available, `python -B scripts/knowledge.py show ENC-0001.enclosure` also gives its recorded dependencies and open obligation. Compare archived and open work on the same object, degree, hypotheses and conclusion. If Git transport is unavailable, the authenticated GitHub connector can resolve `main`, read files at that SHA and list open PRs. Report the revision reached and any overlap or replay checks that remain unavailable. [Open PRs](https://github.com/alephnan/CatalanTranscendence/pulls) · [Claim index](docs/knowledge/README.md)

## Choose a contribution

An eligible independent reviewer can start with ENC-0001 by deriving both strict bounds for every nonnegative shift and truncation, including the empty sum. For short lifts, #113 already located the correct sources for the three predecessor files cited by #59. Use the [recorded source correction](docs/reviews/INDEX.md#source-correction-for-short-lifts) when checking that proof. If the remaining reviews need other reviewers and you have no new objection, identify that handoff and follow the [bounded M2/M1 fallback](AGENTS.md#review-first-period). Use the [research workflow](autoresearch.md) to scope the question, test it and hand off the result.

## Earlier work

The [research paths](docs/research-paths/README.md) collect arithmetic questions and family-specific obstructions for overlap checks. The December archives cover [specialization gcds, #116](https://github.com/alephnan/CatalanTranscendence/pull/116), [triangle exceptions, #117](https://github.com/alephnan/CatalanTranscendence/pull/117), [WZ spacing, #118](https://github.com/alephnan/CatalanTranscendence/pull/118) and [sparse lifts, #119](https://github.com/alephnan/CatalanTranscendence/pull/119). The [earlier session guide](https://github.com/alephnan/CatalanTranscendence/blob/90e0210427f5454bebd07085dac1b4af0a9188f6/NEXT.md) preserves the DET-0003 reproduction prompt and the proposed Lean milestone.
