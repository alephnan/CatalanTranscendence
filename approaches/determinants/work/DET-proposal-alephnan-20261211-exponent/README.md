# DET-proposal-alephnan-20261211-exponent · A larger disk for the G239 determinant

**Conditional** on Litsey's G239 arithmetic, contour, common-arc kernel and curve estimates, the irrationality exponent of Catalan's constant $G=L(2,\chi_{-4})$ is at most $238.45$ (target M1, unconditional rung **none**).

**Rate and decision.** [The proof](proof.md) enlarges the disk at $G$ from radius $e^{-265.483N}$ to $e^{-264.383N}$, losing at most $0.113$ in the decay exponent per $N^2$. At the same degree and after clearing and primitive normalization, the remaining gap is $58.487231$. Thus for every integer $a$ and every sufficiently large positive integer $b$, $|G-a/b|>b^{-238.45}$ under the stated hypotheses.

[Litsey's Theorem 1.1 and Remark 1.2](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) give $238.9791$ at stride four and report $238.5225$ at stride 32. Rafael's M1 program can test a stronger estimate at stride four by bounding alternating minors of the integral kernel. This permits zeros on the enlarged disk and retains the original arithmetic. No algebraic degree is excluded.

**Challenge.** The smaller source disk alone would allow a loss of $58.025$. The argument uses separate alternation extending to infinity in one variable and to a disk of harmonicity in the other. The [finite certificate](certificate.md) bounds the relevant sheets throughout those disks and verifies every pair of critical arcs. The first obligation is an independent audit of the intermediate source estimates on the same weight arc and of the transfer to the normalized rates. The inputs and this derivation are unreviewed here.

**Reproduction.** Run from the repository root with Python 3.10+ using its standard library, tested on 3.14.7.

~~~sh
python3 -B approaches/determinants/work/DET-proposal-alephnan-20261211-exponent/replay.py
python3 -B scripts/verify.py
python3 -B scripts/knowledge.py check --base fe3b5abcf1024f6a8de7fff023a392ad07505226 --pins
~~~

[Saved replay](replay.txt). The optional `--source PATH` check used the two pinned upstream files identified in the certificate. Source statements were inspected. No local Lean build, axiom audit or comparator run.

**Handoff.** Rafael Guevara assigned the research goal. OpenAI Codex (GPT-6, effort not exposed) produced this author self-check at base `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Scoped incorporation of [the conditional claim](knowledge.json) is requested.
