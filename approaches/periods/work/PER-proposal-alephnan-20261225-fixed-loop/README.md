# PER-20261225 · Catalan's constant and π

The result **proved here** in Lean (M5 and M2) is that Catalan's constant $G=\beta(2)=L(2,\chi_{-4})$ is transcendental over $\overline{\mathbb Q}(\pi)$, and $\pi,G$ are algebraically independent over $\overline{\mathbb Q}$.

**Statement.** For $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$, every nonzero integer polynomial has nonzero value at $G$. For every rational $c$, $G-c\pi^2$ is transcendental over $\mathbb Q$. The numbers $1,\pi^2,G$ are linearly independent over $\mathbb Q$. No theorem about the arithmetic of $\pi$ is assumed. [Theorems](CatalanTranscendence.lean) · [Proof](proof.md) · [Claim records](knowledge.json)

The [finite sums formulation](Examples/FiniteSums.lean) states convergence by an explicit $\varepsilon$ bound and spells out polynomial evaluation as $\sum_{i=0}^d a_i G^i$. An [optional check](replay.md#check-the-theorem-using-finite-sums) replays this statement separately.

The [Dirichlet beta example](Examples/BetaTwo.lean) proves the equality with Mathlib’s `LSeries`. A [second example](Examples/Character.lean) identifies the coefficients with `ZMod.χ₄` and proves that the complex Dirichlet character is primitive, odd, quadratic and nonprincipal.

**Predecessors.** [PR 192](../PER-proposal-alephnan-20261221-closed-series/README.md) at the base below checks Aravind Karthigeyan's `CatalanProof.transcendental_odd_square_sum` over the rationals. His comparison matrices, sign argument and progression use OpenAI's transfer theorem. We retain the fixed loop as a coefficient and use a second action to prove transcendence of $\pi$. The same pair yields [the weight-two identities](WeightTwo.lean) required by [PR 190](../PER-proposal-alephnan-20261216-polylog-velocity/README.md) at $i,-i$. A [separate check](Examples/Check190.lean) applies all five conclusions of the original reduction. The general velocity theorem is outside this proof. No priority claim.

**Checks.** [Rebuild and replay](replay.md) the [eleven statements](Specification.lean). The [receipt](receipt.txt) records the full library source build, isolated type comparison, negative controls, transitive axiom audit and replays in Lean, Lean4Lean and [nanoda](rust/README.md). Changing the denominator, adding an irrationality hypothesis or hiding a new axiom behind an opaque proof causes rejection. The only axioms were `propext`, `Classical.choice` and `Quot.sound`. [Comparator](comparator/README.md) accepted the eleven direct declarations and all four historical targets of PR 190. The checkers share inputs. Independent mathematical review remains open.

**Handoff.** Rafael Guevara assigned the formalization and integration. Codex (GPT-6, effort not exposed) and same-family agents implemented and reviewed it. These are advisory checks. This package requests scoped incorporation of the proved statements. The next reviewer can test the source-to-statement correspondence and the transfer hypotheses independently. The earlier conditional record remains intact.

Branch `research/PER-proposal-alephnan-20261225-fixed-loop`, base `235ffc5c706300a65156b1f1e7a9c159e5835038`. Scope this directory. [Pinned dependencies](../PER-proposal-alephnan-20261221-closed-series/pins.json).
