# GitHub repository controls

Canonical target: `alephnan/CatalanTranscendence`. Owner/maintainer: Rafael Guevara (@alephnan). Required visibility: **private**.

## Activation record

Created on 2026-11-22 at [alephnan/CatalanTranscendence](https://github.com/alephnan/CatalanTranscendence). Private visibility and owner alephnan were verified in the browser and GitHub API. Default branch is main. Squash merging is enabled; merge commits, rebase merging and auto-merge are disabled. Automatic deletion of merged feature branches is enabled. Issues are enabled and the wiki is disabled. No collaborators were invited.

**Provider limitation:** the branch-protection form states that rules will not be enforced on this private repository under the current account plan, and its code-owner review option is disabled. A subsequent GitHub branch API read returned `protected: false` and status-check enforcement `off`; no active protection rule is claimed. The project stays private and no account upgrade is made. Maintainer review remains the written policy, not a guaranteed GitHub gate under this plan.

The original 19-file research snapshot is preserved at commit `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. Publication uses the connected GitHub API. Local Git metadata writes are blocked in this session, so the existing local working tree has no commits or origin configured by this setup. Link or clone it from an ordinary user terminal before future local pushes; do not overwrite the prepared files.

## Review controls

| Control | Setting |
| --- | --- |
| Visibility / access | Private; no invitations, public forks or visibility changes as part of setup. |
| Default branch | main. |
| Merge style | Squash allowed; auto-merge disabled. Preserve original reviewed head and contributor credit in the review record. |
| Branch cleanup | Delete merged feature branches; evidence remains in commits/result packages. |
| Issues | Enabled for bounded tasks and corrections. |
| Wiki | Disabled; canonical documentation lives in reviewed files. |
| Main review | Require PR, one approval, code-owner review, dismissal of stale reviews and resolved conversations, where supported. |
| Required CI | `verify (ubuntu-latest, Python 3.10)` and `verify (windows-latest, Python 3.12)`; branch up to date before merge. |
| Main integrity | No force pushes or branch deletion. |
| Agent authority | Advisory review; no automatic merge or bypass. Maintainer exceptions are explicit and recorded. |

Private branch protection requires an eligible GitHub plan; the current UI explicitly reports no enforcement. Do not upgrade the account or change visibility to obtain it without the maintainer's decision. CODEOWNERS names reviewers; it does not enforce approval without an active provider rule.

GitHub does not allow authors to approve their own PR. The maintainer may need another qualified collaborator or a documented exception for a maintainer-authored contribution. Do not require a fictitious independent approval. An admin bypass, if available, is for the maintainer's explicit decisions, never implicit agent authority.

## CI scope

The workflow runs the mathematical baseline, workflow regression tests, the saved ENC-0002 comparison, claim-index validation and local Markdown file-link checks on Linux/Python 3.10 and Windows/Python 3.12. Both jobs fetch repository history and resolve the pinned dependency files at their exact commits. For a PR, GitHub tests the integration merge and checks changed packages against its base. A proof review records the submitted head separately. Jobs have a 10-minute limit, read-only contents access and no persisted checkout credentials. [GitHub pull request event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

New package-specific tests must be supplied and actually run by the contributor/reviewer; the baseline does not discover every research package automatically. Expand the workflow only when the new checks and their cost are reviewed.

The first hosted run, [44995415604](https://github.com/alephnan/CatalanTranscendence/actions/runs/44995415604), passed both jobs at commit `2de19a4fc449fb2f53c7ee91b8fbcff5f9edbe58`. This verifies that the baseline workflow executes on both systems; it is not a proof review.

## Implementation references

- [Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners): provider-plan availability and review enforcement.
- [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [pull_request_target security](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target): ordinary PR triggers, read-only permissions and bounded jobs.
- [MIT License text](https://opensource.org/license/mit): the standard license selected by the maintainer, included in [LICENSE](../LICENSE).

Action refs were resolved before pinning: checkout v4 at `11d5960a326750d5838078e36cf38b85af677262`; setup-python v5 at `a26af69be951a213d495a4c3e4e4022e16d87065`. Pin updates require ordinary review.
