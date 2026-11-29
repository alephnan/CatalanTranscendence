# Exact positive Euler mixtures and the integer gcd that controls their height

**PER-proposal-alephnan-20261128-euler-lattice.** For $G=L(2,\chi_{-4})$ we construct explicit positive Euler-cutoff mixtures with $0<qG-p=O(m)$ on the original window $[m,4m]$. Here $p/q$ is the reduced slope. The two integers controlling its primitive denominator are computed from three consecutive cutoffs by rational arithmetic. A theorem on their common divisor would decide whether these approximants exceed Roth's exponent two.

| Evidence | Result |
| --- | --- |
| **Proved here** | The rounded centroid is exactly realizable by nonnegative integer weights. Its primitive form satisfies $q_mG-p_m\sim (7G/6)m^2/g_m$, where $g_m$ is the gcd of the two prescribed rounded integers. Its approximation exponent is exactly $1/(1-\limsup \log g_m/(m\log2))$. [Theorem 4](centroid.md) |
| **Proved here** | Rounding along the tangent to the first Euler edge reduces the unconditionally proved linear-form bound to $O(m)$. The signed error is asymptotic to $(7G/6)100m/g$ for this second prescribed gcd. [Corollary 7](tangent.md) |
| **Proved here** | On $[m,4m]$, every rational point with subexponential denominator and subexponential inverse distance from the boundary of the scaled cutoff polygon has an exact positive realization of subexponential mass. For signed weights of nonzero total mass, a necessary and sufficient condition is a one-coordinate condition on $\pi/(4\lambda_m)$, with $\lambda_m=|a_{m+1}|$. At exponentially large $q$, the condition is equivalent to a continued-fraction gap. [Theorems 2–3 and denominator counts](realization.md) |
| **Proved here** | On the longer window $[m,O(m^3)]$, a rational point of polynomial denominator and inverse-polynomial interior margin admits positive integer weights of polynomial mass. This follows from an explicit two-coordinate lattice of Euler increments, including odd prime powers and the dyadic zero. [Theorem 5](polynomial-window.md) · [Integral moves](moves.md) |
| **Proved here, obstructed mechanism** | Two nearby indices $m,m+d$ with $d=o(m)$ cannot obtain their savings from the same exponential divisor of the rounded centroid. The binomial scale ratio gives $\log\gcd(u_m,u_{m+d})=o(m)$. [Proposition 6](centroid.md) |
| **Finite certificate** | The replay constructs nonnegative weight arrays for both rounding rules at $m=16,32$ and verifies both mean coordinates exactly. It also checks the four-shift identities, restricted prime valuations, primitive linear forms and binomial-scale drift. [Certificate](certificate.json) · [Reconstruction](replay.py) |

**Open.** For either pair, a gcd exceeding $2^{(1/2+\delta)m}$ for some fixed $\delta>0$ on infinitely many indices would prove transcendence. For the tangent rounding, unbounded $g/m$ would prove irrationality. No such gcd-growth statement is proved here. The unconditional assertions concern these Euler mixtures and exclude no algebraic degree for $G$.

From the repository root run

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-euler-lattice/replay.py --check
~~~

[Claim review, exact inputs and proposed integration](claim-review.md)
