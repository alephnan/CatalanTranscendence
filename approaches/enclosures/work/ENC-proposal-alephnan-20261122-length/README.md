# Bounded-length integer relations at Catalan's constant, in every degree

**Claim for review.** Every nonzero $P\in\mathbb Z[X]$ with coefficient length $\ell(P)=\sum_j|a_j|\le9$ satisfies $P(G)\ne0$, with no restriction on its degree. Thus any integer relation for $G=\beta(2)=L(2,\chi_{-4})$ has length at least 10. A possible relation of length exactly 10 can also be reduced to degree at most **441** by removing its initial power of $X$. The conductor-four character is zero on even integers and takes values $+1,-1$ at residues $1,3$ modulo 4.

**Evidence.** The degree reduction below is **proved here**. The nine sharp minimum values are a **finite certificate** coupled to that reduction. The question at arbitrary coefficient length is **open**. The result holds at all degrees, including degree two, within its length range. Quadratic algebraicity with unrestricted coefficient size remains possible.

## The normalized minimum

Write $P=\pm X^\nu Q$, where $Q(0)>0$, and define
$$m_L=\inf_{\substack{Q\in\mathbb Z[X],\ Q(0)>0\\\ell(Q)\le L}} |Q(G)|.$$
Then $|P(G)|=G^\nu|Q(G)|$. Removing $X^\nu$ matters for a uniform positive gap since $G^n\to0$. Every row below attains its infimum at a unique $Q$ with this normalization. The table's decimals show the scale. The signed rational endpoints, primitive coefficients in ascending exponent order, degree, height and length for every retained candidate are in [the certificate](certificate.json). The file uses positive leading sign for display. Absolute minima are invariant under that choice.

| Length $L$ | Maximum degree requiring a search at the trial threshold | Degree attaining $m_L$ | $m_L$ (approx.) |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 0.084034406 |
| 3 | 28 | 28 | 0.0015937329 |
| 4 | 73 | 34 | 0.000012446605 |
| 5 | 129 | 80 | 6.8206825e-8 |
| 6 | 188 | 154 | 8.0872012e-11 |
| 7 | 265 | 179 | 9.1415132e-14 |
| 8 | 342 | 342 | 3.4901074e-16 |
| 9 | 405 | 405 | 1.4954702e-17 |

At length 9 the unique optimizer up to sign, with its power of $X$ removed, is
$$ -1+X+X^{31}+X^{44}-X^{67}-X^{175}-X^{179}-X^{342}+X^{405}. $$
Its absolute value at $G$ is between $1.4954702082349836\times 10^{-17}$ and $1.4954702082349837\times 10^{-17}$. This gap is uniform over all polynomials of length at most nine with nonzero constant coefficient. A polynomial with $\nu>0$ inherits the lower bound multiplied by $G^\nu$.

## How a finite computation covers unbounded exponents

1. **Remove one coefficient unit.** Represent a normalized polynomial of length exactly $L$ as $Q(X)=\sum_{i=1}^{L}s_i X^{e_i}$ in nondecreasing order of exponent. Each $s_i$ is $+1$ or $-1$, equal exponents have equal signs, and the first unit is $+1$ at exponent zero. This representation includes nonprimitive polynomials and is unique. For $L\ge2$, deleting the last unit gives a polynomial $A$ of length $L-1$ with positive constant coefficient, including when all exponents are zero.
2. **Derive the degree cutoff.** Suppose $|Q(G)|\le T<b\le m_{L-1}$. Then $G^{e_L}=|Q(G)-A(G)|\ge b-T$. Hence if an outward upper bound for $G^{D+1}$ is strictly less than $b-T$, every candidate has degree at most $D$. Equality is retained. Every polynomial of shorter length already has value greater than $T$. The induction starts at $m_1=1$.
3. **Produce an actual trial.** Append one power with sign opposite to the preceding winner's residual and exponent greater than its degree. Choose the power whose interval midpoint is closest to the residual midpoint. Take the upper endpoint of the resulting absolute-value enclosure as $T$. This choice only affects cost. The program checks $T<b$, the strict tail inequality and the presence of a candidate with upper bound at most $T$. The table of powers ends at 1024. Exhausting it before proving the strict inequality would stop the certificate.
4. **Cover the finite core.** With a prefix of value in $[u,v]$ and $r$ units remaining, a completion whose next exponent is $e$ has absolute tail at most $rG^e$. Discard a branch only when $\operatorname{dist}(0,[u,v])>T+r\,\mathrm{upper}(G^e)$. For the last two units, index every admissible signed pair through degree $D$. If a power interval has width at most $w$, replacing each power by its lower endpoint with its chosen sign costs at most $2w$ for a pair. Its indexed value must lie in $[-v-T-2w,-u+T+2w]$. Every integer bin intersecting this closed interval is queried. Exact interval addition filters the matches and enforces the exponent and sign rules. This gives a superset of all polynomials with $|Q(G)|\le T$.
5. **Identify the minimum.** The winner's interval for $|Q(G)|$ must have positive lower endpoint, upper endpoint at most $T$, and lie strictly below the lower endpoints of every other retained candidate. All discarded polynomials have value above $T$. These checks prove both attainment and uniqueness. They succeed at every length through nine. No extrapolation in length enters the calculation.

Arithmetic in steps 2–5 uses integers in units of $1/10^{48}$. Starting with [ENC-0001](../../README.md), $k=0$, $N=180$, each multiplication rounds its positive lower product down and its upper product up. Monotonicity of $G^n$ handles all exponents beyond the cutoff. The two exact input endpoints and all thresholds are in the certificate.

## What this says about longer relations

For **any** normalized vanishing polynomial of length $L>k$, take its first $k$ signed units. Their absolute sum at $G$ is at least $m_k$, while the remaining $L-k$ terms have total magnitude at most $(L-k)G^{e_{k+1}}$. Therefore
$$m_k\le (L-k)G^{e_{k+1}}\qquad(1\le k\le9,\ k<L).$$
In particular a length-10 zero would satisfy $G^{\deg Q}\ge m_9$. The rational interval bounds give $10^{48}G^{442}\le 14144548737569092782222904172667 <14954702082349836434686971037017\le 10^{48}m_9$. This yields $\deg Q\le441$. The same inequality gives a necessary condition on the tenth exponent even when the total length and degree are unbounded.

For each fixed $L$, the set of normalized values $Q(G)$ is compact. From any sequence choose a subsequence on which each coefficient stabilizes by a diagonal argument. The limiting coefficients have integer length at most $L$ by the bound on every finite partial sum, hence have finite support. The positive constant survives, and tails from exponent $n$ have magnitude at most $LG^n$ uniformly. Thus $G$ is transcendental exactly when $m_L>0$ for **each** positive integer $L$. No common positive lower bound for all $L$ is possible since $(1-G)^n\to0$ and $\ell((1-X)^n)=2^n$. The missing step is a $G$-specific argument giving positivity for every length, allowing the lower bound to depend on $L$.

## Replay and review record

Run these from the project root with Python 3.10 or later and the standard library. The full replay checks every row and compares all fields of the saved JSON. The tests also recompute every candidate enclosure by direct rational powers and recover exact or interval-contained roots on algebraic controls.

~~~sh
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/test_search.py
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/replay.py
python -B scripts/verify.py
~~~

- **Record.** 2026-11-22 UTC. Provisional result ID ENC-proposal-alephnan-20261122-length. Human sponsor and maintainer Rafael Guevara (@alephnan). OpenAI Codex derived the argument, wrote the code and performed the checks during the requested session. Actual model and effort were not exposed. All checks were by the contributing session. Independent mathematical review is pending. [Research task #1](https://github.com/alephnan/CatalanTranscendence/issues/1)
- **Dependencies.** Canonical base `bcebadda190d1ec2725135a2ba4f2bc377e0f0bd`. ENC-0001's enclosure proof and shared implementation are the only mathematical project input. Its inherited proof status is recorded in the [track README](../../README.md). ENC-0002 provides the finite quadratic comparison. The proof uses the defining real series and its rational enclosure. [Shared implementation](../../../../shared/catalan.py) · [Source comparisons and next steps](next-steps.md)
- **Verification.** Python 3.12.2 on Windows, Git 2.46.0.windows.1. The baseline's 16 tests, the saved 3,617-case quadratic certificate and the package's six tests passed. The full search is reproduced by the package replay command above. An additional enumeration by whole coefficients verifies the retained candidates through length six. Direct dense enumeration at rational inputs covers every length through 5 and degree through 3 at two tolerances. Positive controls include $1-2X$, $2-3X$, and an interval containing the positive root of $1-X-X^2$. Equality at the degree cutoff and an insufficient power table are tested explicitly. These are exact-arithmetic and author self-checks. Independent proof review is pending.
- **Integration and credit.** Request scoped validation of the degree cutoff, the length-1 through length-9 minima, and the length-10 degree bound. The proposed registry entry records the all-degree length-9 exclusion and the finite core for length 10. Credit Rafael's ENC-0001/0002 baseline and record this AI-assisted follow-up separately. Only this package's [search](search.py), [replay](replay.py), [tests](test_search.py), [output](certificate.json), [route comparison](next-steps.md) and claim review are proposed for inclusion.
