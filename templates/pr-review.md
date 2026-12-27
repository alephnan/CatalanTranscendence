# [Result ID] · Review of [PR or result]

**Subject.** Give the full committed revision, base, proof file and exact theorem or sections. Name the predecessor and its revision. Record the reviewer, relevant expertise or model family, any authoring context and whether the review qualifies as independent under AGENTS.md.

**Statement fidelity.** Restate the intended claim, hypotheses, quantifiers and rung. Compare it with the proof, its nearest existing result and the cited theorem in each dependency. Name the new decision it supports.

**Lean review.** For a formal proof, name the declaration and its module. Compare the compiled statement with the intended mathematics and any [independent specification](../verification/README.md). For a dependency change, [trace the same theorem](../verification/README.md#trace-a-single-theorem) on both revisions. Distinguish imports, direct references and the declarations used transitively.

**Challenge.** Record the strongest counterexample attempt or alternative derivation, boundary cases and the specific inference inspected. Identify which evidence you produced, which the author supplied and which checks remain open.

**Changes and consumers.** Pin earlier reviewed versions. For a correction identify the changed premise and each affected consumer, including what evidence still applies. For a squash record both SHAs and inspect the affected files.

**Scientific verdict.** Choose validated to a stated scope, changes requested, or refuted. Name the scope, remaining obligation, and whether the verdict is independent or advisory. For maintenance record only the capability tested.

**Admission recommendation.** State why the change should be incorporated, revised, declined, or exceptionally archived. Leave the actual decision to Rafael. The steward records the decision, actor, date, reviewed head, any merge SHA and predecessor credit in the ledger.
