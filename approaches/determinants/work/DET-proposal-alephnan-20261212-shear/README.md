# DET-proposal-alephnan-20261212-shear · The Catalan moment input under continuation

**Obstructed.** No flat symmetry of the four-component system
identifies the two marked subspaces at Catalan's constant
$G=L(2,\chi_{-4})$ with their counterparts at a hypothetical
quadratic conjugate $r-G$, so the M3 target remains open and the
attained rung is none.

**Decision.** A second copy of the physical decay would double
the normalized margin in the quadratic resultant test. Stop looking
for that copy via this symmetry. [The proof](proof.md) gives three
results.

1. In ranks four and five a complex-linear horizontal automorphism
   on any finite cover carrying both indicated subspaces to their
   counterparts preserves the input offset. Rank five allows
   moving a fixed offset between the two marks. Rank four cannot
   move zero to a nonzero real offset even with independent choices
   of paths or antilinear maps.
2. On a common cover, one monodromy word recovers the simultaneous
   shear on tensor products, duals, sums and invariant subquotients,
   with the semisimple twists specified in §5. No complex-linear
   horizontal automorphism can reverse its nontrivial action.
3. Two meromorphic substitutions on a compact connected curve
   yielding equivalent pullbacks of the original system after
   finite restriction coincide.

**Challenge.** One flag alone can move, and independent paths
can create imaginary offsets. The next obligation is an actual
estimate at $r-G$ on unbounded indices. A determinant identity
without a flat map remains possible.

**Evidence.** [Section 8](proof.md) pins the unreviewed predecessors,
particularly the rank-four moments of #143 §2 at bf47867 and
rank-five moments of #144 (M2)–(M6) at 1c1ba49. All formulas used
here are rederived. [Three primitive controls](controls.md) test
the rate comparison at $n=6,12,18$. The [replay](replay.py)
also checks both ranks, 12,120 chart coefficients and 2,717
column differences. From this directory run

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~

**Handoff.** OpenAI Codex GPT-6, effort not exposed, for Rafael
Guevara's [assignment](scope.md). CPython 3.14.7 on Linux,
standard library. Author checks and same-family discussion only.
Request incorporation of the three [claims](knowledge.json)
after review.
