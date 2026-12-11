# Verification and handoff

**Reviewed source.** Canonical main c649041dd2d6aa77df1a6449609fa6e38ba6243d. The private repository was read through the authenticated GitHub connector and cloned directly into an isolated workspace. The local branch is review/PER-proposal-alephnan-20261208-endpoint-lift-audit. The original registry, log, ledger, sources and shared code are unchanged. The only repository changes are in this provisional work directory.

**Environment.** Linux, CPython 3.12.14, Git 2.56.1, standard library. The coordinator was the sole writer. Eight read-only research agents participated across two stages and follow-up checks. The review receipt names the three separate source reviewers. The height argument was developed by reflection_obstruction, checked independently of its derivation by derivative_challenge and the coordinator, and read by pole_obstruction. The leading-column argument was developed by pole_obstruction, with interpolation and collision checks by pole_challenge and the coordinator. coset_construction investigated explicit representatives. All are same-family Codex agents. These checks are advisory. The maintainer decision is pending.

Run from the repository root.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261208-endpoint-lift-audit/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/replay.py
python -B approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_low_contact.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_cyclotomic.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_reflected_contact.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_odd_square_fibers.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/replay.py
~~~

**Finite certificate.** The dedicated [replay](replay.py) constructs genuine integer mixed forms from rational Taylor coefficients and imposes the exact endpoint \(S_j\) by a multiple of \(u^M\). The endpoint polynomials are primitive, positive-leading, degree \(m\), height 1 and coefficient length 3. In ascending powers their nonzero coefficients are 1 at \(0,m/2,m\), and \(1<S_j(G)<3\). The proof heights measure the complete form in \(y,X\). The checks exercise divided derivatives when the prime is smaller than the full degree, the first surviving top coefficient, and the individual signed section sums. A modulo-529 control shows why the prime-square collision count in the support proof is needed. The scale illustrations are rounded numerical comparisons of explicit expressions. [Saved replay output](output.txt)

The repository baseline passes its 16 tests and reproduces all 3,617 saved finite cases. All listed package replays exited zero. High-power forms reproduced its saved output. Short lifts checked 105 conformal identities, 110 scalar minors and 1,890 centered coefficients. Endpoint characters checked 78 exact Gram minima, 100 rational boundary bounds and four finite degree-profile witnesses. The reflection replay checked 2,016 centered entries and both finite cutoffs. The odd-square replay checked its higher-pole controls and finite lift. Free Taylor jets checked 4,198 genuine coefficient valuations. The baseline resolved 2,002 local Markdown links in the unmodified canonical tree and 2,029 after adding this package.

The mathematical evidence for the two infinite obstructions consists of the arguments in [the height proof](height.md) and [the support proof](top-column.md). The replay checks identities and profiles used to challenge those arguments. Source review evidence is recorded in the [review receipt](review.md).
