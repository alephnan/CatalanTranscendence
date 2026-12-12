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

## Shared proof sections

The original proof edition was
`8a2b74e1336228a5c0c53a67f8fc015269a4eae4` by the Codex author
team. The citation pass at `248e184546c90bd3e74931ab2b95e3f09cbb82ab`
identified six uses within this manuscript. A squash omits both
commits from the ancestry of main. The coordinator checked the
following sources against the original edition on December 12.

* All three proofs use only the first two lines of
  [`DET-20261212.odd-trace-controls`](output.txt). These are
  the 97 residues of [the finite lemma](controls.md#1-finite-determinant-lemma).
  The [two lines archived for `DET-20261212.odd-volume-checks`](https://github.com/alephnan/CatalanTranscendence/blob/012350bab21b13717b86481989ee5a0f6fe0f7df/docs/knowledge/inputs/DET-proposal-alephnan-20261212-odd-volume/output.txt#L1-L2)
  at `012350bab21b13717b86481989ee5a0f6fe0f7df` match byte for byte.
  Other lines differ. [Our computation](matrix.py) proves this finite
  input again. Both certificates await independent review.
* `DET-20261212.odd-trace-heights` and `DET-20261212.odd-single`
  share [(1)–(4), §§3–4](proof.md) with `DET-20261212.odd-trace`.
  These sections give the three prime bands and the common
  coordinate divisor. The original and current Git blob is
  `cdb5c8144be37b6d29d6ac434b3d3cad291fa5e3`.
* For (21)–(22), `DET-20261212.odd-single` also shares the
  [rank argument in §1](span.md) with `DET-20261212.odd-trace-heights`
  (blob `60335f0cc64cf1e2cac4aa5252b2da97b7132dba`) and uses
  [the clearing factor in §1](heights.md). It does not assume
  the existence of simultaneous bounded inputs in (18).

Each shared section is a direct source for every claim that uses
it. When revising one, recheck all claims listed here. A lookup
by dependency ID alone misses the shared sections. All mathematical
statements, evidence labels and rungs are unchanged.
