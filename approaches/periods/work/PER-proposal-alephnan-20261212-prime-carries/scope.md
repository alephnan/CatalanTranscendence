# Chebyshev corrections by every prime power

Rafael Guevara requested a parallel best effort toward transcendence. This
bounded question concerns M2, the irrationality of
$G/2+r\pi^2/32$ for every rational $r$. OpenAI Codex GPT-6,
effort not exposed. Session 12 December 2026, 07:16–08:16 UTC,
reserve 08:01 onward for verification. Branch
`research/PER-proposal-alephnan-20261212-prime-carries` on fresh
canonical main `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
Other reviewers still own the five priority handoffs.

The Fricke moments of [#160](https://github.com/alephnan/CatalanTranscendence/blob/826738db8eb238961631ff70666bcc15f119d042/approaches/periods/work/PER-proposal-alephnan-20261212-cubic-transfer/moments.md)
at (M1)–(M2) supply a raw scalar recurrence. Its lattice
argument leaves projected nonvanishing open. A previous local
power-of-a-prime correction in `/tmp/catalan-fricke-stop-1212/cheb-stop.md`
still left lower-order denominators. Through #164 none of the
other proposals addresses the exact small positive combination
of all these Chebyshev moments. Treat all manuscript findings as
unreviewed comparisons. Work from first principles.

Use a separate pivot at each prime power. First test if the
primitive real value after clearing tends to zero through nonzero
values. Quantify how many final digits require correction. Compare
at three or more sizes, using Python 3.10+ standard library. In
particular test for compression of the small-prime contribution
or relations supported on large degrees with signed control. A
standalone result needs to change the arithmetic decision. If
unsuccessful, stop the design locally.

## Decision after the rate check

The first filter alone gave only bounded values. Exact jumps
and the simultaneous representation changed the decision.
The same coefficients can serve both real errors and realize
every integral point of a prescribed strip using an explicit
digit bound. This led to (17)–(22). The tests for $k$ are
representations of the congruence target, with no polynomial
exclusion search. The expansion to the joint test was kept in
this package because it uses the same moments, correction
algorithm and numerical certificate. No equation in #165 or
#166, which concern signed determinant roots, enters this proof.

The local correction attempt mentioned above tried only the
largest prime power per prime with a fixed smoothing factor.
At the sampled sizes 64, 144, 256 the remaining numbers of
prime defects were 3, 4, 5. The new algorithm handles every
jump, with a second one after the power when required. This
historical comparison motivates the question and supplies
no evidence for the claims.
