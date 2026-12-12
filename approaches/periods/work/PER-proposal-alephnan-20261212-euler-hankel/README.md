# Euler–Hankel determinants for a Catalan trace

**Proved here, rung none** — Euler–Hankel determinants for a trace
of $G=L(2,\chi_{-4})$ retain the trace’s Taylor denominator rate,
but their primitive integer linear forms at the value grow in
absolute value.

For each fixed odd $K\ge3$, use $U(x)=Z_K(-x)$, Euler derivative
$D=x\,d/dx$ and indices $J_N=\{0\}\cup\{2,\ldots,N\}$.
Take the determinant $E_N$ of $(D+1/2)^{j+k}U/(j!k!)$ on those
indices. The log of the least integer clearing all rational Taylor
coefficients at zero through degree $M$, jointly for any fixed
nonempty set of sizes $N\ge1$, is $(4/K+o(1))M$.

[Theorems 1 and 2](proof.md) give the prime-power bound and
$|E_N(x)|\le C_K^N 2^{-N^2/2}$ on $|x-1|\le1$. Moreover
$E_N(1)=\alpha_N G+\beta_N$ with rational coefficients each at most
$C_K^N2^{-N^2}$ in absolute value. The gap removes the first derivative
constant.

[Theorem 4](real.md) gives
$(-1)^{N(N-1)/2}\alpha_N>0$ and
$\beta_N/\alpha_N=(\pi/8)\log N+O_K(1)$.
This rules out small values after any nonzero scaling to integers,
regardless of common numerator content. The obstruction persists for
$K=o(\log\log N)$. Combinations across sizes or faster growth of
$K$ would require separate estimates.

[Theorem 3](target.md) gives a specialization cost for $K=3$.
For $p=23509$ and every $N=(p-1)p^{a-1}-1$ with integer $a\ge1$,
$v_p(\alpha_N)=1-N^2-2v_p(N!)$. The proof changes to a binomial
basis and orders the reduced matrix by lower residues. The pair
denominator has the [all-prime bound (9)](target.md) and costs
$N^2-1+2v_p(N!)+O(\log N)$ powers of $p$.
A separate **finite certificate** gives the exact formula for
$v_p(\alpha_N)$ at every odd $3\le N\le513$.

The unreviewed [trace theorem, §2](../PER-proposal-alephnan-20261211-trace-series/proof.md),
PER-20261211.trace-series at
`466d07612b41826fda7f069b4fe25056935850b8`,
reports rate $4H_N/K$ for ordinary powers. The determinants use a
single delay and save the harmonic factor by Vandermonde divisibility.
[Inputs](inputs.md) are rederived here. [Scope](scope.md) records
the assignment, author, base and comparisons.
[Claim record](knowledge.json) requests incorporation of the four
scoped results. No existing claim is superseded.

## Replay

Run from this directory on Python 3.10+ with the standard library.
The [self-check](replay.py) uses exact arithmetic for the certificates.
Tested on Linux, Python 3.14.7. Displayed decimals are rounded.

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~
