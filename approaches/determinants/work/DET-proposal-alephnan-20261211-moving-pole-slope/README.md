# DET-proposal-alephnan-20261211-moving-pole-slope · Moving-pole weights $(1,-4,3)$ give $G\pm\pi^2/16\notin\mathbb Q$, conditionally

**Conditional.** Assuming the general theorems and one tabulated decay certificate of Litsey's moving-pole preprint, $G-\pi^2/16$ and $G+\pi^2/16$ are irrational, where $G$ is Catalan's constant, with irrationality exponent at most $211.858$. The target is M2. The attained rung is **none**: two rational slopes join the four known ones, and independence needs all of them.

**Statement and predecessor.** Simple poles at $1/4,1/2,1$ with weights $(1,-4,3)$ give $\xi=8G-\pi^2/2$. With $3/4$ in place of $1/4$ they give $-8G-\pi^2/2$. The source's Theorem 1.3(i) has the slopes $\pm5/48$ and $\pm13/144$ only ([Litsey-moving.catalan-lines](../../../../BIBLIOGRAPHY.md), Hexagon 2612.00901v1). The new weights use its Theorems 3.2, 4.1 and 4.6, Corollary 7.3, Remark 6.2 and Table 9, line 10. [Rate check and proof note](note.md)

**Decision changed.** A proposal for the slopes $\pm1/16$ is now a known conditional case. The nearest candidates are the slopes $\pm1/48$ from the weights $(1,-3,2)$, which miss by $0.0225$ on the tabulated energy lines. Generic weights miss by $0.114$, so the tabulated lines do not give M2.

**Dependencies and evidence.** The denominator constant is an exact rational computed here: $\Lambda=91869360949980329572733/25758123109952038041600=3.566617\ldots$ against the source's $D_0=3.60144389303$. The decay constants are copied from the source, not recomputed. Python 3.13.18, standard library, two minutes.

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261211-moving-pole-slope/replay.py --check
~~~

**Finite certificate.** The same code reproduces 15 exact rationals of the source's Table 4, including both published conductor-four lines. A separate finite test compares the bound with actual determinants at $r=8,12,16$ and finds no violation at 59 primes. [Script](replay.py) · [Output](output.txt) · [Exploratory grid](grid.txt)

**Challenge and limit.** The attack was on transferring the source's denominator bound to unlisted weights: the note re-derives bound (ii), and the finite test exercises it on the new weights. The remaining objection is external. The source is two days old and was read through a text extraction, its Lean formalization was not replayed, and a reader should confirm that Corollary 7.3 puts no condition on the weights. First next step: compute $D_0$ for speeds tuned to $(1,-4,3)$ and to $(1,-3,2)$. The adjacent [claim record](knowledge.json) is `DET-20261211.moving-pole-slope`.

**Provenance and handoff.** Rafael Guevara (@alephnan) gave an open assignment on 11 December 2026. An AI assistant (Claude, Anthropic) chose the first M2 question of AGENTS.md. The client does not allow recording the model identifier or effort. The write scope is this directory, on base `1be33fd53ea63f7f7a38b94f0451f272b2b13177`. Requested admission: scoped incorporation as a conditional result, pending an independent review.
