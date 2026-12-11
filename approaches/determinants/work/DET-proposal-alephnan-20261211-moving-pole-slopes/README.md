# DET-proposal-alephnan-20261211-moving-pole-slopes · Conditional irrationality of $G\mp\pi^2/16$ from Litsey's moving-pole determinants

**Conditional** on the theorems and the published line-10 curve of Litsey's moving-pole preprint, $G-\pi^2/16$ and $G+\pi^2/16$ ($G$ Catalan's constant) are irrational with $\mu\le211.858$; the one new input is an exact content constant (**finite certificate**), the target is M2 and **no rung changes**.

**Statement and predecessor.** In the construction of [L] = hexagon:2612.00901v1, take simple poles $\tfrac14,\tfrac12,1$ with weights $1,-4,3$, speeds $0,\tfrac5{98},\tfrac{16}{113}$ and $\alpha=\tfrac1{16}$. Its number is $8G-\pi^2/2$; the pole $\tfrac34$ gives $-8G-\pi^2/2$. Formula (4.5) of [L] gives $\Lambda=3.566617045731\ldots$ (exact fraction in [proof.md](proof.md)), below the published $D=3.60144389$, so [L] Theorem 3.2 yields $\mu\le7.378336/(D-\Lambda)$. Predecessor: claim `Litsey-moving.catalan-lines` ([BIBLIOGRAPHY.md](../../../../BIBLIOGRAPHY.md) at `8e50019bc59c395b04e60c07185ce56965639647`), [L] Theorem 1.3(i), slopes $\pm\tfrac5{48}$, $\pm\tfrac{13}{144}$.

**Decision changed.** The second M2 question has a conditional answer: the construction gives a third pair of lines, $c=\pm\tfrac1{16}$. The rate check is the first section of [proof.md](proof.md): threshold $D-\Lambda>0$, margin $+0.0348$, exact determinants at $r=16,24,32$. Generic weights have $D-\Lambda\le-0.114392$ at all nine published points, so the published decay bounds and this sufficient denominator estimate do not establish independence there; other parameters and sharper estimates are not ruled out. Next: weight ratios with vanishing partial sums.

**Dependencies and evidence.** [L] Theorems 3.1, 3.2, 4.1, 4.6, 6.1, Corollary 7.3, Proposition 7.4 and the line-10 data of Tables 3 and 7–9: source statements checked, unreviewed; they are hypotheses H1–H4. Replay, Python 3.12, standard library, six minutes:

```sh
python -B replay.py > output.txt
```

It reproduces all sixteen exact constants of [L] Table 4, asserts the new $\Lambda$, checks $p$-adic valuations of exact determinants and replicates three published curves in floating point. [explore.py](explore.py) holds the uncertified searches. Not run: the Lean development reported in [L], and interval arithmetic for the curve.

**Challenge and limit.** Attacked inference: the three-pole family covers every rational slope. Unsupported: at line 10 only $s=-4$ and Litsey's $s=-\tfrac13$ have positive margin among 91 grid ratios and 128 coincidence candidates. Remaining objections: [L] is marked primarily AI-generated and is unreviewed, and the special ratios are not classified. First falsifiable step: instantiate the formal content law and decay certificate of [L] at weights $(1,-4,3)$. Claims: three rows in [knowledge.json](knowledge.json).

**Provenance and handoff.** Assigned bounded M2 question; owner @alephnan; scope: this directory; base `1be33fd53ea63f7f7a38b94f0451f272b2b13177` (started at `4228805`). Written by Claude Fable 5.2, effort max, with self-checks only. Requested: review of claim `DET-20261211.moving-pole-sixteenth`. Novelty is not claimed. It concerns two shifted constants, not the algebraic degree of $G$.
