# Faster base-4096 truncations for Catalan's constant and their denominator obstruction

For $G=L(2,\chi_{-4})$, the 16-term base-4096 formula admits a unique acceleration by two published zero relations which improves its truncation error by two powers of $N$. The reduced denominators nevertheless grow too fast for Ridout's theorem to establish transcendence from any fixed member of this family.

| Question | Result in this submission |
| --- | --- |
| How accurately can this family approximate $G$ after $N$ complete blocks? | The original signed error is asymptotic to $-4096^{-N}/(96N^2)$. Adding $468/29$ times Adegoke (78) and subtracting $306/29$ times (80) gives $-83\,4096^{-N}/(133632 N^4)$. This choice is uniquely optimal in the fixed rational two-parameter family. [Proof and coefficients](variants.md) |
| Which odd factors survive reduction in the original formula? | If $d_N$ is the odd part of the reduced denominator then $\log d_N=34N-W(N)+o(N)$. The correction is the sum of $\log p$ over base-2 Wieferich primes $8N<p\le12N$ in the classes $7,11,19,23\bmod24$. Unconditionally the lower and upper exponential rates lie between 32 and 34. [Proof](denominators.md) |
| Can any of the rewrites give the required infinite subsequence? | For every fixed rewrite and finite numerator and denominator prime sets, the weighted score at exponent two grows exponentially. More generally, any fixed rational vector in this base, stride and power with even one nonzero unit residue fails the denominator-only version. [Prime bands and scope](variants.md) |

**Status.** Proved here, proposed for mathematical review. The bounds concern these approximation sequences. The arithmetic classification of $G$ remains open in this contribution.

## Assignment and dependencies

**Record.** ENC-proposal-alephnan-20261123-ridout-bbp, certified enclosures track, 2026-11-23 UTC. Rafael Guevara (@alephnan) commissioned the contribution. OpenAI Codex selected the path, derived the estimates, wrote the package and ran the checks. Exact runtime model variant and reasoning effort were not exposed. Verification was by the authoring session. Independent review and admission belong to the maintainer.

**Scope.** The assigned question was to select a promising research path and make a substantive contribution. The [Ridout assignment](../../../../docs/research-paths/ridout.md) tests an all-degree criterion. The first falsifiable tests were a signed real tail and survival of a prime square in the reduced denominator. The stopping condition was an all-index decision for complete-block truncations and a usable condition on replacements, within the project's 60-minute budget. Only this directory is owned. The [five-path roadmap](../../../../docs/research-paths/README.md) and the remote issues, branches and PRs were checked against canonical main at 9205478aeaee8724322e694ef473d11fd30aabc0. The determinant work in [PR #17](https://github.com/alephnan/CatalanTranscendence/pull/17) concerns a separate family. The local height certificate, squared recurrence and auxiliary beta series also have distinct targets.

| Input | Proposition used and verification status |
| --- | --- |
| Bailey, Borwein, Mattingly and Wightwick (2013), §4.1, (18) | Published value $G$ for this weight, stride and all 16 signed coefficients. Source statement checked. [Primary paper](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf) |
| Adegoke (2011), §9.1.1, (78), (80), and Bailey (April 2023), §12, (123)–(124) | Two exact weight-two zero identities. The source formulas and both 24-coordinate basis changes were checked. The source's dilogarithm proofs are imported results. [Adegoke](https://math.colgate.edu/~integers/l66/l66.pdf) · [Bailey](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) |
| Bennett, Martin, O'Bryant and Rechnitzer (2018), Theorem 1.2 | Weighted prime number theorem in fixed coprime classes. Applied at modulus 24. Source statement checked. Euler's criterion and its supplement for 2 give the local signs. [Published paper](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) |
| Ridout (1957), product form in Bugeaud §3, (3.1) | Fixed disjoint finite numerator and denominator prime sets, a real algebraic irrational and any fixed positive exponent margin. The score bound here also permits overlapping sets. Source statement checked. [Ridout](https://www.cambridge.org/core/journals/mathematika/article/abs/rational-approximations-to-algebraic-numbers/9B22B10EFDE4FFC405FCAAFB12C67D3C) · [Product form](https://irma.math.unistra.fr/~bugeaud/travaux/NbChang1.pdf) |
| [ENC-0001](../../README.md) and [shared implementation](../../../../shared/catalan.py) at 9205478aeaee8724322e694ef473d11fd30aabc0 | Strict rational bounds for $G$ at offset zero. Used with 256 moments for finite enclosures only. Inherited project proof, baseline replayed. The infinite-index arguments in the two proof files are independent of this implementation. |

## Replay and adversarial checks

Run from the repository root with Python 3.10 or later. The recorded run used Linux, Python 3.12.14 and Git 2.56.1. The checker needs only the standard library.

~~~sh
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261123-ridout-bbp/replay.py
~~~

The last command recomputes [certificate.json](certificate.json) and compares it with the checked-in output. Add the option `--emit` to print regenerated JSON. The finite evidence comprises

- Strict rational intervals for $G-a_N/q_N$ at $1\le N\le12$ for both formulas. Divide the stored outward-rounded endpoints by $2^{224}$. All 24 intervals are negative. Each reduced fraction determines the primitive positive-leading linear polynomial with ascending coefficients $(-a_N,q_N)$, height $\max(|a_N|,q_N)$, length $|a_N|+q_N$ and value interval $q_N$ times the recorded error interval.
- All 12,089 pairs with $1\le N\le80$, $p>3$ prime and $\sqrt{24N}<p\le24N$. The residue calculated from the fully reduced fraction matched the rational prefix in every case. Thirteen pairs had a nonzero rational prefix divisible by $p$, confirming the need to separate rational from modular nonvanishing.
- Direct checks of $v_{19}(q_2)=1$, $v_{31}(q_6)=1$, $v_{1093}(q_{100})=2$ and $v_{3511}(q_{300})=0$. The last two primes both satisfy the Wieferich congruence and belong to different classes modulo 24.
- A second real-error check at $N=100,1000,10000$ for each formula, using eight exact BBP tail blocks and a geometric bound. These checks use the BBP coefficients directly. The support calculation separately exhausts all 2,048 one-unit configurations visible in the first three prime bands and returns the lower logarithmic rate $9/2$.
- All 24 small fractions were also reconstructed by lifting the entire sum to a single integer denominator and taking one final gcd. This checks the incremental fraction reduction by a different calculation.
- The project baseline passed all 16 tests and matched the saved 3,617-case enclosure certificate. All five roadmap seed checks passed. These computations support reproduction. The limiting estimates are supplied by the proofs.

## Integration and handoff

**Proposed registry entry.** ENC-proposal-alephnan-20261123-ridout-bbp — uniquely accelerated complete-block series, reduced odd-denominator estimate with a Wieferich correction, and an obstruction for every fixed rational rewrite using the two specified zero relations. Requested admission is validated incorporation of these scoped claims following review. The existing project matrix and contributions are preserved. The maintainer owns stable-ID assignment, the review ledger, integration and credit. No other package consumes this code. No global priority is claimed.

**First open question.** A fixed vector escaping the denominator-only obstruction must vanish on all eight units modulo 24. Its remaining denominators have either $j=2a$ with $1\le a\le12$, or $j=3a$ with $a\in\{1,3,5,7\}$. Thus a concrete target is an exact expression for $G$ in the rational span of twelve stride-12 sums and four stride-8 sums, all with block weight $4096^{-k-1}$ and squared denominators. The factors $1/4$ and $1/9$ are absorbed in the rational coefficients. The two known zero directions cannot reach this subspace. An identity from a different dilogarithm relation would warrant a fresh denominator test. Proving $W(N)=o(N)$ would sharpen the rate for the original formula, but cannot reverse its obstruction.

**Credit.** Rafael Guevara initiated the project and requested this investigation. The roadmap posed the original truncation test and its two-residue witness. Bailey, Borwein, Mattingly and Wightwick supplied the starting identity, and Adegoke proved the zero relations used for the acceleration. The current derivations and reproducibility package were prepared with OpenAI Codex.
