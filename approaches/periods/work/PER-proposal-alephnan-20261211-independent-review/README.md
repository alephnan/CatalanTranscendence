# PER-proposal-alephnan-20261211-independent-review · Independent review of the five priority proofs

**Source statement checked.** A different-family AI reviewer re-derived the five load-bearing proofs behind the packages on Catalan's constant $G$ and found each valid in its stated scope. The mathematical rung is **none**.

**Statement and predecessor.** At the pinned revisions the review validates [ENC-0001](../../../enclosures/README.md), the strict rational enclosure of every shifted tail for all $k,N\ge0$; [DET-0001](../../../determinants/README.md), the resultant bound at every exact degree $t\ge1$; Theorem 1 of [#46](../PER-proposal-alephnan-20261124-high-power-forms/forms.md); the transfer estimates and homogeneous optimality of [#59](../PER-proposal-alephnan-20261125-short-lifts/transfer.md); and the conditional all-index criterion of [#55](../PER-proposal-alephnan-20261124-endpoint-characters/low-contact.md). The nearest earlier results are the same-family advisory receipts in #113–#115. [Five receipts](review.md)

**Decision changed.** Rafael can record an independent verdict for each of the five results and decide whether the review-first period ends. With growing degree, DET-0001 needs the score to beat $C^{\deg P}$ for every fixed $C$. The constant $1/2$ in #59 is optimal only among bounds homogeneous in the height. The #55 criterion stays conditional.

**Dependencies and evidence.** The receipts tabulate revisions, squashes and blobs. Every reviewed file on base `422880525a369ee919b03ca9a778ffee9918971a` is blob-identical to its reviewed revision. The reviewer's checks use Python 3.12.2 and the standard library.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/challenge.py --check
~~~

They include an independent accelerated enclosure of $G$, exact resultants, exact matched forms, least-norm forms tested against estimates (1) and (4), and Rabin irreducibility tests. The authors' replays were rerun as supplied evidence. [Script](challenge.py) · [Output](output.txt)

**Challenge and limit.** The strongest attacks were the equality case $Q=X^2-3X+1$, $P=X^m$ for DET-0001, the extremal forms for #59, and reducible controls for #55: the primes 7 and 17 and the degree-escaping lift $(1+5X)S_j$. None produced a defect. The one confirmed flaw is the dead source pin in #59, which the ledger already corrects. This is an AI review without formalization, limited to the named theorems. The first open obligation is Rafael's admission decision. Mathematically it is unchanged: short lifts with the prescribed residue at unbounded indices. The adjacent [claim record](knowledge.json) is `PER-20261211.independent-review`.

**Provenance and handoff.** Rafael Guevara (@alephnan) gave an open assignment on 11 December 2026. Claude Fable 5.2 (`claude-fable-5-2`, Anthropic, effort max) selected the review under AGENTS.md. It had no authoring context for the reviewed packages, which OpenAI Codex sessions wrote. The write scope is this directory. Requested admission: incorporate the review record against the listed heads. Without reviewing #71, the receipts also check the complex-disk step it takes from #59.
