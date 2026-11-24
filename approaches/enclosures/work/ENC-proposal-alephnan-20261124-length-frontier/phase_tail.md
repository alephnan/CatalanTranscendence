# Degree of a possible length-14 relation

Let $m_j$ be the minimum at $G$ over integer polynomials of coefficient length at most $j$ normalized to have nonzero constant. Suppose a normalized polynomial of length 14 vanishes. Denote its two highest unit exponents by $d\ge e$, counting with multiplicity. Removing one or both highest units respectively gives
$$
m_{13}\le G^d,\qquad m_{12}\le G^e+G^d\le 2G^e.
$$
The remaining polynomials have nonzero constant. If a removed unit is constant, all the remaining units are constant as well. The second inequality forces $e\le659$ by direct comparison with the certified $m_{12}$.

For $d$ with $G^d\le 2^{-88}$, deleting one highest unit produces a length-13 prefix $Q$ satisfying $|Q(G)|=G^d\le 2^{-88}$. Hence it belongs to the complete length-13 band in the minimum certificate. The powers cross that threshold between exponents 694 and 695. Only degrees through 736, the upper bound obtained from $m_{13}$, need testing. The [replay](phase_tail.py) computes independent outward intervals with denominator $2^{384}$ and evaluates both sign extensions $Q\pm X^d$ directly. At an existing highest exponent it permits only the sign that increases the coefficient length.

The [primary record](phase_tail.json) checks all 588 extensions of the seven eligible prefixes and gives a strictly positive lower bound for every extension tested. Thus a normalized length-14 zero must have degree at most 694. This degree bound concerns exact zeros. A small nonzero evaluation of length 14 can occur above this cap.

~~~sh
python -B phase_tail.py
~~~

A wider fixed-degree search can apply the two-unit deletion inequality directly. In this case any prefix of a proposed zero has degree at most 659, even when the chosen threshold exceeds $m_{12}$. The optional command uses the threshold $2^{-78}$ and checks that its restriction to $2^{-88}$ reproduces the primary list. Its own complete enumeration and the subsequent direct extension comparisons determine the resulting degree bound.

~~~sh
python -B phase_tail.py --wide --threads 4 --journal length13-wide.journal
~~~
