# Power residues on a diagonal WZ path

Rafael Guevara requested best efforts toward transcendence of
Catalan's constant, with parallel research and submission of
useful results. This bounded round is 12 December 2026,
07:45–08:03 UTC and, after an interruption and Rafael's
continuation request, 15:56–16:38 UTC. Reserve the last
fifteen active minutes for checks.
OpenAI Codex GPT-6, effort not exposed. Branch
`research/PER-proposal-alephnan-20261212-power-residues`
started at canonical main
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`. On resumption a fresh
fetch and fast-forward put this branch on canonical main
`30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`. All earlier
PRs had closed, including #168 archived at
`89f1302622bba67e01e871b1722b31f5ebea519f`. Only this
directory is in scope. The five review handoffs remain with
independent reviewers. Use Python 3.10+ standard library only.

The [elliptic coverage test](https://github.com/alephnan/CatalanTranscendence/blob/920f20a369b83de7808a56617bd1af8b6377c3fc/approaches/periods/work/PER-proposal-alephnan-20261212-prime-carries/joint.md)
in #168, (17)–(22), represents simultaneous approximants to
$G/2,\pi^2/16$. Here the target is one system for **all**
$G^i$, including the quadratic question. The
[archived endpoint comparison](../../../enclosures/work/ENC-proposal-alephnan-20261211-wz-exceptional-indices/arithmetic.md)
of #118 and the [tensor powers](../../../determinants/work/DET-proposal-alephnan-20261128-tensor-rank/proof.md)
of #106 at `e9729e58665fd2c1043a27b47eae3f9f85f17e2d`
concern separate endpoints and
tests involving their reduced heights. Their arithmetic
conclusions and the unreviewed proposal #168 are comparisons
only. Use the published pair of Kh. Hessami Pilehrood and
T. Hessami Pilehrood directly and rederive all inputs.

Test a sum of diagonal rows. Use triangular interpolation in
a single rational increment to control changes of the entire
lattice at increasing degree. Check the true joint index
and the expense of each residue correction against the
analytic decay before any inference about powers. The
decision is whether an integer congruence test with a prescribed
modulus and cutoff at each scale, and no unknown digit
constants, survives for a growing number of powers. A lower
bound on actual coverage is a separate objective. No finite
exclusion searches or gated Taylor-lift hypotheses enter.
