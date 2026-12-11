# Reproducing citations to the Taylor short-lift transfer

**Source statement checked.** For the Taylor transfer at Catalan’s constant, this audit traces six package-qualified links to the archived proof and distinguishes fourteen missing file citations from three valid historical ones. The mathematical rung is **none**.

At base `8e50019bc59c395b04e60c07185ce56965639647`, the [#113 receipt](../PER-proposal-alephnan-20261208-endpoint-lift-audit/review.md) already corrects three #55 source files used by #59. Two further files matter downstream. The #72 endpoint-quotient package cites `odd-square-fibers.md` for the first-fiber divisor and `dyadic-weights.md` for a coefficient formula. #77 also cites the latter for dyadic reflection. Both files are absent at `33d24ee9c3bbf806f7750468172ec5da28035d5d`. Their blobs match at the submitted #55 head `c522c75a030044e72f0db776f30f9023692465c7` and archival squash `ff7d7f97fa96e3cc3152f13491749e486b392da3`.

The [citation map](citations.tsv) gives each repository path, line, target and use. Four proof passages invoke #59 directly. #68 uses scalar homogeneous sharpness, #71 extends estimates (3)–(4) to two complex disks, and #72 uses (2) for its lower bound on the Euclidean norm of a lift. #113 records an advisory review. #119 compares hypotheses and supplies its own derivative argument. The map also marks three early directory links and two prose mentions. Its search covers literal references in `approaches/**/*.md` at the base. Indirect uses require reading the proofs.

**Historical control.** In #65 the early `trace.md` contains the fixed-prime pivot and `witnesses-12.json` supplies the cited factor at $n=12$. Its endpoint reduces to $1+X^5+X^{15}$ modulo 5. Both citations retain their original source. The same package’s branch-bound citation needs the later `cyclotomic.md`.

**Replay.** From a full clone with access to the repository, fetch the two submitted histories once. The check then runs offline with Git and Python 3.10+.

```sh
git fetch --no-tags origin refs/pull/55/head refs/pull/59/head
python -B approaches/periods/work/PER-proposal-alephnan-20261211-transfer-consumers/replay.py
```

The [claim record](knowledge.json) requests incorporation of the citation map. Rafael Guevara directed the assignment. OpenAI Codex (GPT-6 family, effort not exposed) compared the pinned sources. This is an author self-check. The original proofs and #113 retain their credit. An independent reviewer still needs to check #59 at slowly growing $R=M^2/n$ and the complex-disk arguments in #71 before relying on the derivative conclusions.
