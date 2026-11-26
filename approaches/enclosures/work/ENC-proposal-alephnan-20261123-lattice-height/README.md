# ENC-proposal-alephnan-20261123-lattice-height · How small can a quadratic be at Catalan's constant?

**Finite certificate.** Let $G=L(2,\chi_{-4})=\sum_{n\ge0}(-1)^n/(2n+1)^2$, where $\chi_{-4}$ is the odd character of conductor four. For every nonzero $P(X)=a+bX+cX^2$ over $\mathbb Z$ with coefficient height $h=\max(|a|,|b|,|c|)\le 4{,}083{,}989{,}419$, we have $P(G)\ne0$. Consequently, a primitive minimal polynomial for $G$ over $\mathbb Q$ of degree one or two would have to exceed this height.

In the box $h\le 10^6$, the unique minimizer of $|P(G)|$ up to sign is

$$
P_*(X)=-256860-387472X+729173X^2.
$$

It has degree two, content one, height $729173$ and $\ell^1$ norm $1373505$. Its signed value lies in $10^{-30}[-325263956391029150,-325263956391029149]$. The next smallest absolute value exceeds $7.1078\times10^{-13}$. Both conclusions include lower-degree polynomials, both signs and nonprimitive multiples. The complete record gives the two bases and the signed intervals for every surviving candidate. [Exact certificate](certificate.txt)

## Certifying the larger height

For an integer scale $S$, let $t=(S,t_1,t_2)$, where $t_1,t_2$ are the nearest integers to $SG,SG^2$. ENC-0001 with 192 moments gives positive rational endpoints $L,U$. For $j=1,2$ we check $t_j-1/2<SL^j\le SU^j<t_j+1/2$ after outward rounding of $L,U$ to 50 decimal places. Thus, writing $z=aS+bt_1+ct_2$, every triple has the signed rational enclosure

$$
P(G)\in\left[\frac{z-h}{S},\frac{z+h}{S}\right],
\qquad |SP(G)-z|\le (|b|+|c|)/2\le h .
$$

The vectors $(a,b,c,z)$ form the row lattice of $(I_3\mid t^{\mathsf T})$, with $t$ viewed as a row vector. At $S=10^{30}$ the certificate gives three integer rows. Their first three columns form a matrix of determinant $-1$, and the last entry of each row is its first three entries dotted with $t$. They therefore span the whole lattice over $\mathbb Z$.

Let $g$ be the minimum of their three squared Gram–Schmidt lengths in the displayed order. Every nonzero lattice vector has squared Euclidean length at least $g$. Indeed, take its last nonzero integer coefficient in this basis and project away the preceding rows. The projection has length at least the corresponding Gram–Schmidt length. The replay obtains the three squared lengths as successive ratios of leading principal Gram determinants, with initial determinant one. It also checks that their product equals $1+t\cdot t$, the determinant before the unimodular row change. This calculation gives

$$
4(4{,}083{,}989{,}419)^2
< g=66{,}715{,}878{,}324{,}608{,}569{,}251
< 4(4{,}083{,}989{,}420)^2.
$$

If a nonzero triple in the stated box had $|z|\le h$, its vector would have squared length at most $4h^2<g$. Thus $|z|\ge h+1$ and the rational interval above excludes zero for each triple. The displayed height is the largest integer certified by this particular inequality.

## Identifying the closest polynomial at height one million

Set $H=10^6$, $\tau=10^{-12}$ and use $S=10^{18}$. Every triple with $h\le H$ and $|P(G)|\le\tau$ satisfies $|z|\le H+S\tau=2{,}000{,}000$. At this scale the second basis in the certificate has determinant $+1$ in its first three columns. Dropping the first column gives a $3\times3$ matrix $M$ with rows $m_1,m_2,m_3$ equal to the $(b,c,z)$ components. Its absolute determinant is $S$, as one sees from the original lattice basis.

For integer basis coordinates $k_1,k_2,k_3$ we have $(b,c,z)=\sum_j k_jm_j$. For each cyclic permutation $(j,r,s)$ of $(1,2,3)$, put $w=m_r\times m_s$. Taking the dot product gives an exact bound

$$
|k_j|\le\left\lfloor
\frac{H(|w_1|+|w_2|)+(H+S\tau)|w_3|}{|\det M|}
\right\rfloor .
$$

The three bounds are $2,2,1$, so checking 75 coordinate triples suffices. Six nonzero vectors meet the height and rounded-value bounds after choosing the highest nonzero coefficient positive. Rational interval Horner evaluation at $[L,U]$ puts three of those six within the cutoff. Their absolute values in increasing order are enclosed below. Every other normalized polynomial in the box has absolute value greater than $\tau$. [Full signed values and polynomial data](certificate.txt)

| Ascending coefficients $(a,b,c)$ | Closed interval for $10^{30}\,\lvert P(G)\rvert$ |
| --- | --- |
| $(-256860,-387472,729173)$ | $[325263956391029149,325263956391029150]$ |
| $(-815697,215855,736575)$ | $[710781116096586177,710781116096586178]$ |
| $(521998,-889617,349062)$ | $[897516534751154056,897516534751154057]$ |

## A second exhaustive check

A congruence calculation enumerates the three polynomials within $\tau$ without using either lattice basis. Take $p=150820265$, $q=164657129$ and $T/D=138146173644690629018/10^{12}$. The rational $p/q$ was found by limiting the denominator of the 192-moment lower endpoint to $10^9$. Direct evaluation of the 160 finite binomial moments in ENC-0001 gives a fresh positive rational bracket for $G$. At its endpoints the checker bounds both approximation errors, verifying

$$
q\tau+H\bigl(|qG-p|+|qG^2-T/D|\bigr)<1/2000 .
$$

For any candidate, the integer $qa+pb$ must therefore be within $1/2000$ of $-cT/D$. After choosing the positive leading sign, sweep $0\le c\le H$. Only 1,000 of these 1,000,001 choices come within the required distance of an integer. For each such integer $m$, $b\equiv p^{-1}m\bmod q$ has at most one solution in $[-H,H]$ since $\gcd(p,q)=1$ and $q>2H$. Then $a=(m-pb)/q$ is fixed. Ten normalized triples survive the height test. Evaluating each quadratic at the two bracket endpoints and its vertex when it lies inside recovers precisely the same three polynomials and confirms their signed intervals. [Congruence sweep and binomial calculation](crosscheck.py)

The replay also compares all 3,617 signs in ENC-0002, checks the enumeration on a small box by brute force, and rejects a basis with a doubled row and intervals that touch or cross a half-integer. At $x=(\sqrt5-1)/2$, endpoints from an integer square root preserve the vector $(-1,1,1,0)$ for $x^2+x-1=0$. Both exhaustive calculations are author self-checks. [Verifier and controls](replay.py)

## Inputs and provenance

- **ENC-0001, proved here in the upstream track.** The offset-zero moment enclosure and its finite binomial formula give the brackets used above. **ENC-0002, finite certificate.** Its primitive positive-leading quadratics of height ten supply the sign comparison. Both inputs were inspected at base `1a56330fa1f44f05b289503839e18aba702e3cc3`. The implementations originate at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. The review ledger records the inherited proof status. [Track proof](../../README.md) · [Shared implementation](../../../../shared/catalan.py) · [Review record](../../../../docs/reviews/INDEX.md)
- **Source statement checked.** Lenstra, Lenstra and Lovász, *Factoring polynomials with rational coefficients* (1982), section 1, proof of Proposition 1.11 and algorithm 1.15. Exact basis reduction with parameter $3/4$ supplied the two integer matrices. Proposition 1.11 bounds a first reduced-basis vector. The last-nonzero-coordinate argument above applies to any lattice basis and verifies the actual lower bound from the supplied rows. [Primary paper, section 1](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf)
- The fixed-degree certificate was suggested in the PR #4 handoff at `480dc12b25a2bc2d81d23406a8fb1b21a33f657e`. PR #16 supplied the height-33 example and height-one-million target, merged at `9205478aeaee8724322e694ef473d11fd30aabc0`. [PR #4 handoff](../ENC-proposal-alephnan-20261122-length/next-steps.md) · [PR #16 assignment](../../../../docs/research-paths/lattice.md)

## Replay and handoff

From the repository root with Python 3.10 or later, run

~~~sh
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261123-lattice-height/replay.py
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
~~~

The package replay compares the entire recomputed output with the saved certificate. The 16 baseline tests, saved 3,617-case scan, local link check and five roadmap seed checks also passed. The run used CPython 3.14.7 on Linux and Git 2.55.0 with the standard library.

**Record and credit.** Rafael Guevara (@alephnan) requested the contribution. OpenAI Codex derived the bounds, wrote the two checkers and performed the self-checks on 2026-11-23 UTC. Exact runtime model variant and effort were not exposed. The provisional ID is `ENC-proposal-alephnan-20261123-lattice-height`. The dedicated branch is `research/ENC-proposal-alephnan-20261123-lattice-height`. Its initial commit `9f89918d2f5abf20165cc65357fd726fd428dc5e` records the assignment and the sole write scope, this directory. At selection, open issues #9, #11 and #13 and PR #19 concerned other families. The 60-minute foreground budget reserved its last quarter for verification. The first test was the strict rounding and lattice bound at $10^{30}$. The stopping condition was a certified height and a decision on the minimum at $H=10^6$.

**Proposed registry entry.** Finite certificate for all integer polynomials of degree at most two through height $4{,}083{,}989{,}419$, with the exact minimizing polynomial through height $10^6$. Requested admission is scoped incorporation following independent mathematical review. Stable-ID allocation and admission await the maintainer.

**Open.** To exclude exact degree two, one must also handle arbitrarily large heights. For this method, proving that the shortest lattice-vector length is unbounded along a sequence of certified scales would suffice. A fixed quadratic relation would supply a uniformly bounded vector by the rounding inequality. A next finite test is the exact minimum at $H=10^7$, stopping when rational intervals separate the closest two values. Extending a finite table alone leaves the unbounded-height obligation open.
