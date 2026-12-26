# Contributors and credit

Roles do not imply a proof of the final conjecture or independent review. Consult each result/review for exact scope. Retain credit for corrected, archived and superseded work.

| Contributor | Role / contribution | Evidence and limits |
| --- | --- | --- |
| Rafael Guevara ([alephnan](https://github.com/alephnan)) | Project initiator and maintainer; directed initial research setup and community workflow. | [Initial log](log/2026-11-22.md); ENC-0001/0002, DET-0001/0002 and PER-0001 were developed with AI assistance. This attribution does not assert independent community review or a local Lean build. |
| OpenAI ChatGPT / Codex assistance | Assisted research notes, computations and repository workflow under Rafael's direction. | AI assistance, not a human author or independent reviewer. Configured research defaults are Astra 6.3/MAX; effective runtime details are recorded only when verified. |

## Transcendence proof

- Aravind Karthigeyan supplied the [external period construction and rational theorem](https://github.com/aravindkarthigeyan/catalan-transcendence/tree/875dbf5d0a8af928acdc4b7a1ef16be962d6f356). The [OpenAI formal library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean) supplied the curve results, transfer theorem and additional lemmas. Both are fetched from their upstream sources.
- [PR 190](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/README.md) records the Claude Code session behind the earlier conditional reduction and the two dilogarithm evaluations. [PR 192](approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/README.md) supplied the pinned preparation and closed rational replay.
- The [approximation application](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/README.md) uses the OpenAI subspace theorem. Parts of the one-variable and simultaneous proof wrappers are adapted under [Apache 2.0](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/OPENAI-LICENSE.txt).
- Rafael Guevara assigned the formalization and integration. Codex (GPT-6, effort not exposed) with specialist agents developed the [fixed-coordinate extension](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/README.md), its quantitative application, the verification tools and [illustrated note](docs/proof/README.md). [Review status and credit](docs/reviews/2026-12-25-catalan.md)

## Additions on integration

Record the human contributor's requested name/handle, result IDs, PR, reviewed commit, role (argument, implementation, reproduction or review), predecessor credit, admission state and AI assistance. Do not infer identities or co-authorship from a handle, review or tool use alone.

Rafael Guevara directed the research and authorized the November 26 archival intake. OpenAI Codex assisted the original contributions, recovered the outstanding packages, and carried out advisory checks. The [intake record](docs/reviews/2026-11-26-branch-backlog.md) links each submitted claim review with its original contributors and predecessors. [Admission and exact commit pairs](docs/reviews/INDEX.md)

Rafael Guevara commissioned the twelve manuscripts in the December 12 intake and delegated their review and merge. OpenAI Codex assisted the authors and supplied the same-family advisory reviews, replays and three corrections. Claude Fable 5.2 supplied the earlier cross-family review of the five priority proofs in #123. [December 12 scopes and revisions](docs/reviews/2026-12-12-open-prs.md) · [Review of the five priority proofs](approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/review.md)
