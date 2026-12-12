# Scope of the positive-grid test

The coordinator assigned this worker to test shifts in the signed
Löwner family for Catalan's constant, as part of Rafael Guevara's
request for a team effort. The selected specialization has **no**
negative nodes. It gives an invertible diagonal slope and permits
ordinary shifts. The target is M3, the attained rung **none**.

The provisional ID is `DET-proposal-alephnan-20261212-signed-shifts`,
with branch `research/DET-proposal-alephnan-20261212-signed-shifts`.
Only that directory under `approaches/determinants/work/` is
assigned. Canonical main was fetched at
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b` and checked out in a
fresh clone. The coordinator handles publication. Budget
07:29–08:29 UTC on 12 December 2026, final 15 minutes for checks.
OpenAI Codex (GPT-6, effort not exposed) developed the proofs and
replays. The priority queue still requires independent readers.

## Decision and controls

Can subexponential-height operators give a positive **linear**
number of independent tests on actual constrained pairs, and can
a nonzero pairing alone then refute a proposed quadratic?
The first falsifiers are a nonpositive weighted volume margin, a
leading rank loss in the shift family, or failure of integer
normalization after imposing trace. Stop locally if there is no
positive threshold or no difference from the predecessors.

The open-PR comparison included #138, #143–144, #147, #151–152
and #154–170. The following are comparisons with submitted,
unreviewed claims. Every estimate needed here is proved in this
package.

* [#152 at 22c3d8c, §1](https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md)
  uses differential operators on a different split pencil on a
  set of primes. In units of its matrix size $58N$, the first
  operator count there is asymptotic to $1/2900$ times the size,
  with decay exponent $1/464$. Here the first design has count
  $1/80$ times the size and decay exponent one at all large sizes.
  The present column pairs may have powers of two in their
  denominators. An individual row error can grow exponentially.
* [#163 at 367daea, §2](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/proof.md)
  uses negative and nonnegative labels to test a common
  polynomial. Here the two-place lattice calculation uses the
  nonnegative grid, with an asymmetric budget between the two
  sides. The real estimate adapts the energy comparison in
  its analytic §§2–4. The mismatch $F(\eta)\ne0$ is an explicit
  hypothesis when used.
* [#166 at 2a9f043, (25)–(31)](https://github.com/alephnan/CatalanTranscendence/blob/2a9f043f533d9b3adff410f3d555b2a67b6ea258/approaches/determinants/work/DET-proposal-alephnan-20261212-dyadic-slopes/operators.md)
  gives rank bounds for polynomial weights. We reproduce its
  eigenbasis estimate on the nonnegative grid and add a second
  operator, the ordinary shift. Taking both orders proportional
  to $\sqrt n$ yields linear dimension at log norm $o(n)$.
  The replay adapts the recurrence, enclosure and basis code
  from that package.
* [#164 at accbb67, §3](https://github.com/alephnan/CatalanTranscendence/blob/accbb67ecf1689c58fb367c579d021370250397f/approaches/determinants/work/DET-proposal-alephnan-20261212-prefix-trace/proof.md)
  uses a small-relation quotient for prefixes of the split
  moment system. We apply the counting argument to all three
  concatenated pairing outputs on the present grid.
* [#169 at 9d7ea02, Theorems 1 and 2](https://github.com/alephnan/CatalanTranscendence/blob/9d7ea026d398450c1a40a82e6aa60d4229e0aa1e/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/proof.md)
  gives the sharp odd charge and universal divisor on the
  nonnegative graph. The odd upper charge (L3) is rederived
  here. The second example in [the auxiliary test](relations.md)
  explicitly assumes a common odd divisor of rate $5/3$.
  The individual input divisibility in that submission concerns
  $D_0$-compatible pairs. A common pairing divisor alone would
  not give the claimed height reduction on the trace.
* [#170 at 7f27f5b, relation estimates](https://github.com/alephnan/CatalanTranscendence/blob/7f27f5bb0d16d17d7e3ada68346e711757a0bfe4/approaches/determinants/work/DET-proposal-alephnan-20261212-stable-graph/relations.md)
  controls relations on the split graph. Here the inputs to
  the relation estimate are three arrays of products.

No historical priority or independent review is claimed.
