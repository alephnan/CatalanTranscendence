# Two irrationality exponents for Catalan’s constant shifted by a twelfth of the square of pi

## 1. Rate check

**Theorem (proved here, proposed for review).** Write
$$
 G=L(2,\chi_{-4})=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
 X_\kappa=G-\kappa\frac{\pi^2}{16},\qquad \kappa\in\{4/3,-4/3\}.
$$
Here $\chi_{-4}$ is the primitive odd character of conductor four.
For either sign, each real $\mu>3691050/5293$, every sufficiently
large positive integer $q'$ and every integer $p'$ satisfy
$$
                 |X_\kappa-p'/q'|>(q')^{-\mu}.
$$
In particular both $G-\pi^2/12$ and $G+\pi^2/12$ are irrational and
their irrationality exponents are at most $3691050/5293<698$.
These are two slopes toward M2. The rung affected is **none**.

Use $N=1,2,\ldots$, $n=40N$. In [the polynomial matrix (R1)](rank.md) take
$$
            (n,b,q,g,h,r,k)=(40,6,0,6,3,6,1)N.
$$
Each of the $n$ moment columns is paired with a new column encoding a
relation between the expansions at zero and infinity. These contact
columns remove $\pi^2$ at the desired argument. They also give
an extra linear dependence for one class of primes modulo four.
On the analytic side we estimate a determinant of five simultaneous
sets of local Taylor conditions by a Dirichlet integral.

Use the rational-approximation test of [Litsey G239, Proposition 2.1][g239]
in the explicit form proved in §3. For polynomial degree $\le dn$,
log radius $-\rho n$, log clearing at most $(\Lambda+o(1))n^2$ and
log absolute determinant at most $(-D+o(1))n^2$ on that disk,
the necessary inequalities for our test are
$$
 \eta=D-\Lambda>0,\qquad \mu>d\rho/\eta .
$$
There must be a nonzero minor **at the rational input** for every
sufficiently large scale. Use
$$
 d=33/40,\quad \rho=4.474,\quad
 D=2.193771,\quad \Lambda=2.188478,\quad
 \eta=0.005293,\quad d\rho/\eta=3691050/5293.
$$
We use common upper bounds on clearing throughout. After clearing, divide
any nonzero polynomial by its coefficient gcd and take positive leading
coefficient. This can only improve the decay estimate.

**Finite controls.** For the undeleted determinant $P$ in the reduced
matrix of [the rank proof, §6](rank.md), let $k_*$ be the rational
multiplier making $k_*P$ primitive with positive leading coefficient.
Here and only here the two smaller sizes round the proportions. They use
$(n,b,g,h,k)=(10,2,2,1,0),(20,3,3,2,1)$, followed by $(40,6,6,3,1)$.
Always $q=0,r=g$. The last three columns are $-\log |P(X_\kappa)|$,
$\log |k_*|$ and $-\log |k_*P(X_\kappa)|$ divided by $n^2$.

| $n$ | $\kappa$ | Degree | Raw decay | Primitive cost | Net |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | $4/3$ | 8 | 1.9515674 | 1.8712673 | 0.0803002 |
| 10 | $-4/3$ | 8 | 1.9273382 | 1.8348622 | 0.0924760 |
| 20 | $4/3$ | 16 | 2.0205845 | 1.9529300 | 0.0676545 |
| 20 | $-4/3$ | 16 | 2.0178499 | 1.9757732 | 0.0420767 |
| 40 | $4/3$ | 33 | 2.0896905 | 2.0678856 | 0.0218048 |
| 40 | $-4/3$ | 33 | 2.0896803 | 2.0531210 | 0.0365593 |

[Exact records and checks](scope.md) specify the normalization, intervals
and replay. The logs in this table are diagnostics. No finite-size
assumption or extrapolation enters the asymptotic bound.

## 2. The three estimates

For clarity, a permitted minor deletes the same number $0\le e\le6$
of first-component rows and moment columns in the full matrix.
In particular every contact column is retained.
The following estimates are all proved in this directory.

1. **Rank.** For every $x\in\mathbb C$, [§§2–6 of the rank proof](rank.md)
give a permitted minor with nonzero determinant at $x$. Each permitted
minor has determinant in $\mathbb Q[x]$ of degree $\le 33N-e$. A
five-component differential system bounds the corank by six, allowing
for an exceptional proportionality of two components. The second-component
tail and the residual contact columns are independent separately,
which lets us choose exactly these types of deletions.
2. **Arithmetic.** [Formulas (1)–(12)](digits.md) and
[the prime count (A)](arithmetic.md) give a common positive integer
multiplier, including $(33N)!$, of log at most $(\Lambda+o(1))n^2$
clearing all polynomial coefficients for each sign. In (11a) one
has $(-1)^{(p-1)/2}\kappa=4/3$ for exactly one of the two odd prime
classes. The [arithmetic calculation](arithmetic.py) checks a lower
sum for the resulting divisibility savings on 544 intervals.
3. **Analysis.** At $x=X_\kappa+\omega$ add $\pi^2/4$ times the
corresponding contact column to each retained moment column.
By [equation (3)](digits.md) the new moments are definite integrals
with an added term $4\omega W_j$. [Equations (M2)–(M7)](matrix.md)
express this determinant by local Taylor conditions with a small
change of frame at zero. Bounded deletions are covered by adding
ordinary evaluation points and extracting coefficients in the
parameters. The [energy lemma (E3)](energy.md) gives an upper bound
for the determinant through the squared gradients and endpoint values
of real weights in holomorphic frames. The [trial calculation (S5)](surface.md)
and [integer data](trial.txt) give the claimed $-D$ per $n^2$.
On a separating curve the spread in these weights is at most $4.473344$
per $n$ before smoothing. The strict slack below $\rho$ allows the
perturbation $|\omega|\le e^{-\rho n}$ throughout the argument. Thus
[the estimate (M7)](matrix.md) holds for every permitted minor.

The uniformity in the third result is essential. The minor chosen
in the first result can depend on $N$ and on the input.

## 3. The rational input

Fix a sign and a real $\mu>d\rho/\eta$. Choose constants
$$
                     d/\eta<u_1<u_2<\mu/\rho.
$$
For every sufficiently large $q'$ the interval
$[u_1\log q',u_2\log q']$ contains a positive multiple $n$ of 40.
If $|X_\kappa-p'/q'|\le(q')^{-\mu}$, this rational lies in the disk
of §2 since $\rho n\le\mu\log q'$. Select the minor at that input.
Let $T$ be its primitive polynomial as in §1. Then
$$
 \begin{aligned}
  1&\le |(q')^{33N}T(p'/q')|\\
   &\le\exp\!\big(dn\log q'+(-\eta+o(1))n^2\big)\\
   &\le\exp\!\big((d/u_1-\eta+o(1))n^2\big).
 \end{aligned}
$$
The first inequality uses integrality and nonvanishing, with
no need for $p',q'$ to be coprime. The last expression tends to
zero, a contradiction. This proves the theorem, including
irrationality since an exact fraction would give equality of the
two numbers at arbitrarily large denominators. The threshold for
$q'$ is ineffective here.

## 4. Why the argument stops

The [quarter-progression manuscript, §1][quarter] concerns
$c=\pm1/48,\pm1/16,\pm13/144,\pm5/48$ for $G-c\pi^2$.
Here the slopes are $c=\pm1/12$. For general rational $\kappa$,
(11a) need not hold in either prime class. Knowing irrationality at
finitely many slopes leaves the possibility of a rational relation
at another slope.

Also, Cauchy's estimate on the disk gives at best the following
direct coefficient budget. In powers of $x-X_\kappa$, each coefficient
of $T$ is bounded by $\exp((d\rho-\eta+o(1))n^2)$.
Passing to powers of $x$ costs $\exp(O(n))$ in the sum of absolute
coefficients since $X_\kappa$ is fixed. Hence
$$
 \log\|T\|_1\le(3.685757+o(1))n^2 .
$$
Even for one additional fixed conjugate this upper budget exceeds
the decay by $3.680464n^2$ at leading order. This calculation concerns
the shifted numbers only. The degree of $G$
over $\mathbb Q$ remains open.

[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[quarter]: https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/proof.md
