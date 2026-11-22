# Collaboration design sources

Inspected 2026-11-22. [CrocSwap/integer-mult-bounds](https://github.com/CrocSwap/integer-mult-bounds) was used as workflow inspiration, not as evidence about Catalan's constant. No source code, mathematical proof text or license was imported.

| Source inspected | Exact source identity | Design adopted here |
| --- | --- | --- |
| [CONTRIBUTING.md](https://github.com/CrocSwap/integer-mult-bounds/blob/main/CONTRIBUTING.md) | Git blob `5185786f2ec00f215019fb5777d70979429690a9` | Scoped evidence, predecessor attribution, separate archival intake and validated incorporation. |
| [AGENTS.md](https://github.com/CrocSwap/integer-mult-bounds/blob/main/AGENTS.md) | Git blob `ff81117fca368042f6092964d1f54eb4e6e08fb9` | Current guidance first, isolated writes, bounded checks, reviews pinned to source revisions and no automatic scientific promotion. |
| [autoresearch.md](https://github.com/CrocSwap/integer-mult-bounds/blob/main/autoresearch.md) | Git blob `2fe84a7b30b1e26e60ce0ec4775894eb1831c5d6` | Bounded sessions, overlap checks, useful negative results, handoffs and explicit submission authority. |

The reference repository's main head observed during inspection was `e54523517d0f03e58352e647c403a5af3e525a57`. The file blob identities above identify the bytes actually read even if the branch changes. Our wording and implementation are original; the much larger upstream task scheduler and research-specific checks are not copied.

Provider documentation used for implementation:

- [Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): private-repository availability depends on plan; code owners alone do not enforce a merge rule.
- [Code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners): ownership and review enforcement are separate settings.
- [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [pull_request_target security](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target): CI uses ordinary pull_request, read-only contents permission, no persisted checkout credentials or repository secrets, and bounded jobs.

Action refs were resolved through GitHub before pinning: checkout v4 at `11d5960a326750d5838078e36cf38b85af677262`; setup-python v5 at `a26af69be951a213d495a4c3e4e4022e16d87065`. Pin updates require ordinary review.
