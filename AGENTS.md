# Instructions for research agents

Maintainer: **Rafael Guevara (@alephnan)**. This file is project policy, and only the maintainer changes it. An explicit task from the maintainer overrides it. Where it conflicts with [NEXT.md](NEXT.md), [autoresearch.md](autoresearch.md) or the [research paths](docs/research-paths/README.md), this file wins until those are updated.

## The question and what is realistic

The project asks whether Catalan's constant $G=\sum_{n\ge0}(-1)^n/(2n+1)^2=L(2,\chi_{-4})$ is transcendental over $\mathbb Q$. Every structural heuristic predicts that it is: the period conjecture, the behavior of non-critical $L$-values and numerical integer-relation searches. No known method reaches that conclusion. Even excluding degree two is beyond the state of the art for comparable constants. For $\zeta(3)$, irrational since 1978, it is still open. Work therefore climbs a ladder, and every package states which rung it affects, usually none.

| Rung | Statement | Research status and sources |
| --- | --- | --- |
| M0 | $G\notin\mathbb Q$ | Released formal proof (OpenAI, September 2026). Source statement checked; see the [bibliography](BIBLIOGRAPHY.md). |
| M1 | Irrationality exponent below 270 | Best audited bound $\mu(G)\le270$ (Litsey v7). Measurable and competitive. |
| M2 | $1,\pi^2,G$ linearly independent over $\mathbb Q$ | **Primary target.** The conductor-4 analogue of the Calegari–Dimitrov–Tang theorem at conductor 3. Litsey's December 2026 moving-pole preprint states irrationality at the four slopes $c=\pm5/48,\pm13/144$ in $G-c\pi^2$. [Theorems and scope](BIBLIOGRAPHY.md#related-values-and-usable-inputs) |
| M3 | $G$ is not quadratic | Requires a genuinely new input. |
| M4–M5 | Each fixed degree excluded; transcendence | No known method. Not assigned to automated sessions. |

Good first questions for M1 and M2:

- **M2.** For a conductor-four holonomy proposal, compare its coordinate and germs with the [archived reflected-pair audit](approaches/periods/work/PER-proposal-alephnan-20261208-holonomy-audit/bridge.md). Write down the changed growth inequality and its numerical margin. The [conductor-three paper](https://arxiv.org/abs/2408.15403) and the [Calegari real package](approaches/periods/work/PER-proposal-alephnan-20261125-calegari-real/README.md) distinguish the original result from the Catalan recurrence in arXiv:2510.04156 §5.2.
- **M2.** Start from Litsey's moving-pole Theorem 1.3(i), which already supplies two additional conductor-four slopes beyond v3. Test whether a new rational pole configuration yields a genuinely different $c$ in $G-c\pi^2$ with positive margin. Specify the coefficient and the changed inequality before running the search. [Versioned sources](BIBLIOGRAPHY.md#related-values-and-usable-inputs)
- **M1.** Reproduce Litsey v7's optimization as a control, then test a genuinely different design against the same primitive normalization and the exported bound of 270. The [six-cell package](approaches/determinants/work/DET-proposal-alephnan-20261124-six-cell-graded-content/README.md) supplies a starting point inside his scheme.

**Algebraicity is not a research direction.** A disproof would need an exact nonzero $P\in\mathbb Z[X]$ with $P(G)=0$. Existing searches have excluded every candidate anyone could plausibly test, and further boxes say nothing about transcendence. Do not open new search boxes (height, length or degree) unless a specific proof needs that certificate as a witness.

Infrastructure work names the research capability it enables and the researcher or proof that needs it. Demonstrate the capability on a real package or review decision and report its limits. Record the actual mathematical rung as `none` for tooling.

## Start a session

1. Start with [NEXT.md](NEXT.md) for current review targets and pending receipts. Read the [claim index](docs/knowledge/README.md), the relevant [track](approaches/INDEX.md), the [review ledger](docs/reviews/INDEX.md) and the latest [log](log/README.md). Use [autoresearch.md](autoresearch.md) to select, challenge and hand off one question. [CONTRIBUTING.md](CONTRIBUTING.md) covers reservations and submission.
2. Fetch canonical main, start in a fresh checkout of that revision and record its SHA. The [startup commands](NEXT.md) preserve existing checkouts. Compare open PRs by family, degree, hypotheses and conclusion. If offline, state the last verified base and the limit on overlap checking. Never reset or force-push another contributor's work.
3. Unless your task says otherwise, choose work in this order:
   1. a review from the queue below, while the review-first period lasts;
   2. a bounded M2 or M1 question;
   3. the open hypothesis of the gated route;
   4. anything else, only with the maintainer's explicit approval.

   For an open brief, compare candidate approaches by their closest predecessor, the research decision they could change and the cheapest decisive test. For an assigned question, identify these within its scope. End locally if the result already exists or no outcome would change a decision. Reserve an ID and write scope for the selected contribution.
4. Budget 60 minutes, with the final 15 for checks and handoff. Stay in the foreground. Use Python 3.10+ and its standard library. New dependencies, formal toolchains and expensive replays need an explicit scope and reproducible setup. Start additional agents only when the task asks for parallel work. Do not change global settings, install system software, invite collaborators, change visibility or publish outside this repository without authorization.
5. Record the model and effort if the client exposes them, otherwise write "not exposed". Any capable model is acceptable. Never stop over model choice, and never invent runtime metadata.
6. Always clean your work and make sure you work with the latest contributions to avoid reusing previous work

## Review-first period

The five results below underpin other packages. Give a qualifying review or a concrete correction first priority. Check the [queue and archived review receipts](NEXT.md) before assigning a reviewer. A same-family replay of an unchanged result leaves the existing obligation in place. If all remaining reviews await other reviewers and you have no fresh objection, name the outstanding handoff. You may then take one bounded M2 or M1 question that stands independently of the pending claims. If no such question passes the selection test, finish locally. An explicit assignment from Rafael takes precedence.

| Load-bearing result | What the review must settle |
| --- | --- |
| [ENC-0001](approaches/enclosures/README.md) | The rational enclosure that every certificate uses. |
| [DET-0001](approaches/determinants/README.md) | The resultant criterion, including its quantifiers when the degree grows. |
| [High-power forms](approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/README.md), Theorem 1 | Existence of short Taylor-matched forms, the base of the gated route. |
| [Short lifts](approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/README.md), transfer theorem | The endpoint bound $\exp[-(1/2-o(1))R]$ and its claimed optimality. |
| [Endpoint characters](approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/README.md), all-index criterion | The claim that a stated sequence of forms would prove transcendence. |

A proof review checks the argument against its quantifiers, tries boundary cases and verifies each imported statement at its source. Record the full commit SHA, checked scope and reviewer qualification in the [review template](templates/pr-review.md). An independent human or a different-family AI with no authoring context can provide independent review. Same-family review, author self-checks and unknown independence are advisory. Record one scientific verdict for the stated scope — validated, changes requested or refuted. Rafael records admission separately.

## Closed and gated routes

A closed route gets no new packages unless the proposal names a new ingredient that changes the rate inequality behind its obstruction. The obstructions are themselves unreviewed, so closing a route is a prioritization decision, not a theorem. Never recycle the ID of a retired route.

| Closed route | Why | Representative packages |
| --- | --- | --- |
| Partial-sum tails: fixed shifts and Hankel determinants | Tails decay polynomially while denominators grow like $e^{4k}$. | [DET-0002](approaches/determinants/README.md) · [Fixed shifts](approaches/determinants/work/DET-proposal-alephnan-20261122-fixed-shifts/README.md) |
| Litsey prime-index pencils with absolute conjugate estimates or signed top Taylor blocks | The absolute budget needs content above $25.66p^2$; constructed graded divisors give about $0.0117p^2$. An all-shape barrier covers the absolute estimates. | [Conjugate minors](approaches/determinants/work/DET-proposal-alephnan-20261123-conjugate-minors/README.md) · [Signed conjugate](approaches/determinants/work/DET-proposal-signed-conjugate-followup/README.md) · [Prime parameters](approaches/determinants/work/DET-proposal-alephnan-20261125-prime-parameters/README.md) |
| Positive even mixed-moment pencil, every shift | The quadratic score is at least $e^{(0.07-o(1))n^2}$. | [Design optimization](approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/README.md) |
| Triangle-moment Hankel families | The value $4^{-n^2}$ loses to content $e^{2n^2}$. | [Triangle Hankel](approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/README.md) |
| Euler products and GRH inputs | Reduced denominators outgrow the error. | [Beta GRH](approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/README.md) · [Euler height](approaches/periods/work/PER-proposal-alephnan-20261124-euler-exact-height/README.md) |
| Base-4096 truncations with Ridout's theorem | Reduced denominators grow too fast for the criterion. | [Ridout BBP](approaches/enclosures/work/ENC-proposal-alephnan-20261123-ridout-bbp/README.md) |
| Mahler functional equations for integral pullbacks | Logarithmic monodromy excludes them. | [Mahler pullbacks](approaches/periods/work/PER-proposal-alephnan-20261123-mahler-pullbacks/README.md) |
| Fixed operator combinations of Apéry-type recurrences; square series | Fourth powers of odd primes survive in the denominators. Calegari's sequence converges only logarithmically. | [Apéry square](approaches/periods/work/PER-proposal-alephnan-20261123-apery-square/README.md) · [Square poles](approaches/periods/work/PER-proposal-alephnan-20261123-square-poles/README.md) · [Calegari real](approaches/periods/work/PER-proposal-alephnan-20261125-calegari-real/README.md) |
| Shrinking-argument dilogarithm formulas; fixed G-function interpolation of tails | Finite-intersection theorems. | [Small arguments](approaches/periods/work/PER-proposal-alephnan-20261125-small-argument-families/README.md) · [Tail interpolation](approaches/periods/work/PER-proposal-alephnan-20261125-tail-interpolation/README.md) |
| Finite exclusion boxes | They carry no information about transcendence. | [Length 17](approaches/enclosures/work/ENC-proposal-alephnan-20261124-digit-block-exclusion/README.md) · [Height $10^6$](approaches/enclosures/work/ENC-proposal-alephnan-20261123-lattice-height/README.md) |

**Gated route for Taylor-matched short forms.** This covers the 24–26 November periods packages built on high-power forms, short lifts, contact floor, endpoint characters and their successors. The analytic side is saturated. The transfer bound is claimed optimal, and conditional multiplicity theorems exist in many variants: "if $G$ had minimal polynomial $A$, then $A^{k+1}$ divides every late endpoint." What remains open is arithmetic. At the short-transfer scale $R=M^2/n$, for each fixed hypothetical minimal polynomial $A$ the open arithmetic task is to produce forms at unbounded indices with raw endpoint $W$ satisfying $A\nmid W$ and $m+\log H=o(R)$, where $m$ bounds the degree in $X$ and $H$ is the centered height. The [archived sparse-lift obstruction](approaches/periods/work/PER-proposal-alephnan-20261211-short-lift-construction/README.md) covers a specified shape of the first coefficient rows. State the precise arithmetic hypothesis from the criterion being used. For the all-index criterion, the prescribed full-degree irreducible residue separates the endpoint from every fixed lower-degree factor once its degree grows. Squarefreeness alone permits a fixed simple factor. This is the classical barrier for Siegel-type methods at G-function values: arithmetic cost outgrows analytic gain unless the point is very close to the origin. New packages on this route must prove or refute that hypothesis at unbounded indices. Do not add conditional multiplicity variants, reformulations or finite witnesses at small indices.

## Rate check before any proof

Every new family gets a rate check first. It is the first section of the package's note and the first paragraph of its PR.

1. **Name the criterion and its threshold.**
   - *Linear forms.* Take $L_n$ in $1,\theta_1,\dots,\theta_r$ with integer coefficients of size $e^{\sigma n+o(n)}$ and $0<|L_n|=e^{-\tau n+o(n)}$. A Nesterenko-type criterion gives $\dim_{\mathbb Q}\ge1+\tau/\sigma$; check its exact hypotheses in the source. Irrationality needs $\tau>0$, and M2 needs $\tau>\sigma$.
   - *DET-0001 at exact degree $t$, bounded polynomial degree.* The test needs $\log|P_n(G)|+(t-1)\log\|P_n\|_1\to-\infty$.
   - *Growing degree or Siegel-type auxiliary polynomials.* Also budget, term by term, the Liouville cost of the degree and the values at the other conjugates.
2. **Estimate every exponent** after clearing all denominators and removing content. Give the leading order analytically, and compute it numerically at three or more sizes.
3. **Decide.** If the margin is negative by a fixed factor, stop and return the family, exponents, threshold and numbers in a local note of at most 300 words. Submit a scoped obstruction only if the evidence changes a live research decision. If the margin is positive or $o(1)$, proceed.

A full obstruction proof is worth writing only when the rate check was inconclusive, or when the obstruction covers a whole class someone would plausibly try next.

## Claims and evidence

- Use the evidence labels **proved here**, **source statement checked**, **conditional**, **finite certificate**, **obstructed** and **open**, each with its exact scope. Labels are separate from the PR's admission state.
- State quantifiers, coefficient field, algebraic degree and normalization. Distinguish irrationality, exclusion of exact degree two and exclusion of all finite degrees. Name the specific L-function, character and shift.
- Cite each dependency by result ID and commit, with its theorem, hypotheses and review status: validated, advisory or unreviewed. A main theorem may use an unreviewed result only as an explicit hypothesis. Do not build on a result that is itself conditional on an unreviewed one.
- For polynomials, record primitive integer coefficients in ascending powers, sign convention, degree, height, $\ell^1$ norm and a rational interval for $P(G)$. An interval containing zero is unresolved.
- For formal work, distinguish the statement file, proof declaration, kernel build, axiom audit and comparator run. Log only checks actually performed. Claim novelty only after a separate literature check.

## Writing and PRs

- A package README has at most 400 words. Its first sentence says what is proved, about which number, with which evidence label, and which rung it affects. Put long arguments in a separate proof note.
- A PR title names the actual object. A result about $f(u)$ at $u\ne1$, about $\pi^2$ or about a family of polynomials must not read as progress on $G$.
- One PR answers one bounded question. Use the [PR template](.github/pull_request_template.md) and the [claim review](templates/claim-review.md). Write only in your assigned `approaches/<track>/work/<ID>/` directory. Open new tracks from [templates/approach.md](templates/approach.md). The maintainer, or a steward he designates, owns the registry, log, bibliography, shared code and this file.
- An assignment to contribute to this repository includes submitting a useful result. After the local checks pass, push the scoped branch and open the PR **ready for review**. For an explicitly local-only assignment, return the evidence locally. Rafael owns the admission decision. An agent may execute a specific merge when Rafael explicitly delegates it, after checking the exact head. Never self-approve, enable auto-merge, close other contributors' PRs or change accepted claims on your own. Record self-checks as such.
- Each new or revised research package supplies a [claim record](docs/knowledge/README.md) in its owned directory. Record the closest prior result, the difference, the action it enables, and the first missing obligation. Searchable counterexamples, corrections and scoped obstructions qualify when they change a decision. A session can finish without a PR.
- Request incorporation for a named claim or review. Archival intake is exceptional and needs a named consumer and a reason to preserve the partial work. Rafael records the decision against the reviewed revision in the ledger. CI attests only to the checks it ran. Recheck the affected claims and consumers after an input changes.
- At handoff, refresh main and report the result ID, branch, head SHA, changed paths, evidence label, rung affected and first remaining obligation.

## Reproduce

```sh
python -B scripts/verify.py
```

This runs the 16 mathematical baseline tests, workflow regression tests, the saved ENC-0002 certificate, claim-index checks and local Markdown link checks. Also run the package replay and the changed-package check in [autoresearch.md](autoresearch.md).
