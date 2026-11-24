# Proof and coverage audit

Fix the positive real $G=\sum_{n\ge0}(-1)^n/(2n+1)^2$, with $0<G<1$. Let $m_j=\inf\{|Q(G)|:Q\in\mathbb Z[X],\ Q(0)>0,\ \ell(Q)\le j\}$ and put $F=10^{48}$. Every nonzero integer polynomial is uniquely $P=\sigma X^\nu Q$, $\sigma\in\{-1,1\}$, $Q(0)>0$; hence $P(G)=0$ iff $Q(G)=0$. We do not identify polynomials that differ by integer content. All bounds are inclusive unless a strict comparison is written.

## 1. An infinite tail and a finite zero core

In units of $1/F$, the [length-nine predecessor](../ENC-proposal-alephnan-20261122-length/README.md) gives
$$
b_9=14954702082349836434686971037017\ \le F m_9.
$$
The ENC-0001 outward table gives $F G^{442}\le h_{442}=14144548737569092782222904172667<b_9$. If a normalized length-ten polynomial has degree $d>441$, delete one signed coefficient unit from its leading term. The remainder still has positive constant coefficient and length nine. By the reverse triangle inequality and monotonicity,
$$
 F|Q(G)|\ge b_9-FG^d\ge b_9-h_{442}
 =810153344780743652464066864350>0.
$$
This proves the **zero-only** cutoff without guessing a minimizer. Shorter normalized lengths are already separated by $b_9/F$. The length-ten constant polynomial is 10. It remains to exclude nonconstant $Q$ of length exactly ten and degree $1\le d\le441$.

## 2. Exact finite enumeration

**Power enclosures.** From the 180-moment ENC-0001 enclosure $g_l\le G\le g_u$, let $a=\lfloor Fg_l\rfloor$, $b=\lceil Fg_u\rceil$ and set $(l_0,h_0)=(F,F)$,
$$
 l_{e+1}=\lfloor l_e a/F\rfloor,\qquad h_{e+1}=\lceil h_e b/F\rceil.
$$
Positivity gives $l_e\le FG^e\le h_e$ by induction. Put $S=2^{59}$, $A_e=\lfloor Sl_e/F\rfloor$, $H_e=\lceil Sh_e/F\rceil$. The replay tests monotonicity, $A_0=H_0=S$, and has $W=\max(H_e-A_e)=1$. For $Q=\sum_j q_j X^j$, the integer anchor $A(Q)=\sum_j q_j A_j$ satisfies
$$
 |S Q(G)-A(Q)|\le \ell(Q)W .
$$
The primary zero search enumerates precisely $|A(Q)|\le B=10W$. Values with $|A(Q)|>B$ satisfy $|Q(G)|\ge1/S$, not merely nonvanishing, since the anchor is integral. At a general target $t/F$, the primary search uses $B=\lceil St/F\rceil+\ell(Q)W$; this also covers a closed target interval.

**Partition.** Write $c=Q(0)$ and represent each other coefficient by its signed units, with nondecreasing exponents and equal signs at equal exponents. This is bijective. For each $c=1,\ldots,9$, shard by the exponent of the first nonconstant unit. At $c=1$ use singleton exponents 1 through 25 and the closed interval $[26,441]$. At $c=2$ use $[1,4],[5,8],[9,12],[13,16],[17,441]$. At each $c=3,\ldots,9$, use $[1,441]$. These 38 disjoint pieces cover the whole nonconstant domain, even the pieces eliminated immediately by magnitude. The program validates adjoining inclusive endpoints for every $c$, requires every process to finish and echo its exact range, counts and terminator, and repeats the partition check on the returned records. The monomial case has been treated separately.

**Prefix and final pair.** If a prefix has integer anchor $p$ and the $r$ remaining units start at or after exponent $e$, their total anchor magnitude is at most $rH_e$. Thus the strict test $|p|>B+rH_e$ removes no admissible completion, and monotonicity justifies stopping at the first excluded exponent. Otherwise the [native implementation](core.cpp) takes every permitted sign at each next exponent; singleton and exhausted suffixes are tested directly. For the last two units it indexes all $2D^2$ signed canonical pairs through $D=441$, including like signs at repeated exponents. It visits every bin touching $[-p-B,-p+B]$ and accepts only pairs compatible with the prefix and the exact absolute anchor test. Signed ordering is preserved by translating its order into unsigned integers; bin width is the smallest power of two at least $2B+1$. Both endpoints are included. Collision chains test both key and exact value, so a hash collision neither drops a witness nor accepts one twice.

Induction on the remaining units proves that each qualifying anchor is reported exactly once. All term anchors have magnitude at most $S$, all prefixes at most $10S$, pairs at most $2S$. The engine validates power widths and scale; a compile-time bound verifies every signed intermediate fits in 64 bits, and counters explicitly abort on overflow. No floating point, randomized sampling, approximate equality or silent timeout is used.

**Refinement.** For each of the 435 coarse survivors, add $[l_e,h_e]$ for each positive signed unit and $[-h_e,-l_e]$ for each negative one; divide by $F$. All resulting intervals exclude zero. These are the actual polynomials in the [survivor ledger](survivors.jsonl), not anonymous counts. With §1 this establishes $P(G)\ne0$ at every degree whenever $0<\ell(P)\le10$.

## 3. Separate positive-target isolation and the next cutoff

The least upper endpoint for $|Q(G)|$ among the 435 belongs to
$$
Q_*=1-X^8-X^9-X^{34}-X^{106}-X^{162}-X^{176}+X^{247}+X^{286}+X^{423}.
$$
Its magnitude is in $[u,v]/F$ with $u=1652060543977357635995761540$, $v=1652060543977357635995761646$. These are **not** yet global bounds from the zero cutoff alone. The four exhaustive competitors have these verified lower bounds:

| Competitors with $Q(0)>0$ | Lower bound on $|Q(G)|$ |
| --- | --- |
| Length at most nine | $b_9/F$ |
| Length ten, degree above 441 | $(b_9-h_{442})/F$ |
| Length ten, degree at most 441, outside the coarse band | $1/S$ |
| Other length-ten coarse survivors | $4159490169056070691019963651/F$ |

Each is **strictly larger than** $v/F$, including $h_{442}<b_9-v$ for the positive-target tail. The constant 10 is likewise larger. Consequently $m_{10}=|Q_*(G)|$, attained uniquely with $Q(0)>0$. No assertion of a minimal polynomial for $G$ is intended.

Deleting the highest signed unit of any hypothetical normalized length-11 zero gives $G^d\ge m_{10}\ge u/F$. In units of $1/F$, the outward power bounds are
$$
h_{546}=1534694105323618359553252317<u
\le1675493179088437582323089958=h_{545}.
$$
Thus $d\le545$. The second comparison records which endpoint this method keeps; it does not assert that a length-11 zero exists at 545.

## 4. A second full enumeration and adversarial checks

The [second program](crosscheck.cpp) does not recurse on signed units or index last-unit pairs by hash. Its input from [direct rational powers](crosscheck.py) uses a 210-moment enclosure rounded outward to 60 decimal places, then exact integer powers of *both* endpoints. It proves for every $e\le441$ that the single integer $C_e$ encloses $10^{17}G^e$ within $1/2$ on either side. Call this independent integer scale $S'=10^{17}$.

Enumerate every nonzero coefficient whole, in strictly increasing exponent order. Polynomials with no or one distinct positive exponent are handled explicitly. Every other polynomial splits **uniquely** just before its last two distinct positive exponents. For remaining weight $r$, all choices $a<b$ and all nonzero signed multiplicities $i,j$ with $|i|+|j|=r$ form a sorted table of integer values $i C_a+j C_b$. There are $2D(D-1)(r-1)$ records. At every prefix, the program joins to the table for its remaining weight, filtering $a>\text{last exponent}$. It also extends the prefix by every possible coefficient leaving at least two units. Monotone magnitude pruning is applied to these integer anchors only. A precomputed bitset may skip a sorted-range search only if neither endpoint bin of its 21-integer interval has an occupied residue; bin width 32 covers the entire interval with at most those two bins. Modulo collisions add work, never omissions.

This alternate enumeration covers precisely the integer interval $|\sum q_e C_e|\le10$. Every primary survivor is in it: $|Q(G)|\le 20/S$ at a primary hit, and $20S'/S+5<11$. The integer alternate anchor is therefore at most 10 in absolute value. Conversely a missed alternate anchor has magnitude at least 11, so $|Q(G)|\ge6/S'$ there. The second implementation finds 2,580 candidates. Its direct power evaluations exclude zero for every one; filtering them by the first grid reproduces **the exact 435 coefficient vectors**, with each direct interval inside its reported primary interval. Its independently computed $F|Q_*(G)|$ interval is the tighter $[1652060543977357635995761594,1652060543977357635995761603]$. The next competitor lower endpoint is 4159490169056070691019963695 on this direct grid.

The [small controls](test_core.py) use support subsets and positive compositions, with signed integer coefficients, to enumerate all normalized vectors at the stated length/degree. They compare **every** coarse candidate and each shard's digest, not only successful roots. At rational inputs a common denominator is exact; a separate control reduces powers modulo $X^2+X-1$ and checks both remainder coefficients. Positive controls include repeated and nonprimitive coefficients, opposite signs, an exponent exactly at the cap, both signs on a closed tolerance boundary, and a bracket with coarse width greater than one. Missing and duplicate ranges, a missing final range, an out-of-domain shard and a nonmonotone table must fail. The alternate engine is also compiled on a small domain with only 16 residue bins (forced collisions) and compared against dense coefficient controls at two rational inputs. A 210-moment direct-power table through degree 546 checks all primary power enclosures and every stored signed candidate interval. These are independent calculations within one authoring effort, not an external review.
