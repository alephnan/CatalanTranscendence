# DET-proposal-alephnan-20261211-quarter-shift · Signed quarter shifts

For Catalan's constant $G=L(2,\chi_{-4})$ the irrationality bounds **proved here** cover eight numbers $G\pm c\pi^2$ (target M2, rung affected **none**, independent review pending).

**Statement and predecessor.** For both signs, every sufficiently large positive integer $q$ and every $p\in\mathbb Z$ satisfy $|G\pm c\pi^2-p/q|>q^{-M}$.

| $c$ | $M$ | Certified margin $D-L$ |
| --- | --- | --- |
| $1/48$ | 209.4 | 0.03411 |
| $13/144$ | 107.4 | 0.06773 |
| $1/16$ | 115.5 | 0.06372 |
| $5/48$ | 17.57 | 0.43187 |

[Litsey v1, Theorem 1.3(i)](https://hexagonmath.org/pdf/2612.00901v1#page=2) states bounds of 247.841 and 18.856 for rows two and four after scaling. [#124, Theorem A and §6](../DET-proposal-alephnan-20261211-moving-pole-slopes/proof.md) at `911a02b79f7af729b75ed60541571262508b1b17` gives 211.858 conditionally for row three and reports a negative search margin for row one.

**Decision changed.** A negative integral shift of the quarter progression delays the first positive prime hit. [The proof](proof.md) accounts for negative hits and [the contour estimate](field.md) charges the extra sites between integer nodes. This adds the $1/48$ pair to the lines offered for review. Section 3.4 classifies **all** rational weight ratios with three active poles at the first three parameter choices for these estimates. A further slope needs changed parameters or estimates. M2 requires all rational slopes. The theorem makes no assertion about the algebraic degree of $G$.

**Dependencies and evidence.** Litsey's unreviewed method is credited in §4. We rederive the needed steps. The arithmetic input is the fixed-modulus prime number theorem. From this directory, with standard Python (tested on 3.14.7), run

```sh
python3 -B replay.py
python3 -B finite.py
python3 -B finite.py --details
python3 -B finite.py --deletions
```

Compare [rate certificates](output.txt) and [finite checks](finite.txt). The third command emits the exact records. Of 24 primitive determinants one has a negative finite margin. All 394 valuation bounds hold. The fourth command checks nonvanishing and valuations for all 256 allowed minors at the two smaller sizes.

**Challenge and handoff.** Review the signed congruence in §3.1 and the free arc and site cost in [field.md](field.md) first. Rafael Guevara assigned the research. Codex (GPT-6, effort not exposed) wrote and self-checked this directory on `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Scoped incorporation of the [claims](knowledge.json) is requested after independent review.
