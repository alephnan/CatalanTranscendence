# INFRA-0001 - Community repository and review workflow

**Record.** 2026-11-22 UTC. Maintainer: Rafael Guevara (@alephnan). AI-assisted infrastructure preparation under the user's explicit request to create a private GitHub repository and adapt the project for community research. This session is the setup steward; it is not an independent mathematical reviewer.

**Scope.** Project instructions, contribution/governance documents, PR and issue templates, review/credit records, portable reproduction, CI and private remote bootstrap. Existing mathematical Python implementations, tests, exact certificate output and proof arguments are preserved. Changes to track/bibliographic text remove machine-specific framing and add coordination links only.

**Research implication.** Enables traceable progress across independent approaches without confusing archived submissions, finite computation and accepted claims. No new degree exclusion, transcendence proof or algebraicity result is asserted.

**Sources.** [Implementation references](../repository-settings.md). The existing [.codex/config.toml](../../.codex/config.toml) sets the recommended defaults Astra 6.2/MAX. Its content was inspected; no effective interactive model selection is claimed. No mathematical research run was started.

**Verification.** The original baseline's 16 tests and scan passed locally on Python 3.12.2 before changes. `python -B scripts/verify.py` then passed all 16 tests, matched the saved ENC-0002 output exactly after line-ending normalization, and resolved all 96 local Markdown file links present at that check. Original Python source, tests, certificate output and model configuration were compared with the pre-edit snapshot and matched. No Lean kernel/comparator run or independent proof audit occurred. Hosted CI is reported only after actual execution.

**Publication state.** [Repository settings and activation record](../repository-settings.md) is authoritative for remote controls. The private repository was created through GitHub's browser interface. All 19 pre-edit files were preserved remotely at commit `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`, following initialization commit `8ff70873863091d91f9019116de7424263cbc2ba`. Publication uses the connected GitHub API because the session cannot write local Git metadata. The local working tree is not represented as committed or synchronized.

**Decision.** User-authorized maintenance bootstrap, self-checked to the recorded scope; not scientific acceptance. Rafael then explicitly requested the standard [MIT License](../../LICENSE), removal of inspiration references and completion of this setup. These final documentation/license changes are part of that authorized bootstrap. Subsequent research follows the PR workflow. Repository visibility remains private.

**Hosted verification.** Both Linux/Python 3.10 and Windows/Python 3.12 jobs passed in [run 44995415604](https://github.com/alephnan/CatalanTranscendence/actions/runs/44995415604) for the community setup at `2de19a4fc449fb2f53c7ee91b8fbcff5f9edbe58`. The final documentation and MIT-license changes are checked locally and submitted to the same workflow. No independent scientific approval is implied.

**Model-policy clarification.** On 2026-11-22 Rafael instructed that Astra 6.2/MAX be a recommendation only. The instructions, README, next-task prompt, automated-research prompt and claim-review template now permit any suitable available setup. A different or unverifiable model does not require a maintainer exception, confirmation or pause. Record unavailable runtime metadata as "not exposed". The configured defaults and mathematical evidence standards are unchanged. This removes a participation obstacle without asserting a new mathematical result.

**Next obligation.** The remote is private and populated. Connecting the original local checkout requires a terminal with write access to its Git metadata; the agent's ordinary Git command was denied. The next mathematical task remains [DET-0003](../../NEXT.md): establish the new family's all-index nonvanishing and normalized-score behavior before drawing any degree-exclusion conclusion.
