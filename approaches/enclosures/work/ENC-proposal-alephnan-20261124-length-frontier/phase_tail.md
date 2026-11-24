# Degree of a possible length-14 relation

Let $m_j$ be the minimum at $G$ over integer polynomials of coefficient length at most $j$ normalized by removing the initial power of $X$ and choosing a positive constant term. Suppose a normalized polynomial of length 14 vanishes. Denote its two highest unit exponents by $d\ge e$, counting with multiplicity. Removing one or both highest units respectively gives
$$
m_{13}\le G^d,\qquad m_{12}\le G^e+G^d\le 2G^e.
$$
The remaining polynomials have nonzero constant. If a removed unit is constant, all the remaining units are constant as well. The second inequality forces $e\le659$ by direct comparison with the certified $m_{12}$.

For $d$ with $G^d\le 2^{-88}$, deleting one highest unit produces a length-13 prefix $Q$ satisfying $|Q(G)|=G^d\le 2^{-88}$. Hence it belongs to the complete length-13 band in the minimum certificate. The powers cross that threshold between exponents 694 and 695. Only degrees through 736, the upper bound obtained from $m_{13}$, need testing. The [replay](phase_tail.py) computes independent outward intervals with denominator $2^{384}$ and evaluates both sign extensions $Q\pm X^d$ directly. At an existing highest exponent it permits only the sign that increases the coefficient length.

The [primary record](phase_tail.json) checks all 588 extensions of the seven eligible prefixes and gives a strictly positive lower bound for every extension tested. Thus a normalized length-14 zero must have degree at most 694. This degree bound concerns exact zeros. A small nonzero evaluation of length 14 can occur above this cap.

~~~sh
python -B phase_tail.py
~~~

## Independent wider-band verification

The [wider record](phase_tail_wide.json) uses the two-unit deletion bound $e\le659$. The search found 4,177 normalized length-13 prefixes of degree at most 659 with $|Q(G)|\le2^{-78}$. The record contains their count and a digest of the sorted list. Exactly seven remain at $2^{-88}$, reproducing the complete primary list. The wider threshold lies between $G^{616}$ and $G^{615}$. Directly evaluating 935,058 eligible extensions through degree 736 excludes every one from zero. **A normalized length-14 relation must therefore have degree at most 615.** The bound concerns possible exact zeros. The record gives a positive residual bound for every tested extension.

### Minimum on the high-degree tail

For normalized coefficient length 14 and degree $d\ge616$, the unique minimum of $|P(G)|$ is attained by the degree-649 length-13 evaluation winner minus $X^{736}$. Its magnitude is approximately $2.01028095889\times10^{-30}$. The record gives exact interval numerators over $2^{384}$ for this winner and the second-smallest tested extension; that extension has magnitude approximately $5.74755507595\times10^{-30}$. The remaining tested intervals have lower endpoints strictly above the latter interval.

Let $\tau$ be the certified upper endpoint for the winning magnitude. Any putative competitor of degree $d\ge616$ with $|P(G)|\le\tau$ still obeys the deletion bounds $m_{13}\le G^d+\tau$ and $m_{12}\le2G^e+\tau$. The three exact checks
$$
G^{737}+\tau<m_{13},\qquad G^{616}+\tau<2^{-78},\qquad 2G^{660}+\tau<m_{12}
$$
force $d\le736$, put the one-unit deletion in the wider band, and give $e\le659$. Hence every such competitor occurs among the tested extensions. The complete all-degree minimum at length 14 is the smaller of this tail value and the minimum over the finite remaining range $d\le615$.

The [independent driver](phase_secondary.py) uses $S=2^{100}$, offset cutoffs 298 and 307, and a 36-bit five-unit phase table. It obtains the same 384-bit cell for $G$ from 38 blocks of the [base-4096 BBP formula](../ENC-proposal-alephnan-20261123-ridout-bbp/replay.py) and 440 steps of the moment recurrence. From the cell endpoints it computes integer powers without intermediate rounding, including the reciprocal bounds for negative exponents. The seven-thread native search emitted 4,177 raw words and used about 1.03 GiB of resident memory. The driver checks the 384-bit minimum against the primary interval and compares the complete wider record. Its generated native source SHA256 is `f5d707f3c2fe227f156e8408175cccf7977e4a4dcabbd81dfd0e41c5eeb35234`. The power-input SHA256 is `c9499e7dbab4d9da65c16a54138dce48325b15a6512309f91e4decab03746a3d`.

Check the independent inputs and positive controls, then replay the extended search with a fresh or resumed journal.

~~~sh
python -B phase_secondary.py --prepare
python -B phase_secondary.py --threads 7 --journal length13-independent.journal
~~~

The original 104-bit configuration can also replay the wider fixed-degree search. Each configuration uses its own journal. When reviewing an existing complete native word list, `phase_tail.py --wide --raw FILE` repeats the interval and degree checks. A fresh native replay verifies enumeration coverage.

~~~sh
python -B phase_tail.py --wide --threads 4 --journal length13-wide.journal
~~~
