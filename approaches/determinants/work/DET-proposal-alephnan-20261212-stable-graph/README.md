# DET-20261212.stable-graph · Common divisors in the split Catalan pencil

**Proved here, rung none.** For Catalan's constant $G=L(2,\chi_{-4})$, a bounded corank on 33 prime intervals yields a common divisor of log rate $28.26429\ldots$ per $N$ for integral pairs preserving shifts on either side of the split moment matrix.

**Statement.** At $(58,9,3,5,3)N$ for every sufficiently large integer $N$, the reduction of $p^2B$ has corank at most $125$ for each prime in the [stated intervals](proof.md). Shifts through $125$ with the specified end zeros give the divisor everywhere on $u$ or $a$. Shifts through $250$ also work away from the stated boundary. For $59N<2p<78N$ a fixed triangular transformation gives paired support and recovery modulo $p^2$ from $10N+125$ low coefficients.

**Decision.** The [relation estimates](relations.md) reduce the dimension of the common space for two concatenated vectors to fifteen at height $e^{418N}$ and error $e^{-N/16}$. The additional profile (S5) gives nine for complete arrays under the stated shifts and five for prefixes through label $\lfloor N/10\rfloor$. For sublinear prefixes under the stated hypotheses, the zero-product test for a proposed quadratic reaches log norm $167.66N$. Constructing a nonzero witness at unbounded indices remains **open**.

**Check.** The [raw formulas](digits.md) reproduce the leading digit of #152, and the [finite certificate](certificate.md) tests the coordinate constraints needed by the step-two Casoratian, including endpoint orders larger than $p$. The [scope](scope.md) distinguishes the unreviewed prefix calculation #164 from the explicit assumptions used here. Run with Python 3.10+ and the standard library, assertions enabled.

```sh
python3 -B replay.py | diff -u output.txt -
```

Request incorporation of the [single theorem and its applications](knowledge.json) subject to review. No short-pair existence theorem or exclusion of quadratic values is claimed.
