# PER-proposal-alephnan-20261212-euler-hankel

Rafael Guevara directed the investigation toward transcendence.
The assigned comparison is arithmetic for series taking powers of
Catalan's constant. The local exploration started at
`fe3b5abcf1024f6a8de7fff023a392ad07505226`. This contribution has
its own fresh checkout of canonical main
`fd059ce44a659a3534cee72f44313c5d7bedd99c`, after #132 landed.
OpenAI Codex (GPT-6, effort not exposed) is the sole writer here.
Round 02:18–03:18 UTC on 12 December 2026 with checks from 03:03.
After the specialization calculation the lead authorized a bounded
extension of checks and handoff to 03:25 UTC.
The five priority proofs await independent reviewers.

The question is whether one determinant can use arbitrarily many
Euler derivatives of a **single** trace series with the same prefix
denominator rate as the underlying series, while retaining a small
analytic value and removing the first derivative constant at the
point of interest. A remaining harmonic sum, an identically vanishing
determinant or a gain limited to a fixed small size would stop this
test. Estimating the specialization cost decides which bound, if any,
one may carry from the origin to the value. The last test is the
ratio of the two rational coefficients, which controls the effect
of common numerator cancellation.

[PER-20261211.trace-series](../PER-proposal-alephnan-20261211-trace-series/proof.md),
§2, and [PER-20261211.joint-traces](../PER-proposal-alephnan-20261211-trace-series/joint.md),
(9), at `466d07612b41826fda7f069b4fe25056935850b8` are unreviewed
predecessors. We rederive all needed inputs. The first gives a
harmonic cost for ordinary powers and the second uses different
delays for different factors. [#133](../PER-proposal-alephnan-20261211-frobenius-filtration/README.md)
concerns a Taylor determinant of the Legendre equation.
[#141](../PER-proposal-alephnan-20261212-binomial/README.md) concerns
ordinary moments in an interval model and denominators after
specialization. No implication of those estimates is required here.
The comparison included the open proposals #128–145 before the
main refresh. There is no short-lift hypothesis or conditional
endpoint multiplicity statement.

The certificate tests exact rational Taylor coefficients and a
finite range of reductions of the coefficient of $G$. A separate
proof uses the certified pole reductions for all sizes of an
unbounded subsequence. The investigation does not
search for polynomials vanishing at $G$. The mathematical claims
are proposed for scoped incorporation, with rung unchanged.

The 03:02 and 03:16 UTC refreshes confirmed the same canonical main.
The remaining open PRs #138 and #143–147 concern mixed moments,
trigamma poles, transport in that system, or a joint minor bound for
short approximants. Their inputs and rates concern different
families from the Euler minors of this trace.
