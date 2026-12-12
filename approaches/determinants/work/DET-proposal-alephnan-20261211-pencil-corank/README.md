# DET-proposal-alephnan-20261211-pencil-corank

**Proved here.** For every complex input the mixed-moment pencil for Catalan’s constant $G=L(2,\chi_{-4})$ has corank at most two, a structural result for M1 with rung **none**.

For integers $n\ge1$, $b,q,g,h\ge0$, $2g<n$, use the rational pencil [(3)](proof.md). At each input some minor survives after an integral row subtraction and at most two row and column deletions. The retained rows can include all $g$ pure rows. The deleted sets may depend on the input. The [proof](proof.md) constructs a Wronskian and treats zero companion polynomial, deficient degrees and all three finite singularities separately. The full determinant can vanish even for $n=1$.

**Conditional transfer.** [Litsey G239, Proposition 2.1, §4 and Remark 1.2](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) uses a prime dilation and seed computations for full determinants. [The transfer](transfer.md) proves the same exponent criterion with minors under explicit local arithmetic, common arc and weighted inverse-kernel hypotheses. It accounts for arbitrary column deletions and explains why the pure rows matter. The stride-four rate check recovers the source threshold. A stride-32 attempt can omit the degree-1687 seed computation if it verifies these other inputs. No new numerical bound on $G$ is asserted.

**Checks.** Pinned source statements and translations are identified in the notes. The rank proof is self-contained. The source estimates used for the transfer remain hypotheses. No Lean build or independent review here. Author checks with Python 3.14.7, standard library, from the repository root covered 360 small pencils, two exact Wronskians at singular inputs and 469 signed minor identities ([output](output.txt)).

```sh
python3 -B approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/check.py
python3 -B scripts/verify.py
python3 -B scripts/knowledge.py check --base fe3b5abcf1024f6a8de7fff023a392ad07505226 --pins
```

**Handoff.** Rafael Guevara (@alephnan) assigned work on Catalan’s constant. Codex (GPT-6, effort not exposed) developed this determinant-track argument on base `fe3b5abcf1024f6a8de7fff023a392ad07505226` using the mixed moments of OpenAI and Litsey. Incorporation requested for [the two claims](knowledge.json), subject to review.
