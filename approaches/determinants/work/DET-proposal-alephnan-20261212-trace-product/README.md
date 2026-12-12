# DET-20261212.trace-product · Four short quadratic relations

**Proved here, rung none.** If Catalan’s constant $G=L(2,\chi_{-4})$ has degree two, every four coordinates at the specified rates admit four independent short quadratic relations.

**Statement.** Take $\alpha$ quadratic with monic minimum polynomial $X^2-rX+\sigma$ over $\mathbb Q$ and four integral coordinate pairs $U,V$ satisfying [theorem (3)](proof.md). Their real errors decay at log rate at least $1/16$ per $N$, second coordinates have log size at most $418N+o(N)$, and they satisfy the given common odd and dyadic conditions. Eventually there are four rationally independent integral quadrics $P$ with coefficient norm at most $\exp(143.8N)$ and $P(V-\alpha U)=0$. Even on arbitrarily many simultaneous coordinates the span of these short relations has codimension at most six.

**Nonzero coefficient.** Under (3), if there is no nonzero simultaneous integral linear relation on the four $U,V$ positions of norm at most $\exp(107.45N)$, a quadratic relation exists at that smaller radius with $P(U)\ne0$. The [ratio test](nonzero.md) then recovers $\sigma=P(V)/P(U)$ under the hypothesis. With just the real bounds, the alternative holds at log radius $119.42N$.

At log radius $128.26N$ the same linear alternative or a nonzero leading coefficient satisfying $S=0$, $D_N^2\mid P(V)$ holds for every nonzero real target with (3), independently of quadraticity. For $r\ne 2\theta$ the primitive linear form for $rG-G^2$ has error below $\exp(-17.4N)$, possibly zero.

For every irrational real target a [construction](nonzero.md#5-sharpness-check-on-the-linear-alternative) realizes the nonzero coefficient alternative at unbounded indices. The coordinates satisfy the arithmetic profile and need not come from the matrix.

**Decision.** On substituting $\alpha=G$ hypothetically, the simpler trace and congruence test (6) must also give four independent relations, even at $r=2\theta$. The direct integer count only forces three. Certifying exactly three at unbounded indices for each proposed trace would suffice under the stated coprimality and size conditions. No such family is proved. Requiring $P(V)=0$ exactly blocks the earlier proposed nonzero coefficient in its stated range.

**Comparison.** DET-20261212.prefix-trace at `7a846049abc4ad4f4d36fe8134addea77c2362ca`, (T1)–(T2), and DET-20261212.stable-graph at `07bf3a0df7cd13e8e7e6860fca3ecda2214bab9a`, relations §§3–4, motivate the tests and rates. Neither unreviewed result is assumed. [Elimination](elimination.md) handles isolated points even in the presence of other components. A local [secant estimate](secant.md) excludes the twisted cubic alternative.

**Handoff.** See the [assignment, sources, replay and checks](scope.md) and [claim record](knowledge.json). With Python 3.10+ and standard library run

```sh
python3 -B replay.py | diff -u output.txt -
```

Please consider scoped incorporation after independent review. No algebraic degree is excluded.
