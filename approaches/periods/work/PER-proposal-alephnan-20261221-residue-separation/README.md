# PER-20261221.residue-separation · A residue test at the real Catalan series

**Proved here, rung none.** One integer residue row at Catalan’s constant $G$ gives an explicit separation bound for every integer polynomial up to the row’s degree whose leading coefficient survives the modulus. Target M5 requires rows of unbounded degree and modulus with errors approaching zero.

**Statement and predecessor.** For $a_i=qk_i+[i=d]$ with $|a_i-bG^i|\le E$ for $0\le i\le d$, let $P\in\mathbb Z[X]$ have degree $t\le d$ and $q\nmid\operatorname{lc}(P)$. Then
$$
  1\le |bG^{d-t}P(G)|+E\|P\|_1 .
$$
[PER-20261212.power-residues](../PER-proposal-alephnan-20261212-power-residues/proof.md) §2 at `f205c69000e9ea5cd27875541df472432097297a` uses a shifted polynomial for its forward implication. [Residues.lean](Residues.lean) proves the quantitative step, interval transfer, a modulus counterexample and the implication for the expanded real series. Its only imports are Mathlib. The proof needs neither the converse from #177 nor a polylogarithm identity.

**Decision changed.** A reviewer can verify actual rows directly at $G$ without the asymptotic lattice estimates. The [finite certificate](output.txt) covers all 13 existing #177 inputs, with both signs of $b$. All 26 corrupted inputs were rejected. No additional search box is proposed.

**Challenge and limit.** The example $G$ replaced by $1/2$ satisfies an exact row modulo two and also $2X-1=0$ there. Divisibility matters. The first open arithmetic task is constructing the unbounded rows in this route without assuming transcendence or using a consequence of it. No all-height degree exclusion follows from these controls.

**Dependencies and evidence.** See [proof, route comparison and replay](proof.md), [observed output](receipt.txt) and [claim records](knowledge.json). The finite computation uses the cross-family reviewed ENC-0001 bound and checks #177’s archived integer inputs. Their admission remains with Rafael.

**Provenance and handoff.** Rafael Guevara (@alephnan) requested non-polylogarithm approaches. OpenAI Codex (GPT-6, reasoning effort unavailable) prepared and self-checked only this directory on `research/PER-proposal-alephnan-20261221-residue-separation-formalization`, from the base above. Request scoped review of the formal bound and its finite controls. No claim of novelty or independent scientific review.
