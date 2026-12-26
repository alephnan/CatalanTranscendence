# PER-20261221.closed-series-replay · Catalan’s real series over the rationals

**Finite certificate.** Two kernel implementations accepted a closed proof that Catalan’s constant $G$ is transcendental over $\mathbb Q$ (target M5, no rung assigned by this verification).

> **Archive.** Receipts here cover the original revision. See the [current Lean sources](../../../../lean/README.md) and [replay instructions](../../../../verification/README.md).

Start the [historical replay](proof.md) in a fresh work directory. The shared verifier keeps the original cache index, builds this proof under `historical-build/` and reserves `source-build/` for the current proof. Both fresh and repeated checks verify all 3,548 object parts against the [original receipt](receipt.txt). For an existing directory from before the reorganization, use [the original scripts](https://github.com/alephnan/CatalanTranscendence/tree/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261221-closed-series).

**Statement and predecessor.** The exact type of [the theorem](CatalanResult.lean) is

```lean
Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
```

There are no theorem parameters. This excludes every nonzero rational polynomial, with no degree or height bound. The certificate records a finite check of that universal theorem. At `f205c69000e9ea5cd27875541df472432097297a`, [PER-20261216.catalan-transcendence-conditional](../PER-proposal-alephnan-20261216-polylog-velocity/README.md) assumes a velocity theorem. We use only the type of its first Mathlib challenge. The conditional result and its consumers are unchanged.

**Decision changed.** Reviewers can now check the rational transcendence target independently of velocity. This proof supplies no conclusion about algebraic independence with $\pi$. There is no approximation rate to test.

**Dependencies and evidence.** [Aravind Karthigeyan’s proof](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/upstream/WithOpenAI.lean) supplies `CatalanProof.transcendental_odd_square_sum` using seven theorems from [OpenAI](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1). See the [pins](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/pins.json), [proof and commands](proof.md) and [receipt](receipt.txt). We compiled 705 OpenAI and 27 project modules from source against cached Mathlib. Lean 4.34.1 and Lean4Lean each replayed the target from an empty environment. The 127,277-declaration audit found exactly `propext`, `Classical.choice` and `Quot.sound`. The [custom comparison](Judge.lean) checked the expanded type against the isolated challenge. No Comparator executable was run.

**Challenge and limit.** All [six invalid substitutions](controls.py) compiled and were rejected. Next, independently reproduce the run and inspect the statement and trust boundary. The mathematical sources and this check have no project review recorded here. Independent checker implementations do not supply independent human review.

**Provenance and handoff.** Rafael Guevara (@alephnan) assigned the question. OpenAI Codex (GPT-6, reasoning effort unavailable) prepared this directory on `research/PER-proposal-alephnan-20261221-closed-series-verification` from the revision above. Checks are advisory author self-checks. No originality claim. We request scoped incorporation of the [verification receipt](knowledge.json). Rafael decides admission.
