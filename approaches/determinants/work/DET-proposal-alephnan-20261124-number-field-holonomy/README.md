# DET-proposal-alephnan-20261124-number-field-holonomy · Simultaneous real and dyadic approximants from the Catalan ODE

**Proved here.** A quadratic change of variable in Calegari–Dimitrov–Tang's
elliptic differential equation gives one explicit rational sequence $r_n$
with
$$
 G-r_n\sim (\pi^2/8)n2^{-n},\qquad v_2(r_n-\eta)=5n+O(\log n).
$$
Here $G=L(2,\chi_{-4})$ is the ordinary positive Catalan constant and
$\eta\in\mathbb Q_2$ is given by an explicit convergent series. The
calculation also gives the exact constants in the logarithmic asymptotic
proposed in 2013 for the original untransformed recurrence and corrects
the sign of the real $G$ term in the printed equation (5.10) of
arXiv:2510.04156v1 under its stated normalization. [Real connection, transfer and constants](real.md) · [Exact dyadic valuation](dyadic.md)

**Unconditional height constraint.** Two-sided approximation forces
the product of the reduced heights at any two large indices $m>n$ to
be at least $2^{6n-O(\log n)}$. In particular
$\liminf (\log H_n)/n\ge 3\log2-2>0$, and at most
$O_\epsilon(\log X)$ cutoffs up to $X$ can improve the exponent 3
by a fixed $\epsilon>0$ in the simultaneous subspace test.
[Height bounds and gap principle](odd.md)

**Conditional on algebraicity of $G$.** If $G$ has degree $d\ge2$,
let $e=1$ when $\eta$ satisfies its minimal polynomial and $e=0$
otherwise. For the rational norm $N_n={\rm Norm}(b_n+G a_n/2)$,
the two-place size $|N_n|_\infty |N_n|_2$ has exponential rate
$(3d-5e-1)\log 2$. In the unique borderline case $d=2,e=1$, its
size is polynomially small at every index. For all sufficiently large
prime cutoffs $n=p$, the odd reduced denominator of $N_p$ contains
$p^{2d}$. Across each three consecutive cutoffs its maximum grows at
least as $\exp((d/3-o(1))n)$. These odd factors constrain the quadratic
norm argument. Nothing in the proof establishes that $\eta$ is
algebraic or is a conjugate of $G$. [All embeddings and the quadratic boundary](dyadic.md) · [Prime bands and the distinct-target subspace test](odd.md)

## Record and source checks

Rafael Guevara (@alephnan) directed the investigation of the project goal.
OpenAI Codex derived the arguments, wrote the exact replay, and checked
the calculations in the authoring session. Model variant and effort
were not exposed to this worker. The 400-minute parent assignment
includes independent research paths. This writer used only
the directory named by the provisional result ID in the determinants
track. The base is 76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e.
The stopping condition was a two-place degree exclusion or a proved
norm estimate locating its remaining denominator obligation.

- Calegari, Dimitrov and Tang, arXiv:2510.04156v1 (5.9)–(5.11),
  supplies the homogeneous fundamental solutions, normalized inhomogeneous
  solution, and the explicitly printed dyadic convention. Its theorem
  about $\pi$ in §3.3 concerns a different, dihedral ODE; its
  local order-two monodromy hypothesis in Lemma 3.2 fails for the
  logarithmic singularity of $A$ in this elliptic system. The
  arguments here only use the displayed elliptic functions and ODE.
  The connection coefficient is evaluated from the Wronskian.
  [Primary PDF, pp. 12, 17](https://arxiv.org/pdf/2510.04156v1)
- Calegari's 2013 note proposes a simultaneous limit for the original
  recurrence and a numerical two-constant real asymptotic. His 2005
  Theorem 4.2 proves irrationality of the 2-adic Catalan value in its
  own normalization. This submission makes no new assertion about the
  sign convention relating all definitions of that value.
  [2013 note](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/) · [2005 paper](https://doi.org/10.1155/IMRN.2005.1235)
- The proofs identify the elliptic expansion, transfer theorem,
  subspace theorem, and their hypotheses at the point of use. The
  prime number theorem enters only the asymptotic band and height
  bounds. ENC-0001 at the base supplies the rational enclosures used
  in the finite checks. No GRH, period conjecture, or Lean result
  enters the proof. [ENC-0001](../../../enclosures/README.md)
- OpenAI's determinant irrationality argument uses the product formula
  at a rational value and a distinguished real determinant bound.
  This track follows the missing other-embedding estimate in a separate
  explicit coefficient family. PRs #10, #17, #25, #28 and #31 concern
  the prime pencil. PR #19 uses the Zudilin recurrence, and PRs #20,
  #21 and #23 track poles of the odd-square series and its corrections.
  No estimated quantity from those packages is an input. [OpenAI's source](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) · [PR #19](https://github.com/alephnan/CatalanTranscendence/pull/19) · [PR #31](https://github.com/alephnan/CatalanTranscendence/pull/31)

## Replay and adversarial checks

From the repository root, using Python 3.10 or later and its standard library:

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261124-number-field-holonomy/replay.py --check
~~~

The finite checks compare coefficients from the two ODE recurrences after
exact substitution, certify real error signs using a 512-term ENC-0001
interval, and compare the first 256 dyadic error valuations to the
defining dyadic series evaluated modulo a power of two beyond every
predicted valuation. They check 3,268 odd-prime residues and include
primitive linear polynomials in ascending order with heights, lengths
and positive dyadic enclosures at six sample cutoffs. At $n=256$ the
reduced denominator already has 1,457 bits. These are author checks,
separate from the analytic all-index proofs. Linux, CPython 3.12.14.
[Exact output](certificate.txt) · [Replay](replay.py)

## First remaining obligation and integration

For the distinct-local-target theorem, a reduced-height subsequence
$H_n\le 2^{(3-\epsilon)n}$ for fixed $\epsilon>0$ would imply at
least one local target is transcendental. Investigate the exceptional
residues with $a_{n-p}=0\bmod p$ and the odd common content when
reducing $r_n$. For the conditional matching quadratic case, any
odd-denominator gain must also overcome the three-cutoff obstruction
and the explicit prime-cutoff factor. The unmatched quadratic and
every higher degree remain open. No bounded-height experiment suffices
to conclude the main question.

Requested admission is scoped mathematical review. Proposed registry
entry is the real sign and two convergence rates, exact dyadic valuation,
conditional norm rate and prime-band obstruction in this single ODE
family. Credit Calegari for the original recurrences and question,
Calegari–Dimitrov–Tang for the connection setup, and Rafael Guevara for
directing the project. These results introduce no shared-code changes
or external notices. Acceptance and merge are the maintainer's decision.
