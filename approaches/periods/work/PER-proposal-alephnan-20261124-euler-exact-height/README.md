# How large are Catalan's reduced Euler products?

For a complete cutoff at the odd primes $p\le x$, write the product for $G=L(2,\chi_{-4})$ as a fraction $a_x/b_x$ in lowest terms. **Both $\log a_x$ and $\log b_x$ are $2x+o(x)$.** Reduction loses only $o(x)$ of logarithmic height. Even choosing either sign separately at every prime and cutoff cannot change that leading constant. The proof says *why*: there is one set of all but $o(\pi(x))$ numerator primes whose squares survive **every** sign assignment.

| Scope | Result and evidence |
| --- | --- |
| Complete cutoffs | **Proved here from published inputs.** The exact height law above is unconditional. The collision lemma also applies to any fixed finite menu of integer polynomials of degree at most two with nonzero constant terms and nonzero chosen evaluations. |
| Fixed polynomial combinations | **Proved here.** At aligned cutoffs the log denominator is at least $2hx-o(x)$ for a nonzero value of a fixed polynomial whose lowest monomials have degree $h\ge1$. Section 4 gives a band-by-band bound at different proportional cutoffs. In particular $2R_{2x}-R_x$ still costs at least $2x-o(x)$ in log denominator. |
| Accuracy at exceptional cutoffs | **Proved here, as a necessary condition only.** For fixed signs and a fixed real target, successive prime cutoffs with error at most $b_x^{-\mu}$, $\mu>0$, have ratio of cutoffs at least $1+\mu$ in the limit inferior. There can be at most $O_\mu(\log X)$ of them up to $X$. Whether a sufficiently accurate sparse subsequence exists for $G$ is **open**. |

[Proof and exact quantifiers](proof.md) · [Replay](replay.py) · [Finite certificate](certificate.txt)

### Assignment and review status

- **ID / track:** `PER-proposal-alephnan-20261124-euler-exact-height`, periods, 2026-11-24 UTC. The existing assignment and its PR are the reservation. Base: `a59b9c57f13ff8989510f88c367e0181a1ec88d5`. The four new files in this directory are the entire change; no shared files or policies change.
- **Question:** How much leading height can cancellation remove in a complete Euler cutoff? First falsification test: allow both signs in every denominator and measure the collision set rather than inferring it from one sign sequence. A 60-minute foreground cap, with time reserved for verification; stop at a proof, counterexample or explicit gap. The PR records the submitted head.
- **Credit and independence:** Rafael Guevara (@alephnan) directed this contribution. OpenAI AI research assistants supplied the initial fixed-modulus argument and its preliminary check. The authoring worker rederived the collision bound, checked the sources, extended it to several cutoff scales, isolated the residual gcd, and wrote and ran the replay. Dispatch selected GPT-6.2 Astra, maximum reasoning effort; the exact backend build is not independently exposed. These are AI-assisted proof and reproducibility checks, not independent human approval. Mathematical admission and merging remain with Rafael.

### Inputs and overlap

1. **Source statement checked:** [Duke–Friedlander–Iwaniec, *Annals of Mathematics* 141 (1995), 423–441](https://annals.math.princeton.edu/1995/141-2/p08) establishes equidistribution of the roots of a fixed irreducible quadratic of negative discriminant as prime moduli vary. [Iwaniec's §7 theorem, p. 20](https://www.ias.edu/sites/default/files/video/ams/2001/Automorphic%20Forms/AutomorphicForms-Spectral_Theory_of_Automorphic_Forms_and_Analytic_Number_Theory-Iwaniec.pdf#page=20) supplies the precise normalization used in (1); [Tóth's published extension](https://academic.oup.com/imrn/article-abstract/2000/14/719/667937) and [his Theorem 6.1.3](https://real-d.mtak.hu/1120/7/dc_1553_18_doktori_mu.pdf) cover nonsquare positive discriminant for the optional broader menu. The Catalan proof needs DFI, not the positive-discriminant extension. Neither monicity nor fundamental discriminant is a hypothesis of the quoted formulation. No spectral proof was reverified here.
2. **Source statement checked:** the prime number theorem for a **fixed** modulus and a coprime residue [Kedlaya, *Notes on analytic number theory*, Theorem 5.10](https://kskedlaya.org/ant/chapter-5.html). No uniform estimate as the auxiliary modulus grows is imported. The identity with $G$ is the absolutely convergent Dirichlet series and Euler product at $s=2$ for the real odd character of conductor four; see [NIST DLMF 25.15.1–2](https://dlmf.nist.gov/25.15).
3. **Repository predecessor:** [PR #14](https://github.com/alephnan/CatalanTranscendence/pull/14), `PER-proposal-alephnan-20261122-beta-grh`, submitted head `197485b204f1210b8e10878d62db4da1871cd3d7`, squash `b8664d3a6538f02d2f7ee5cb27e242d9cd367cbc`. Its [section on the Euler product](../PER-proposal-alephnan-20261122-beta-grh/research.md#what-dirichlet-grh-buys-for-the-euler-product) gives a GRH-based $O(x^{-3/2}\log x)$ tail, the unconditional lower bound $b_x\ge2^{\pi(x)-1}$, and an obstruction at consecutive cutoffs. These were distinguished from an exact height law. The formulas here are proved independently of that tail, its formalization context, and any irrationality or period conjecture. The predecessor is present on main; that is not itself scientific endorsement.
4. **Live overlap at assignment:** open PRs #22 (Mahler pullbacks) and #23 (Taylor coefficient denominators) concern other families. Open issues #9 and #11 concern determinants; #13 concerns specialized beta-series Padé forms, not these Euler cutoffs. The research-path registry and dated log record no dependency on those claims. Related literature, not used as a theorem here: [Nath–Jha, arXiv:2106.06782v4, Theorem 1.1](https://arxiv.org/pdf/2106.06782v4) studies a least common multiple at prime arguments, not the gcd with the cutoff primorial. No claim of priority in the literature.

### Replay and adversarial checks

From the repository root, with Python 3.10+ and no third-party packages:

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-euler-exact-height/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/replay.py
~~~

On Linux, CPython 3.12.14, the baseline passed all 16 tests and matched the 3,617-case ENC-0002 certificate; 305 local Markdown links resolved. The predecessor replay was run, including its $x=499$ endpoint with 1,017 denominator bits and dyadic valuation 223. The new replay checks integers, not a numerical fit:

- At six complete cutoffs through $100{,}000$, raw-product gcd and trial factorization of individual denominator factors agree for the character, constant positive/negative signs and a cutoff-dependent sign rule. At $x=31$, incremental rational multiplication checks all 1,024 assignments and identifies exactly which prime squares survive them all.
- The fixed-menu controls exercise linear, split, repeated, nonprimitive and both signs of irreducible discriminant, including rejected zero evaluations. Direct enumeration checks that each witnessed large prime produces the asserted *least nonnegative* short root after removing content. If prime input, fixed menu or nonzero constant term is dropped, the proof gives explicit counterexamples.
- Two-scale combinations check the distinct valuation bands, rational coefficients and translation of reduced denominators. Seven nested-cutoff tests check the residual-gcd identity and bound; 13,113 pairs check the separation inequality without using a decimal approximation to $G$.

At $x=100{,}000$, the exact Catalan numerator and denominator both have 237,489 bits. For orientation, $\log a_x/x\approx1.646144$ (six decimal places); the limit is proved to be $2$, not estimated from that table. The replay contains no large-$x$ error estimate, formal verification, or independent human review.

### Verdict and next obligation

A polynomial-in-$x$ error guarantee alone cannot certify a fixed inverse power of a height of size $\exp(2x+o(x))$. This does **not** give a lower bound on every approximation error, rule out exceptionally good sparse cutoffs, obstruct all uses of GRH, or decide algebraicity or transcendence of $G$. No algebraic degree is excluded here.

**A testable next target** is the exact denominator rate for $2R_{2x}-R_x$. Write $U/V$ for the *unreduced* block from $x$ to $2x$. Equation (3) in the proof shows that an exact $4x+o(x)$ rate is equivalent to $\log\gcd(B_x,|2U-V|)=o(x)$. No fixed odd prime can persist in this residual gcd, but moving primes do occur (already $37$ when $x=31$). Factor the residuals in the certificate, separate divisors below and above $2x$, and seek a bound for their **total log mass**. Stop at a uniform bound, a positive-mass subsequence, or a precise obstruction to either. Finite small values alone would not settle this target.

**Proposed integration:** record the exact complete-cutoff height, multiscale smoothing bound and spacing condition under the provisional PER ID, preserving PR #14 credit. Requested admission: scoped incorporation after independent review of the proof. No shared-code consumers, issues to close, or visibility changes.
