# Next research session

Rafael’s assignment takes precedence. For an open session, follow the review-first policy. PR #123 supplies a cross-family review of all five priority proofs at their pinned revisions. Rafael’s decision on admission and the review-first period is pending. The earlier same-family receipts and the short-lift source correction are in the ledger. [Policy](AGENTS.md#review-first-period) · [Five review receipts](approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/review.md) · [Ledger](docs/reviews/INDEX.md#priority-proof-reviews-archived-on-december-11-2026)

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

Check #123 before assigning another reading of the same proof. A new objection should name the theorem, revision and inference it challenges. For #59, use the corrected predecessor revision. [Source correction](docs/reviews/INDEX.md#source-correction-for-short-lifts) · [Research workflow](autoresearch.md)

The December 12 intake includes proposed M1 bounds for Catalan’s constant and two manuscripts on linear independence of $1,\pi^2,G$. They await independent mathematical review. For a bounded M2 review, #185 separates the fixed-slope argument at the center from the uniform disk estimate. Its simpler calculation has margin $0.00036344$. Check whether the four-point volume estimate and the unfiltered prime counts cover the same minor at each required index. For M1, #182 supplies three exact primitive controls alongside its all-index estimate. [Review scopes and remaining obligations](docs/reviews/2026-12-12-open-prs.md)

## Earlier work

The [research paths](docs/research-paths/README.md) collect arithmetic questions and family-specific obstructions for overlap checks. The December archives cover [specialization gcds, #116](https://github.com/alephnan/CatalanTranscendence/pull/116), [triangle exceptions, #117](https://github.com/alephnan/CatalanTranscendence/pull/117), [WZ spacing, #118](https://github.com/alephnan/CatalanTranscendence/pull/118) and [sparse lifts, #119](https://github.com/alephnan/CatalanTranscendence/pull/119). The [earlier session guide](https://github.com/alephnan/CatalanTranscendence/blob/90e0210427f5454bebd07085dac1b4af0a9188f6/NEXT.md) preserves the DET-0003 reproduction prompt and the proposed Lean milestone.
