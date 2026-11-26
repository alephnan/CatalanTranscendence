# DET-0003 claim review for the shifted quadratic determinant

For every integer $k\ge0$, the primitive positive-leading polynomial $P_k$ proportional to $F_k(X)=\det(H_k(X)+JH_{k+2}(X)J)$ has degree two and $P_k(G)>0$. Its quadratic resultant score $S_k=\|P_k\|_1|P_k(G)|$ satisfies

$$
S_k>1\quad(k\ge0),\qquad S_k>\frac{k^4}{576}\quad(k\ge5).
$$

**Obstructed.** Every subsequence with unbounded indices has scores bounded away from zero, and $S_k\to+\infty$ as $k\to\infty$. This closes the requested family for DET-0001's sufficient condition for excluding exact algebraic degree two. The arithmetic degree of $G=\beta(2)=L(2,\chi_{-4})$ remains open here.

This is the steward handoff for the reserved directory. PR #3 already gave the all-index positivity proof, the nine pairs of quadratics and the bound $S_k>1/576$ for $k\ge5$. Its advisory review identified the constant coefficient's fourth-order denominator. The calculation below makes the surviving exponent exact and its elementary growth consequence explicit. PR #7 separately states the stronger asymptotic $S_k=\exp(16k+o(k))$ for this specialization. The elementary proof below uses only the moment identity and Bertrand's postulate. [PR #3 proof](../DET-proposal-alephnan-20261122-jshift/proof.md) · [Advisory review](https://github.com/alephnan/CatalanTranscendence/issues/2#issuecomment-7076147092) · [PR #7 theorem](../DET-proposal-alephnan-20261122-fixed-shifts/proof.md)

## 1. Degree and coefficients over the rationals

Write $a_j=(2j+1)^{-2}$, $s_0=0$, $s_j=\sum_{m=0}^{j-1}(-1)^m a_m$, and $\varepsilon=(-1)^k$. Induction in $U_{j+1}=a_j-U_j$ gives $U_j(X)=(-1)^j(X-s_j)$. Put

$$
h=s_k+s_{k+2},\qquad \ell=s_{k+2}+s_{k+4},\qquad d=s_{k+1}-s_{k+3}.
$$

Direct substitution in the two defining matrices gives

$$
H_k+JH_{k+2}J
=\begin{pmatrix}
U_k+U_{k+2}&U_{k+1}-U_{k+3}\\
U_{k+1}-U_{k+3}&U_{k+2}+U_{k+4}
\end{pmatrix}
=\varepsilon\begin{pmatrix}2X-h&d\\d&2X-\ell\end{pmatrix}.
$$

The coefficient matrix of $X$ is $2(-1)^k I_2$. Since $\varepsilon^2=1$, the raw ascending coefficients of $F_k$ are

$$
(h\ell-d^2,\;-2(h+\ell),\;4).
$$

Let $L$ be the positive least common multiple of the reduced denominators and $g$ the positive gcd of the coefficients of $LF_k$. The primitive integer representative is $P_k=(L/g)F_k=(A_k/4)F_k$, where $A_k=4L/g>0$ is its leading coefficient. Both polynomials have degree exactly two. For example,

$$
F_0(X)=\frac{3950656}{2480625}-\frac{19744}{3675}X+4X^2,\qquad
P_0(X)=987664-3331800X+2480625X^2.
$$

Here $L=2480625$, $g=4$ and $\|P_0\|_1=6800089$. The content division matters because the score scales quadratically with the multiplier.

## 2. Strict positivity and the size of the raw determinant

ENC-0001 gives, for every $j\ge0$,

$$
u_j=U_j(G)=\int_0^1 x^{2j}\frac{-\log x}{1+x^2}\,dx
>\frac{1}{2(2j+1)^2}.
$$

The strict inequality uses $1/(1+x^2)>1/2$ on $(0,1)$. With $v=(1,x^2)^\top$ and $w_k=x^{2k}(-\log x)/(1+x^2)$, one has $H_k(G)=\int_0^1 w_k vv^\top\,dx$. For a nonzero real vector $z$, the square $(z^\top v)^2$ is positive except at finitely many points of $(0,1)$. Integrating with the positive weight $w_k$ proves positive definiteness. The same argument with weight $(1-x^4)w_k$ proves $R=H_k(G)-H_{k+2}(G)$ is positive definite.

Now $H_k(G)+JH_{k+2}(G)J=R+D$, with $D=\operatorname{diag}(2u_{k+2},2u_{k+4})$. Expanding the determinant gives

$$
\det(R+D)=\det D+D_{11}R_{22}+D_{22}R_{11}+\det R>\det D.
$$

Consequently, for every $k\ge0$,

$$
F_k(G)>4u_{k+2}u_{k+4}>
\frac{1}{(2k+5)^2(2k+9)^2}.
$$

The positive primitive multiplier transfers the sign to $P_k(G)$.

## 3. What survives at primes between the index and its double

Fix $k\ge5$ and any prime $k<p<2k$. Write $v_p$ for the exponent of $p$ in a rational number, with $v_p(0)=+\infty$. Among the odd bases $1,3,\ldots,2k-1$ there is exactly one multiple of $p$, the base $p$ itself. The four additional bases $2k+1,\ldots,2k+7$ of odd parity are strictly between $p$ and $3p$, since $2k+7<3(k+1)\le3p$. They are all prime to $p$. Thus each of $s_k,\ldots,s_{k+4}$ has the same term $\eta/p^2$ modulo the ring of rationals with denominator prime to $p$, where $\eta=(-1)^{(p-1)/2}$.

It follows that $h$ and $\ell$ each equal $2\eta/p^2$ plus a $p$-integral rational, and $d$ is $p$-integral. If $c_i=[X^i]F_k$, the coefficient formula gives

$$
p^2c_1\equiv-8\eta\pmod p,\qquad
p^4c_0\equiv4\pmod p.
$$

Both residues are nonzero because $p\ge7$. In particular $v_p(c_1)=-2$ and $v_p(c_0)=-4$. The minimum coefficient valuation of a primitive integer polynomial is zero at each prime. Applying this to $P_k=(A_k/4)F_k$ gives

$$
0=v_p(A_k)+\min\{-4,-2,0\}=v_p(A_k)-4.
$$

Hence $p^4$ divides $A_k$ exactly. This argument accounts for every factor removed as content. Looking at $c_1$ alone already forces $p^2\mid A_k$.

Bertrand's postulate supplies at least one such $p$ for each $k\ge5$, so $A_k\ge p^4>k^4$. Using $\|P_k\|_1\ge A_k$ and the strict Gram bound yields

$$
S_k\ge\frac{A_k^2}{4}F_k(G)>
\frac{k^8}{4(2k+5)^2(2k+9)^2}>
\frac{k^4}{576}.
$$

The last step uses $2k+5\le3k$ and $2k+9<4k$. For $k\ge5$, $k^4/576>1$. The exact finite intervals below establish $S_k>1$ also at $0\le k\le4$. The infinite conclusion follows from the prime and integral estimates. [P. Erdős, *Beweis eines Satzes von Tschebyschef* (1932), §5, pp. 197–198](https://users.renyi.hu/~p_erdos/1932-01.pdf)

**Small-prime check.** Below $k=5$ there are exactly four eligible pairs. At $(4,5)$ the singular terms in $c_1$ are $-8/25+2/225=-14/45$, because $2k+7=15$. The linear valuation rises to $-1$ while the constant valuation stays at $-4$. At $(2,3)$ the base $9$ introduces $1/81$ into $s_6$, and the linear valuation is $-4$. The complete exact checks use the order $(v_p(c_1),v_p(c_0),v_p(A_k))$.

| $(k,p)$ | Valuations |
| --- | --- |
| $(2,3)$ | $(-4,-8,8)$ |
| $(3,5)$ | $(-2,-4,4)$ |
| $(4,5)$ | $(-1,-4,4)$ |
| $(4,7)$ | $(-2,-4,4)$ |

## 4. Finite certificate at matched degree and index

For each $k=0,\ldots,8$, the two rows of the TSV give $F_k$ and the DET-0002 comparator $\det(H_k+U_k I_2)$. Each row contains the raw rational triple in ascending powers, denominator lcm, content, primitive integer triple, degree, height, $\ell^1$ norm, and exact rational intervals for $P(G)$ and $\|P\|_1|P(G)|$. Its last three fields are direct evaluations of the defining matrix determinant. [Exact paired certificate](certificate.tsv)

The replay checks both raw and primitive evaluations against the matrix recurrence at $X=-2/3,1/4,5/3$ for each family and index, giving 54 direct matrix comparisons. The shared ENC-0001 enclosure and interval Horner evaluation start at eight terms. Both signs first separate at 8 terms for $k=0$, 16 for $1\le k\le6$, and 32 for $k=7,8$ on this doubling schedule. All 18 reported intervals use 64 terms and have strictly positive lower endpoints. The TSV keeps the full fractions. The table below rounds lower endpoints down and upper endpoints up.

| $k$ | $S_k$ for the $J$ shift | DET-0002 score, same $k$ |
| ---: | ---: | ---: |
| 0 | $[1.161,1.162]\times10^{11}$ | $[5.884,5.885]\times10^2$ |
| 1 | $[1.516,1.517]\times10^{15}$ | $[7.752,7.753]\times10^5$ |
| 2 | $[4.006,4.007]\times10^{20}$ | $[1.238,1.239]\times10^{10}$ |
| 3 | $[6.276,6.277]\times10^{28}$ | $[5.414,5.415]\times10^{15}$ |
| 4 | $[8.143,8.144]\times10^{32}$ | $[2.155,2.156]\times10^{21}$ |
| 5 | $[1.440,1.441]\times10^{36}$ | $[4.395,4.396]\times10^{28}$ |
| 6 | $[2.250,2.251]\times10^{47}$ | $[9.903,9.904]\times10^{29}$ |
| 7 | $[1.819,1.820]\times10^{52}$ | $[2.885,2.886]\times10^{37}$ |
| 8 | $[3.307,3.308]\times10^{57}$ | $[1.863,1.864]\times10^{47}$ |

In every row the lower endpoint for the $J$ shift exceeds the upper endpoint for DET-0002. This ordering has been certified for these nine matched pairs. The growth bound in §3 applies to the $J$ shift by itself.

## 5. Replay and evidence

Run from the repository root with Python 3.10 or later and its standard library.

~~~sh
python -B approaches/determinants/work/DET-0003/replay.py
~~~

The default command rebuilds the TSV in memory and compares it with the saved file. The optional flag `--emit` prints the table. The self-check covers primitive normalization, the three matrix evaluations, the original PR #3 coefficients and value/score intervals, all nine matched score inequalities, and all 11 eligible prime/index pairs through $k=8$. [Replay source](replay.py) · [PR #3 exact certificate](../DET-proposal-alephnan-20261122-jshift/certificate.json)

| Input at base `24036bc74a0e4855e479d2b41289bed2475ec4bf` | Scope used and verification |
| --- | --- |
| [ENC-0001](../../../enclosures/README.md) | **Proved here** in the inherited track. Read the shifted moment identity for every $j\ge0$ and the positive-remainder enclosure for $N\ge0$. The new replay uses offset zero for $G$. Shared code blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. |
| [DET-0001 and DET-0002](../../README.md) | **Proved here** in the inherited track. DET-0001 bounds the nonzero resultant for a hypothetical exact degree $t$. Only $t=2$ is used here. DET-0002 supplies the comparator $\det(H_k+U_k I_2)$ with raw leading coefficient $3$. The replay verifies its primitive coefficients against its defining matrix. Comparator code blob `f7e8cc58127efe34697e877f6525287600ec539a`. |
| [PR #3](https://github.com/alephnan/CatalanTranscendence/pull/3) and [earlier review](../../../../docs/reviews/INDEX.md) | Submitted head `b4b52d51a727c2ca35476e78c81f726a30cbc1fd`, merged as `7d7efc9b1e7bb08e15e57c9d99a893047508739b`. Reused primitive normalization, Horner point evaluation and valuation helpers from `family.py` blob `a9a4670a5038db50ef017fa1b849c1809f068906`. Matched the earlier certificate, blob `cbead7fd8a2f3e88c7c6321bd35101cef342fccd`. |
| [PR #7](https://github.com/alephnan/CatalanTranscendence/pull/7) | **Source statement checked** for overlap. Submitted head `cd7b962e322c6bfae5c5985890dcd1958281ef62`, merged as `8c27496c9a814ae7ef0563a40dc22dae7f0e60f4`. Its theorem for fixed $F\in\mathbb Q(x)[T]$ specializes to $d=t=2$. The stronger growth rate is prior work and supplies no premise for §3. |
| [Bertrand's postulate](https://users.renyi.hu/~p_erdos/1932-01.pdf) | **Source statement checked** in Erdős (1932), §5, pp. 197–198. For each integer $n>1$ there is a prime $n<p<2n$. |

The 16 repository baseline tests, the saved 3,617-polynomial certificate and the local Markdown link checks passed. Separately, the eight PR #3 tests, its complete exact replay, and its advisory checker through $k=160$ passed. The advisory checker interpolates the determinant and tests 2,454 prime/index pairs. Those finite checks supplement the proof. The present review is an author-session mathematical check and an exact Python replay.

## 6. Registry handoff

**Record.** Reserved work scope `approaches/determinants/work/DET-0003/`. Rafael Guevara (@alephnan) assigned the question and is the registry steward. OpenAI Codex derived the partial-sum form, checked the prior proof and review, and prepared this local package. Exact runtime model and effort were not exposed. Local branch `review/DET-0003-shifted-determinant` starts at the base stated above. The session ran on 22 November 2026 in Mexico City (23 November UTC) with Python 3.12.2 and Git 2.46.0.windows.1 under the 60-minute foreground budget.

**Proposed entry and credit.** Cross-reference this reservation to `DET-proposal-alephnan-20261122-jshift`, retaining the original contribution, its advisory review and its provenance. Record **proved here / obstructed** for the elementary bound in §3 and **finite certificate** for the nine comparisons. Rafael retains the stable-ID reconciliation and admission decision. The three files owned by this handoff are this claim review, the replay and its TSV. [Original contribution and credit](../DET-proposal-alephnan-20261122-jshift/README.md)

**Remaining implication.** If $G$ were quadratic with primitive minimal polynomial $a(X-G)(X-G')$, DET-0001 would force $\|P\|_1|P(G)|\ge (|a|\max(1,|G'|))^{-\deg P}$ whenever $P\in\mathbb Z[X]$ and $P(G)\ne0$. To exclude exact degree two by this criterion still requires a different bounded-degree family with nonzero evaluations and scores tending to zero. Transcendence would require excluding every finite algebraic degree. Algebraicity would require an exact nonzero relation over $\mathbb Z$. This handoff stops with the specified $2$-by-$2$ determinant.
