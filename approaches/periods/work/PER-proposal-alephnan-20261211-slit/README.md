# Removing one branch for every rational slope

**Proved here, rung none.** For Catalan's constant $G=L(2,\chi_{-4})$,
one pair of rational Taylor series represents every $aG+b\pi^2$,
$a,b\in\mathbb Z$, $a\ne0$, with a square-root singularity removed
by the correct constant and an exact reduced denominator log-rate
of $5/6$.

Let $Q=1-6x+x^2$ and $\alpha=3-2\sqrt2$. With $F$ from
[Theorem 1](proof.md), $(X-F)/\sqrt Q$ is regular at $\alpha$
along the positive interval exactly when $X=aG+b\pi^2$.
The first two denominator factors of a prime $p\ge5$ with $p\nmid76a$
enter at $2p+1$ and $3p$. The all-index multiplier for an integral
initial value is $D(N/2)D(N/3)$, where $D(u)$ is the lcm through
$\lfloor u\rfloor$. [The proof](delay.md) also gives the exact rate
for every fixed polynomial in the series.

[Earlier trace corrections, §2](https://github.com/alephnan/CatalanTranscendence/blob/77b17daef3df97bae7b5f4b42705fc0f2fde7b29/approaches/periods/work/PER-proposal-alephnan-20261211-trace-series/proof.md)
make the source rate arbitrarily small while retaining a common
continuation neighborhood. Here an arithmetic hypothesis on the value
selects a branch extending across a specified point.
[Theorem 2](letters.md) proves uniqueness up to scaling of the
delayed logarithm within a stated class of torsion divisors. [Theorem 3 and Corollary 4](tame.md) extend the test to sums of
logarithmic differentials with torsion tame symbols. Among the stated
rational matrices, every other nonzero choice with rationally
normalized coefficients has rate $3/2$ or $3/2+(\log 3)/2$.

**Decision for M2.** These two series allow simultaneous
denominator estimates at an arbitrary rational slope. The remaining
logarithm at $-\alpha$ blocks direct radial decay. A successful
determinant would still require a nonvanishing proof and a positive
margin after all arithmetic costs. No irrationality at any slope or
algebraic degree exclusion is inferred.

[Exact replay](replay.py) · [Results](output.txt) · [Scope and
provenance](scope.md) · [Claims](knowledge.json)

From this directory run both checks.

```sh
python3 -B replay.py --check
python3 -B tame.py --check
```

[Rank certificates](tame.txt) verify six minors and the exact nullspaces. The author
replay on Python 3.14.7 compares independent expansions through degree
72, checks prefix bounds through 1800 and cubic powers through 450, and tests the
finite part of the orbit count through order 1000. We request scoped
incorporation of the stated claims.
