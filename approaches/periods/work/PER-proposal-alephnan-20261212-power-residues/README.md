# One residue at a prescribed cutoff for powers of Catalan's constant

**Proved here, attained rung none.** Catalan's constant
$G=L(2,\chi_{-4})$ is transcendental if and only if the
single residue test (22) succeeds at unbounded integers $n$.
The [degree-two test (23)](proof.md) uses just three
coordinates and is equivalent to exclusion of degrees one
and two. **Unbounded success is open in both tests.**

## What to construct

Compute the rational diagonal recurrence
[(2)](endpoints.md) to $N=2n^2$. Set $h=n$ and use the
explicit $T,\epsilon$ from [(8)](lattice.md). Seek one
integer $b$ of magnitude at most $T$, divisible by $n+1$,
such that
$$
  \operatorname{dist}\left(bR_N^i-\mathbf1_{i=n},(n+1)\mathbb Z\right)
                            \le\epsilon/2\quad (1\le i\le n).
$$
Only modular remainders of integers are needed. An equivalent
unbounded test uses bounded integer combinations of rational
rows instead. This extends the two-moment approach of
[the elliptic test](../PER-proposal-alephnan-20261212-prime-carries/joint.md)
to all powers, with a prescribed stopping index.

[The proof](proof.md) handles the leading-rate equality by
comparing an irreducible factor with an earlier index chosen
from its degree and Mahler measure. The [finite transference
bounds](parity.md) also give exact eventual counts at any
modulus, including parity. The [fixed-degree cutoff
formula](exponents.md) recovers both polynomial approximation
exponents when the powers are independent.

[Exact controls](controls.md) cover every residue for
$2\le n\le10$ in (22) and four sizes in (23). These are
**finite certificates** only. The unresolved task is to
construct the single indicated residue at unbounded sizes
without assuming a bound on polynomial approximation to $G$.

[Scope and predecessors](scope.md) · [Claim record](knowledge.json)

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~
