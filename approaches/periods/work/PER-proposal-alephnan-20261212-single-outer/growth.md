# More shifts and the explicit zero space

This section extends [the same test](proof.md) to any sequence
of integers $J=J_N\ge12$ with
$$
                \limsup_{N\to\infty} J/d\le\eta=1/5000 .
$$
Replace the degree bound in (2) and the upper shift index
by $J$. Use $m=d+J$ in (7) and (9). Keep the coefficient
cap $e^{d/4}$ and equations (3).

## Rate and conclusion

The same quantitative bounds $1.199,3.611,.011$ hold for
the clearing rate, the height rate and the net decay in (4).
The formal ranks are unchanged for large $N$.
The evaluation obstruction in part 3 still applies uniformly
over all slopes. Consider the rational space of dimension $J-12$
given by
$$
 \begin{split}
 K_J=\{\, T=(y-2)R\ \text{as in (R4)}\,\colon\
 Q&=\big((y^2+4)((y-2)^2+4)(y-4)(y+2)\big)^2 E,\\
 &\deg E\le J-13\,\}.
 \end{split}
$$
The bound $-1$ permits only the zero polynomial.
All inputs in this space have both formal rows zero.
This gives a direct way to discard exact relations before
computing values at the constants.

First check the rates. The limit of the log clearing cost
in the fixed version is below $1.198676$. The limsup now
increases by at most $1.5\eta$, leaving it below $1.199$.
The factor $4^J$ in the height calculation adds at most
$\eta\log4$ to the raw rate, and the upper bound for
$\log|P_N(4)|/d$ in §3 of the proof is below $2.4111$.
The sum is below $3.611$.

In the contour estimate leading to (12), the factor
$|z|^j$ for $0\le j\le J$ is bounded by
$\max(1,|z|^J)$. For $|z|\le4$ this loses at most
$\eta\log4$ in the limiting rate. For $|z|\ge4$ we have
$|z||1+w|^2\ge2|z|-1+2\sqrt{|z|(|z|-1)}$ because
$\Re w\ge\sqrt{1-1/|z|}$. This lower bound divided by
$|z|$ is increasing there. Thus $|z|^J$ is absorbed in
the first base to the power $5N$ with at most the same
loss, the second base remaining bounded below as in (12)
on the cuts. Use continuity on the fixed contours as
before. Since $1.712-\eta\log4>1.4607+.25$, (13)
still gives nonvanishing. For the upper bound use
$|T(2)|\le 2^{J+1}e^{d/4}$ and
$1.4606-1.199-.25-\eta\log2>.011$.

## Dimensions and prime windows

For all sufficiently large $N$, $J<n$ and the identities
(R4)–(R6) still hold with $\deg R,\deg Q\le J-1$.
The polynomial part integrated against $P$ has degree
at most $J-1<n$. The map (R5) is still onto by the first
twelve coordinates in the subspace $T(2)=0$, and its
kernel consists of the stated double-root polynomials.
This proves the claims on $K_J$ and on formal rank.

In [the arithmetic proof](arithmetic.md), the omitted primes
in A with $l\le J$ cost at most the prime weight of
$[(5N-J)/k,5N/k]$, or $J/k+o(N)$ by the prime number theorem.
In B, $l-2r=(k+2)p-7N$, so the corresponding weight is at
most $J/(k+2)+o(N)$. All the endpoints are comparable
with $N$, hence these estimates apply also to varying $J$.
Consequently the $F_N$ of (A8) has
$$
 \liminf d^{-1}\log F_N
 \ge29/105-\eta\sum_{k=1}^4(1/k+1/(k+2))>.2755 .
$$
This exceeds $.25+\eta\log2$. Thus $T(2)=0$ for all short
solutions at sufficiently large indices, as stated.
The argument that the projected row is then formally zero
for fixed slope also carries over with the same bounds.
