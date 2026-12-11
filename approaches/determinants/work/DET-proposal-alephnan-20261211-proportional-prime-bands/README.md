# Fifth powers in the shifted Hermite–Padé specialization gcd

**Proved here.** Any shifted Hermite–Padé quadratic for Catalan's constant on a subsequence beating the all-degree height cutoff by a fixed exponential margin requires fifth powers in its actual three-coefficient gcd with logarithmic prime mass exceeding \(0.974200702565\ldots n\) by a fixed margin. At the exact-degree-two cutoff the corresponding threshold is \(0.468934196941\ldots n\). No project rung changes.

For the positive-leading primitive endpoint \(P_n\), let \(H_n=\|P_n\|_1\), let \(d_n\) be the raw specialization gcd, and let \(M_j\) sum \(\log p\) over the specified prime bands where \(p^j\mid d_n\). On quadratic endpoints,
\[
       \log H_n+M_5+M_6\ge(3.969467427624\ldots-o(1))n.
\]
Using the constant and linear evaluations, the proof decides divisibility of the full gcd by each of the powers from \(p\) through \(p^6\). It tracks the actual quadratic coefficient through specialization. On linear degree drops, \(M_3+M_4\) replaces \(M_5+M_6\). The prime bands, quantifiers, and a bound on the part of \(d_n\) supported in these bands are in [the proof](proof.md). [Fixed-band filtration](filtration.md) · [Upper-half identity](odd.md)

**Conditional.** The degree implications use #38's nonvanishing and #95's normalized real rate. Whether the primitive height reaches either strict cutoff remains open. The three alternatives, dependencies and review status are in [the route comparison](comparison.md).

**Finite certificate.** Exact elimination checks 196 rational determinants via modular residues. Three complete integer solves include \(d_{44}=2^{43}\cdot5\cdot17\), with primitive valuations \((0,1,3)\) at 17. An independently structured local solve reproduces that valuation. [Saved output](output.txt) · [Integer witnesses and value intervals](witnesses.json)

Run from the repository root on Python 3.10 or later.

```sh
d=approaches/determinants/work/DET-proposal-alephnan-20261211-proportional-prime-bands
python -B scripts/verify.py
python -B "$d/replay.py"
```

Rafael Guevara directed the assignment. One OpenAI Codex writer and eight same-family research readers contributed. The local proposal is based on `569e5fa33e1a4afba0a98fa384bffe916f0a7030`. The remaining weighted estimate and admission decision are open. [Evidence and attribution](comparison.md) · [Revision-bound advisory reviews](review.md)
