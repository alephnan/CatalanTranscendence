# Digit-dual certificates with unrestricted high exponents

Let the coefficient length of an integer polynomial be the sum of its absolute coefficients. Divide out its largest power of $X$, so its constant coefficient is nonzero. This normalization preserves the question of vanishing at $G$. All lower bounds on absolute values below concern normalized polynomials.

Fix a degree cutoff $d$, integers $q=2^b$ and $m>0$, and a length bound $K\le15$. Write the polynomial as
$$
 P(X)=a_0+\sum_{e=1}^d a_e X^e+\sum_{t=1}^r\epsilon_t X^{E_t},
 \qquad E_1\ge\cdots\ge E_r>d,\quad \epsilon_t\in\{-1,1\}.
$$
A coefficient of magnitude three represents three equal units. At a repeated exponent the signs agree. For $r>0$, multiplying the whole polynomial by its leading sign lets us take $\epsilon_1=1$. Write $a=(a_1,\ldots,a_d)$. Then $\lVert a\rVert_1\le K-1-r$.

## Exact inequalities from rounding

For $1\le j\le m$, set $T_{je}=\lfloor q^jG^e+1/2\rfloor$, with $T_{j0}=q^j$. Let $R_e\in(\mathbb Z/q)^m$ be the column of its residues. If $0\le |P(G)|<q^{-m}$, the integers
$$
 z_j=a_0q^j+\sum_{e=1}^d a_e T_{je}+\sum_{t=1}^r\epsilon_t T_{jE_t}
$$
satisfy $|z_j|<1+(K-1)/2\le8$, hence $|z_j|\le7$. This uses the strict target inequality and the absence of rounding error at the constant. It applies at every top exponent, including a rounding tie.

A certificate supplies integer row pairs $(w_i,v_i)\in\mathbb Z^d\times\mathbb Z^m$. Each pair is verified on the $d$ low columns by the congruences $w_{ie}+v_i\cdot R_e\equiv0\pmod q$. The resulting necessary equations are
$$
 w_i\cdot a+v_i\cdot z\equiv v_i\cdot\sum_{t=1}^r \epsilon_t R_{E_t}\pmod q,
 \qquad
 |w_i\cdot a+v_i\cdot z|\le
 L_i(r)=(K-1-r)\lVert w_i\rVert_\infty+7\lVert v_i\rVert_1.
 \tag{1}
$$
Let $\operatorname{ctr}_q(t)=(t+q/2)\bmod q-q/2$. If the absolute centered right side exceeds $L_i(r)$ for any row, the tuple is excluded. Relations (1) hold for all admissible polynomials, regardless of the method used to find the rows.

For $r=0$, independent rows with $L_i(0)<q$ force $a=z=0$ over the rationals. A nonzero integer constant cannot have the proposed small absolute value. Full rank can be verified over the prime field of order 65521, because a minor nonzero there is nonzero over the rationals.

## One high unit, full rank, and the infinite tail

For $r=1$, test the centered bound in (1) for each proposed $D=E_1>d$. An unbounded set of large $D$'s is covered in one step. Let $I$ be a full-rank set of rows with $L_i(1)<q$. For a representative $h\in\mathbb Z^m$ of $R_D$, assume
$$
                  L_i(1)+|v_i\cdot h|<q \quad(i\in I).
 \tag{2}
$$
By (1), $w_i\cdot a+v_i\cdot(z-h)$ is an integer multiple of $q$ of absolute value less than $q$. Full rank gives $a=0,z=h$. Here $|a_0+G^D|\ge1-G>1/16>q^{-m}$ at the parameters used. Thus the exponent is excluded. Any signed representatives can be tested for (2).

In particular choose $h_j=T_{jD}$, and define
$$
 t_0=\min_{i\in I,\, v_i\ne0}
          \left\lfloor\frac{q-1-L_i(1)}{\lVert v_i\rVert_1}\right\rfloor .
$$
As soon as $q^mG^D<t_0+1/2$, all components are in $[0,t_0]$, and the same holds at all later exponents because $0<G<1$. This proves (2) for the entire tail.

There is a second exact test when sufficiently many rows satisfy $2L_i(r)<q$. On any $d+m$ of these rows independent modulo 65521, (1) determines the actual integer left sides as the centered right sides. Inverting this square matrix modulo 65521 determines $a,z$ modulo that prime. Every admissible coefficient or carry lies in $[-14,14]$, so the centered modular entries would have to be the exact integers. Violating either norm bound excludes the tuple. If a vector remains, evaluate its indicated low coefficients and high terms for each possible nonzero integer $a_0$ allowed by the length using outward rational intervals. The verifier records any unresolved tuple explicitly.

## Finite bounds for the other exponents

Let $m_k$ be a certified lower bound for every normalized polynomial of length at most $k$. Deleting the largest $h$ nonconstant units leaves a polynomial with nonzero constant. Thus the proposed strict bound requires
$$
                         m_{K-h}<q^{-m}+hG^{E_h}.
 \tag{3}
$$
At the precisions used here, rational upper enclosures for $G^e$ and the published rational lower endpoints for $m_k$ give these upper bounds on $E_h$. The table entries are the last possible integer before the right side of (3) drops below the certified lower endpoint. [Length-frontier rational data, PR #54](https://github.com/alephnan/CatalanTranscendence/blob/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier/certificate.json)

| $K$ | $E_1$ | $E_2$ | $E_3$ | $E_4$ | $E_5$ | $E_6$ |
|---|---:|---:|---:|---:|---:|---:|
| 14 | 736 | 659 | 610 | 560 | 459 | 425 |
| 15 | unrestricted at this step | 744 | 663 | 614 | 563 | 461 |

For example, $d=615$ permits at most two high units for length 14 and at most three for length 15. At $d=460$, length 14 permits at most four. These are reductions to the indicated scans. A numerical conclusion at a given $d$ additionally requires admissible rows, complete tuple coverage, and resolution of every surviving tuple.

## Circular range queries for several high units

For the selected sieve rows, compute $h_{ie}=(v_i\cdot R_e)\bmod q$ in the range $0\le h_{ie}<q$. The stream stores $s_{ie}=\lfloor 2^{56}h_{ie}/q\rfloor$. If (1) holds, the triangle inequality on the circle gives
$$
 \left|\operatorname{ctr}_{2^{56}}\left(\sum_{t=1}^r\epsilon_t s_{iE_t}\right)\right|
 \le \left\lceil 2^{56}L_i(r)/q\right\rceil+r.
 \tag{4}
$$
Indeed each signed rounding contributes less than one on this scale. The code requires this radius to be below half the modulus. All quantities in (4), including the widened endpoints, are integers. Compression can retain extra candidates.

For $r=2,3$, enumerate the possible signed lower $r-1$ units and sort their first residue modulo $2^{56}$. For each top exponent $D$, search the closed interval about $-s_{iD}$ of the radius in (4). Appending copies translated by minus and plus the modulus implements a wraparound query. Keep the tuples that satisfy every remaining row and have descending exponents with consistent signs at ties. For $r=4$ use the same comparison on two upper and two lower units. The upper pair includes the fixed positive top sign. This enumerates each canonical placement. Any survivors are checked from their full-precision residues using (1) and the affine test.

For five units the [two-coordinate bucket join](wide_join.cpp) uses two upper units and three lower ones. For six units it uses three on each side. The lower placements are indexed by a pair of bins on the two first residue circles. On a circle of modulus $2^{56}$, a bin has width $2^{56-k}$ with $2t+1$ at most that width, where $t$ is this row's radius from (4). A target interval of inclusive integer width $2t+1$ meets at most two bins, including at the wrap. The verifier visits the Cartesian product of the two bin choices, then checks (4) in every selected row on each placement. It enforces equal-degree sign consistency within and across the two halves. Indices of every lower placement are stored in full. Bin lookup and the 56-bit residue comparison therefore provide necessary filters with exact integer endpoints. The verifier can check the same four-unit case with either join.

When no $E_1$ upper bound has been used, the multiple-unit scan stops at the first $D_0$ for which its outward upper limit proves $q^mG^{D_0}<1/2$. All $R_D$ are identically zero for $D\ge D_0$. A single additional all-zero signature therefore represents every remaining exponent; the smaller high exponents have fixed caps below $D_0$. If that signature survives to a value check, its positive top contribution is enclosed in $[0,G^{D_0}]$.

## Verification of the stream

The integer endpoints for $G$ use the [BBP enclosure](generate_blocks.py). If $l\le2^HG\le u$, $H=bm+128$, then the positive-power intervals start at $[2^H,2^H]$ and update by
$$
    [A,B]\longmapsto
    [\lfloor Al/2^H\rfloor,\lceil Bu/2^H\rceil].
$$
Their widths are bounded by $16(u-l+2)$: the recurrence for the width is at most $(u/2^H)(B-A)+(u-l)+2$, and the verifier checks $u/2^H<15/16$ and this width bound is below $2^{127}$. At every rounding precision the interval is thus shorter than half a step. A change from zero to one in the halfway bit from its lower to its upper endpoint detects a possible rounding ambiguity. A change from one to zero crosses an integer, where the nearest integer stays fixed. The program aborts if a digit is ambiguous. It also checks every input row against independently recomputed low-degree digits before using any modular projection. Binary powering with outward rounding supplies interval values for the affine survivor checks.

The [join regression](outlier_regression.py) exercises inclusive modular boundaries, repeated exponents, both signs, and injected near-cancellations against exhaustive full-precision enumeration. Run `python -B outlier_regression.py`. The [one-unit verifier](outlier.py), [multiple-unit verifier](multi_outlier.py) and [GMP power stream](outlier_scan.cpp) use integer arithmetic for every acceptance or exclusion test.

## Certified degree-256 runs

At $d=256,b=256,m=48$, 304 independent rows passed all 77,824 exact low-column congruences. For every normalized polynomial of length at most 15 with zero or one unit above 256, the result is
$$
                           |P(G)|\ge 2^{-12288}.
$$
One row rejected each single top exponent from 257 through 96,763. The full-rank unwrapping bound covered every exponent from 96,764 onwards.

For length 14 the exact deletion caps in (3) give 736, 659, 610, 560, 459 and 425 on the six highest exponents. Every signed placement with two through six units above 256 was excluded. For length 15, every placement with two through five units above 256 was excluded, with the exponent 97,043 representing its entire all-zero tail. These statements use the same strict target and hence prove the same positive lower bound for the stated families. The high-count cases require separate arguments.

| Length | High units | Lower placements | Upper placements | Bucket candidate visits | Surviving tuples |
|---|---:|---:|---:|---:|---:|
| 14 | 5 | 52,528,686 | 224,471 | 702,234 | 0 |
| 14 | 6 | 27,283,022 | 68,196,802 | 124,512,017 | 0 |
| 15 | 4 | 326,496 | 94,225,968 | 14,835,223 | 0 |
| 15 | 5 | 85,610,634 | 94,225,968 | 480,761,036 | 0 |

With the decoded degree-256 row file in `p256.red` and the preceding length-frontier certificate at `$minima`, the following commands verify the runs. The `--at-most` option states explicitly which high-count portion is being proved. The other caps are computed from the archived minima and the strict small-value threshold.

```sh
g++ -O3 -std=c++17 outlier_scan.cpp -lgmpxx -lgmp -o outlier_scan
g++ -O3 -std=c++17 wide_join.cpp -o wide_join
python -B outlier_regression.py
python -B outlier.py p256.red 256 256 48
python -B multi_outlier.py p256.red 256 256 48 --length 14 --minima "$minima" --at-most 6
python -B multi_outlier.py p256.red 256 256 48 --length 15 --minima "$minima" --at-most 5 --bucket-four
```

## Certified degree-460 runs

At $d=460,b=512,m=64$, the 524 independent rows passed all 241,040 low-column congruences. For length 15 and a single high unit, one row excluded every exponent from 461 through 258,497. The full-rank tail starts at 258,498. The multiple-unit run used exponent 258,768 as its all-zero sentinel. None of the two-, three-, four- or five-unit placements survived the 56-bit tests.

| High units | Lower placements | Upper placements | Bucket candidate visits | Surviving tuples |
|---:|---:|---:|---:|---:|
| 4 | 77,616 | 146,638,288 | 21,747,562 | 0 |
| 5 | 8,831,426 | 146,638,288 | 77,182,460 | 0 |

These runs give $|P(G)|\ge2^{-32768}$ for every normalized polynomial of length at most 15 with at most five units above 460. The certified length-eight lower bound in (3) excludes seven or more high units. Thus exactly six is the complementary case for a global length-15 conclusion.

```sh
python -B outlier.py p460.red 460 512 64
python -B multi_outlier.py p460.red 460 512 64 --length 15 --minima "$minima" --at-most 5 --bucket-four
```

## A compact all-degree certificate for length 15

The degree-461 certificate uses [six ordinary rows](d461-six.json) and [one shifted scalar](shift461.json). It concludes that **every normalized integer polynomial of coefficient length at most 15 satisfies $|P(G)|\ge2^{-32768}$**, over all degrees. The stored inputs total less than 64 KiB. The verifier reconstructs the six low vectors from the stored $v_i$ as $w_{ie}=\operatorname{ctr}_q(-v_i\cdot R_e)$. Its proof uses (1) and (4) on each individual row. A rank assertion is unnecessary for these six rows.

Here $b=512,m=64,d=461$, and $E=2^{-32768}$. Let $t=A/31$ with $A\equiv1\pmod{31}$. Using the signed hexadecimal integer $A$ in the record, the verifier encloses every $tG^e$ for $1\le e\le461$ and obtains an integer-certified upper bound $\eta$ for their maximum distance to an integer. It checks $14\eta+|t|E<1/31$. For $r=0$ and $|P(G)|<E$, this would give
$$
                    \lVert a_0 t\rVert_{\mathbb R/\mathbb Z}
                          \le14\eta+|t|E<1/31 .
$$
But $1\le|a_0|\le15$ implies $\lVert a_0t\rVert\ge1/31$. For $r=1$ with positive top sign, the necessary comparison is
$$
             \lVert t(a_0+G^D)\rVert_{\mathbb R/\mathbb Z}
                       \le 13\eta+|t|E,\qquad 1\le|a_0|\le14 .
$$
There were precisely 96 exponents surviving the six compressed row tests before the sentinel, from 258,672 through 258,767. Outward rational intervals exclude this comparison for every allowed $a_0$ at each of them. At $D\ge258768$ one has $G^D<E/2$ and the verified $13\eta+3|t|E/2<1/31$ contradicts the same lower bound on $\lVert a_0t\rVert$.

For $r=2,3,4,5$, the six compressed row tests excluded every placement, including the all-zero sentinel. The five-unit join used 8,677,004 lower placements and 146,121,673 upper placements, with 75,583,630 candidate visits and zero survivors. Equation (3), using the archived length-nine minimum, bounds $E_6\le461$ and therefore excludes any further high unit. This proves the stated inequality in every case. The six multipliers were found by subtracting pairs of degree-460 basis-row sums close at the extra coordinate. The proof checks the resulting integers directly without requiring the discovery basis.

With the two C++ programs compiled as above, run the [compact verifier](compact_outliers.py) in this directory.

```sh
python -B compact_outliers.py verify d461-six.json shift461.json "$minima"
```
