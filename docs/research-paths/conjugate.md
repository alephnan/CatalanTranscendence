# Bound the prime-index determinant at the other conjugate

**Active arithmetic question.** For the unshifted prime-index pencil, let $q_p$ be the positive leading coefficient of the primitive polynomial, equivalently the common denominator of its monic coefficients. A lower limit of $p^{-2}\log q_p$ below $2452.24$ would exclude exact degree two. The signed evaluation at an actual conjugate also remains open. The historical prompt below records the initial mixed-minor approach. [Proof and normalization, PR #94](https://github.com/alephnan/CatalanTranscendence/pull/94)

<details>
<summary>Original mixed-minor assignment</summary>

**Question.** Can the mixed moments control the large Taylor coefficients of Litsey's actual determinant after accounting for its content? This is the lead assignment for excluding exact degree two. Work under `approaches/determinants/work/DET-proposal-<handle>-<date>-conjugate-minors/`. Follow [issue #9](https://github.com/alephnan/CatalanTranscendence/issues/9).

**Inputs.** At a prime $p$, use Litsey v7 (2.3), (2.4) and (3.5), with $(58,9,3,5,3)$, $Q_p=(53p)!\,D_p\det(A_p^0+XL_p)$ and $m=\deg Q_p\le53p$. Theorem 5.1 with the clearing in section 8(d) bounds $|Q_p(x)|$ by $e^{-\eta p^2}$ on $|x-G|\le e^{-\rho p}$ for large primes, where $\eta=54.68745$ and $\rho=278.376313578$. These are source inputs. The eventual nonvanishing argument for fixed algebraic arguments and its scope are in `DET-proposal-alephnan-20261122-prime-factors` at `072958a1225ea8d1ced55e30cb7cb2d3ae1c063f`. Its use here is subject to review. [Litsey v7](https://hexagonmath.org/pdf/2610.00187v7) · [PR #10, sections 1–4](../../approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/proof.md)

Suppose $G$ has primitive quadratic minimal polynomial with leading coefficient $a>0$ and trace $r\in\mathbb Q$. Write $C_p$ for the positive integer content of $Q_p$. For each fixed possible trace one needs infinitely many primes on which
$$
a^m |Q_p(G)Q_p(r-G)|/C_p^2 < 1.
$$
The nonzero resultant for the primitive polynomial makes that impossible. The primes can depend on the trace. [DET-0001](../../approaches/determinants/README.md)

**Start above order $p/3$.** Put $b_{p,j}=[Y^j]Q_p(G+Y)$. Rescale the interval in the source bound to $[-1,1]$ and apply the first-derivative Markov inequality $j$ times. This gives
$$
|b_{p,j}|\le e^{-\eta p^2}(m^2e^{\rho p})^j/j!.
$$
For each fixed $R\ge1$ and $j\le p/3$ the logarithm of $|b_{p,j}|R^j$ is at most $(-\eta+\rho/3)p^2+O_R(p\log p)$. The exponent is below $38.11$, strictly less than $\eta$. Summing these terms costs only $O(\log p)$ in the logarithm. One can take $R=\max(1,|r-2G|)$ for the conjugate evaluation. This estimate uses no cancellation and $C_p\ge1$. [Harris, Theorem 1, first derivative](https://www.ms.uky.edu/~larry/paper.dir/markov.baks/markov.pdf)

**First 60-minute task.** Expand $b_{p,j}$ by multilinearity, using $j$ columns of $L_p$ and the other columns of $A_p^0+GL_p$. Keep the common scalar $(53p)!\,D_p$ exactly once. Isolate the highest surviving order after the row symmetries in Lemma 2.1, or bound a named subrange of $p/3<j\le m$. Begin with its signed minor formula. As a finite index check, interpolate a small principal block of the $N=1$ pencil at rational arguments and compare it to the column expansion at a rational center. The [base reconstruction](../../approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/base_matrices.py) supplies the rational part. Obtain the linear part from (2.3)–(2.4). $N=1$ is an indexing check only.

**Success or stopping rule.** A sufficient majorant would put $\sum_{j>p/3}|b_{p,j}|R^j/C_p^2$ below $e^{(\eta-\epsilon)p^2}$ for some $\epsilon>0$ along infinitely many primes for each fixed $R$. A first contribution may cover only a specified band. If an estimate exceeds the budget, report the minor, scalar or content estimate responsible and quantify the excess. Failure of an absolute-value bound leaves signed cancellations open. Check any argument using just scalar divisibility and interval size against the [quadratic control](../../approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/quadratic-control.md).

</details>
