# Fixed-shift Catalan determinants have exponential primitive values

A fixed determinant made from finitely many shifted tails cannot supply the small integer-polynomial values required by the project's resultant criterion. For the quadratic determinant studied in PR #3, the earlier explicit lower bound was $1/576$ for all $k\ge5$. The present proof gives its exact exponential rate,
$$\|P_k\|_1\,|P_k(G)|=\exp(16k+o(k)).$$
[Proof and hypotheses](proof.md) · [Predecessor](../DET-proposal-alephnan-20261122-jshift/proof.md)

## Claim for review

Fix $F(x,T)\in\mathbb Q(x)[T]$ of degree $d\ge1$ in $T$. Form the primitive, positive-leading integer polynomial $P_k(X)$ proportional to $F(k,U_k(X))$, where $U_k(X)=(-1)^k(X-s_k)$ and $s_k$ is the $k$-term partial sum of $G=\beta(2)=L(2,\chi_{-4})$. For every sufficiently large integer $k$, the specialization is defined, $\deg P_k=d$ and $P_k(G)\ne0$. For each fixed target degree $t\ge1$,
$$
|P_k(G)|=\exp(4dk+o(k)),\qquad
\|P_k\|_1=\exp(4dk+o(k)),\qquad
|P_k(G)|\,\|P_k\|_1^{t-1}=\exp(4dtk+o(k)).
$$
Every fixed-size determinant of fixed polynomial expressions in a finite set of integer shifts $U_{k+j}$ with coefficients in $\mathbb Q(k)$ reduces to this case, a rational scalar, or zero. The proof applies regardless of positivity. Each formula has its own asymptotic threshold.

**Proved here / obstructed, proposed for review.** The reduced denominator of $s_k$ has logarithm $4k+o(k)$. Primitive normalization retains its $d$th power up to polynomial factors. A single fixed expression can cancel only finitely many orders of the tail expansion. The auxiliary transcendence statement in the proof concerns a *formal series over the function field* $\mathbb Q(x)$. The numerical constant $G$ and its exact algebraic degree remain **open**.

## Dependencies and comparisons

The research started at `8ccf1a953243cdf67297e4e575fcfc02934c3d4d`. The submission base is `bb49c7b4144bed43d1d39359889c039bd07e9a0c`, which incorporates the advisory review ledger and two review scripts from PR #5. All mathematical inputs and imported code below have identical Git blobs at both revisions.

| Input | Statement, source and status |
| --- | --- |
| ENC-0001 | The positive integral for every integer offset $k\ge0$ supplies the full expansion. Its geometric-remainder proof was read at the base. Arithmetic checks use the shared enclosure, blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. Its original project status is **proved here**. [Track proof](../../../enclosures/README.md) |
| DET-0001 | For a hypothetical algebraic value of $G$ of exact degree $t$, the resultant gives a positive lower bound on $\lvert P(G)\rvert\,\lVert P\rVert_1^{t-1}$ for nonzero evaluations of bounded-degree integer polynomials. This inherited **proved here** statement identifies the score whose decay would exclude that degree. [Track proof](../../README.md) |
| DET-0002 and `DET-proposal-alephnan-20261122-jshift` | Comparisons. Both have fixed coefficients rational in the index after translation into the tail variable. The second determinant was submitted at `b4b52d51a727c2ca35476e78c81f726a30cbc1fd` and incorporated at `7d7efc9b1e7bb08e15e57c9d99a893047508739b`. Its matrix evaluator and primitive normalization are used in the replay, blob `a9a4670a5038db50ef017fa1b849c1809f068906`. The family-specific obstruction has an advisory review. [PR #3](https://github.com/alephnan/CatalanTranscendence/pull/3) · [Pinned review](https://github.com/alephnan/CatalanTranscendence/issues/2#issuecomment-7076147092) |
| Prime number theorem | **Source statement checked.** Theorem 6 in Tao's 12 February 2021 notes gives $\psi(x)=x+o(x)$ as real $x\to\infty$. Section 1 of the proof derives the version for $\vartheta$ and treats the primes that can cancel in this particular sum. [Source](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) |

A literature comparison included fixed rational corrections to partial sums and hypergeometric recurrence approximations to $G$. Zeilberger discusses rational corrections of prescribed degree on pp. 18–19. Zudilin's construction uses a second-order recurrence. The claim here concerns the specified fixed-shift class. Historical priority is unverified. [Zeilberger, pp. 18–19](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/derrida.pdf) · [Zudilin, v3](https://arxiv.org/abs/math/0201024v3)

## Exact checks

Run from the repository root with Python 3.10 or later.

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261122-fixed-shifts/replay.py --check
~~~

**Finite certificate.** [The replay](replay.py) reconstructs [the saved output](certificate.json). The following checks were performed with Python 3.12.2 on Windows and Git 2.46.0.windows.1.

- For $1\le k\le160$, all 5,040 pairs with odd prime $p\le2k-1<p^2$ satisfied the congruence obtained by isolating its multiples. There were 4,993 unit cases and 47 with cancellation. In particular $v_{11}(s_{28})=v_{19}(s_{48})=-1$. These exceptions test the quantifier “for fixed $\delta$ and sufficiently large $k$” in the denominator proof.
- At 376 combinations of reduced rational center, sign and integer polynomial, the primitive leading coefficient matched the predicted content calculation. At $k=3$, the model $(2k-1)^2T-1$ reduces to $9X-8$ in primitive form. This example tests a prime dividing the leading coefficient and the original denominator.
- The expansion from the moment integral agrees with the formal shift equation through inverse power 24. The examples include a rational correction cancelling the first three nonzero asymptotic terms and a cubic with a repeated factor.
- All 16 recorded polynomials have sign-separated rational intervals. The four families at $k=3,8,17,32$ are the previous tail, the three-term correction, PR #3's quadratic, and the cubic $T(8k^2T-1)^2$. Each value was enclosed via both $G$ and the shifted tail with 100 terms. The certificate gives ascending primitive coefficients, degree, height, coefficient norm, rational value bounds and the quadratic score. For PR #3 it also checks the raw polynomial against the original matrix at three rational arguments per index.
- The repository verifier passed all 16 baseline tests and reproduced the saved 3,617-case enclosure scan. The predecessor's eight package tests and full certificate replay passed. The infinite limits follow from the proof in sections 1–4.

## Record and next obligation

Provisional result `DET-proposal-alephnan-20261122-fixed-shifts`, determinants track, 22 November 2026 UTC. Rafael Guevara (@alephnan) directed the research and requested submission. One OpenAI Codex session derived the proof, wrote the replay and checked the result. Exact model and reasoning effort were not exposed. Independent mathematical review is pending. The foreground budget was 60 minutes with a final verification allowance of 15 minutes. [Task issue #6](https://github.com/alephnan/CatalanTranscendence/issues/6)

The submission branch is `research/DET-proposal-alephnan-20261122-fixed-shifts`. Its entire write scope is `approaches/determinants/work/DET-proposal-alephnan-20261122-fixed-shifts/`. The open-issue and PR check found the earlier single-family obstruction, the bounded-length enclosure result and the advisory-review record. Growing matrix size is a separate research question. The initial falsification tests targeted cancellation by primes and cancellation of the full formal series. The stopping condition was a proof for the fixed class or an identified missing estimate.

**Integration proposal.** Record the exact $4dt$ score exponent for fixed formulas and its $16$ specialization for PR #3. Credit the ENC-0001 and DET-0001/0002 predecessors, the contributor to PR #3, Rafael's direction and the Codex-assisted proof. The requested admission is validated incorporation of this scoped obstruction after maintainer review. A review should check the order of limits in section 1, the leading-coefficient primes in section 2 and the minimal-polynomial comparison in section 3.

**First research obligation beyond this class.** For a growing-size integer determinant $R_n$ and a hypothetical quadratic minimal polynomial $aX^2+bX+c$ for $G$, write $G'$ for the other conjugate. Estimate $|a|^{\deg R_n}|R_n(G)R_n(G')|$ with the actual primitive normalization. A proof that this quantity is positive and less than one for some $n$ would contradict the nonzero integer resultant for that candidate. A degree-two exclusion requires such a contradiction for every possible quadratic minimal polynomial. The present result explains why keeping the same finite set of shifts and the same formula cannot yield that small-value mechanism.
