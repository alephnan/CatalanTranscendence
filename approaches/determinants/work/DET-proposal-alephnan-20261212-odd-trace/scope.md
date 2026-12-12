# DET-proposal-alephnan-20261212-odd-trace

Rafael Guevara (@alephnan) requested research toward
transcendence. The coordinator assigned a further test of
the universal odd divisor when the two graph inputs obey
simultaneous trace conditions. OpenAI Codex (GPT-6, effort
not exposed) is the sole writer on
`research/DET-proposal-alephnan-20261212-odd-trace`.
December 12, 2026 UTC, within the 07:43–08:43 round, final
fifteen minutes reserved for verification and handoff.
Local contribution, coordinator handles publication.
Standard library Python only, replayed with Python 3.14.7. The priority queue still
needs independent readers.

Initial canonical main
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`. The dedicated
checkout was clean after local rate tests before reserving
this branch. Fast-forwarded before packaging to canonical
`481d5e651b35012f9e2b57b7f858df8122108ae9`.
At final verification the checkout was fast-forwarded again
to canonical base `07bf3a0df7cd13e8e7e6860fca3ecda2214bab9a`.
The overlap check included open #163–#170 at initial comparison
and the final archives of #159, #164 and #170. Those use
split pencils or a model. The signed determinant cost
in #167 also concerns a different object.

## Decision and comparison

Can the exact trace constraints increase the universal odd
divisor from $10/3$ toward the proposed $3.63$ cap per $n$?
Check the local pairing rank against the number of constraints,
then aggregate the exceptional primes. The point of a negative
answer is to stop that specific divisibility test across the
whole class of sublinear shift orders.

[#169, Theorem 2](https://github.com/alephnan/CatalanTranscendence/blob/b97a1353d556729c83e149b970a66641c19e3021/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/proof.md)
at `b97a1353d556729c83e149b970a66641c19e3021` gives a comparison
under separate linear conditions only. The designated consumer
is `DET-proposal-alephnan-20261212-signed-shifts`, concurrent
local revision `d3c0fc96a9fae5e42ced03c18ec27bdefdf54eec`,
proof §§2 and 5, design II with its optional comparison
between two sizes. Its opposite input $b'$ is $u$ here, while
its $D_0=-D$ yields the same equations. The trace list in (4)
here is indexed by $e=2d$ for that design. Both comparisons
are unreviewed. Neither is a hypothesis of this proof.

A same-family colleague checked the moment lemma, coupled
construction and exceptional-prime argument in draft. This
was advisory. All replays by the author are self-checks.
The extension to bounded inputs keeps both graphs at
explicit exponential heights and obtains the dyadic bounds
by scaling. The missing issue is a nonzero pairing with
the small real errors of the proposed design. The new height
and span arguments, the single-pair argument and the version
of the moment lemma with a shorter low interval only have
author self-checks. The single-pair result tests the further
possibility that the gcd rate could underestimate the smallest
attainable positive odd scalar in design II. Its witnesses
meet the trace and graph conditions with unrestricted heights.
They need not be among the witnesses with bounds (18).

The proof and replay inputs within this package are pinned
at `8a2b74e1336228a5c0c53a67f8fc015269a4eae4`. The finite
input used by the theorems is exactly the 97 determinant
residues on lines 1–2 of [the replay output](output.txt),
supported by [the determinant computation](matrix.py).
These are part of the submitted proof and await review
with it. If the package is later squashed, the steward
can compare the pinned files with the archive and repin to
canonical history as in the knowledge-index instructions.
