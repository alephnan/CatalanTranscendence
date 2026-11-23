# Mixed products cannot remove the fourth prime from Catalan square series

Write $F_d(x)=\sum_{n\ge0}x^{dn}/(2n+1)^2$ for positive odd $d$. Every product $F_aF_b$ has the same radial value $G^2$ at $x=-1$. Subtracting two such products can cancel an entire group of large-prime denominators. For example, $F_1F_5-F_3^2+F_5^2$ still has value $G^2$. For every prime $p\ge11$ the two contributions at $3p-3$ cancel. The first denominator divisible by $p^4$ occurs at **$4p-3$**. Its coefficient, multiplied by $p^4$, is $1/9$ modulo $p$. At $p=11$ this is coefficient 41. [Proof](proof.md) · [Exact coefficients](certificate.txt)

## Claim for review

**Proved here.** Take any fixed finite sum of unordered pairs $F_aF_b$ with polynomial weights in $\mathbb Q[x]$. At least one combined pair weight must be nonzero. Allow arbitrary polynomial-weighted corrections by the single $F_d$, products of four odd-dilated arctangent series, fourth-power diagonals, and a polynomial, as defined in (1). There are computable $K\ge1$, $r\in\mathbb Z$, and $c\in\mathbb Q^\times$ such that for every sufficiently large prime $p$ and every $j\ge1$, the first reduced denominator divisible by $p^{4j}$ occurs at $Kp^j+r$. At that index the coefficient has $p$-adic valuation exactly $-4j$ and scaled residue $c\bmod p$. This includes series with identically known zero endpoint and series with zero endpoint under a hypothetical quadratic relation. [Theorem and index calculation](proof.md)

**Obstructed.** Three lcm factors of any fixed positive linear scales cannot clear these coefficients, even with a fixed integer multiplier. Four factors suffice for polynomial weights. At degree two this rules out satisfying the coefficient hypothesis of Calegari–Dimitrov–Tang, Theorem 2.8.4, by mixing this family of representations of $G^2$. The algebraic degree and transcendence of $G=L(2,\chi_{-4})$ remain open here. The character is the primitive odd character modulo four, with no shift. [Denominator bounds](proof.md#3-consequence-for-coefficient-denominators)

**Proved here.** The specific ratio for $F_1F_3$ and $F_1^2$ proposed in PR #20 has two different limits along powers of two. The limits lie in $[0.715,0.732]$ and $[4.272,4.301]$. Thus the two sequences cannot cancel in fixed nonzero proportions on all sufficiently large dyadic indices. [Dyadic argument](dyadic.md)

## Examples and checks

Here $A_d(x)=\sum_{n\ge0}x^{dn}/(2n+1)$ and $D_h(x)=\sum_{n\ge0}x^{2hn}/(2n+1)^4$. All four examples below have radial value $G^2$. The odd $A_d$ have the same alternating limit at $-1$ by the alternating remainder bound, and all $D_h$ have the same absolutely convergent value there.

| Series | First index with denominator divisible by $p^4$, for sufficiently large $p$ | Scaled residue |
| --- | --- | --- |
| $F_1F_3$ | $2p-2$ | $1$ |
| $F_1F_3-D_2+D_4$ | $3p-2$ | $1/9$ |
| $F_1F_5-F_3^2+F_5^2$ | $4p-3$ | $1/9$ |
| $F_3F_5-A_1^2A_3^2+A_1A_3A_5A_7$ | $5p-4$ | $-2/3$ |

In the third example the first pair and the square each contribute one full-power term at $3p-3$. They cancel. Raising the first odd multiplier in $F_1F_5$ from one to three adds $p$ to the index and gives $1/9$. The next group of $F_3^2$ and the first group of $F_5^2$ occur later. For $p\ge11$ every input base through $4p-3$ is less than $p^2$. At $p=7$ the base 49 enters earlier, giving the first fourth power at index 24.

**Finite certificate.** The replay computes the groups in (3) for $k\le8$ by enumerating odd multipliers. Separately it multiplies the defining Taylor polynomials over the integers, reduces the coefficients to fractions, and searches from index zero. It checks seven mixtures at $p=11,13,17,19,23,29,31$, and the eighth-power indices 481 and 673 at $p=11,13$ for the third example. An additional control has leading residue 11. At $p=11$ its coefficient at $3p-3$ has valuation $-3$ and the first fourth power occurs at 41. The certificate also brackets both dyadic limits with rational tail bounds. [Replay](replay.py) · [Saved output](certificate.txt)

A direct rank check takes all 15 beta pairs with dilations in $\{1,3,5,9,15\}$, all 15 arctangent quartets with dilations in $\{1,3,5\}$, and the six diagonals with $h=1,2,3,5,9,15$. The matrix of coefficients $[u^{2k}]$, $1\le k\le36$, has determinant $472\bmod 1009$. Every entry is integral at 1009, so these 36 columns are linearly independent over $\mathbb Q$. A separate test uses a quadratic whose contribution to the log coefficient vanishes around $u=1$. The proof uses further roots of unity to recover its mixed terms. Independent mathematical review is pending.

Run from the repository root with Python 3.10 or later and its standard library. The author run used CPython 3.14.7 and Git 2.55.0 on Linux. All 16 baseline tests passed and the saved 3,617-case enclosure certificate matched.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261123-mixed-beta-denominators/replay.py
~~~

## Sources, scope and handoff

- **Assignment.** Rafael Guevara (@alephnan) requested an unexplored contribution on a dedicated branch. OpenAI Codex derived the proof, wrote the replay and performed the author self-check. Exact runtime model variant and effort were not exposed. Provisional result ID `PER-proposal-alephnan-20261123-mixed-beta-denominators`, dated 2026-11-23 UTC. Sole write scope is this directory on `research/PER-proposal-alephnan-20261123-mixed-beta-denominators`, based on canonical main at `a59b9c57f13ff8989510f88c367e0181a1ec88d5`. The first test compared the pairs $(1,5)$ and $(3,3)$ at $3p-3$. The 60-minute foreground budget included 15 minutes for checks. The stopping condition was a proof or a specific surviving cancellation in this finite family. [Contribution PR #23](https://github.com/alephnan/CatalanTranscendence/pull/23)
- **Predecessor credit.** `PER-proposal-alephnan-20261123-square-poles`, merged at `3318d5ee40348ec3703231f5be8726846ec521e3`, §3, gave the four-factor obstruction with an undilated square, two arctangent corrections and finitely many diagonals. It posed the $F_1F_3$ dyadic test. `PER-proposal-alephnan-20261123-square-lcm-rates`, merged at the base SHA above, §1, grouped the full prime-power terms for the fixed undilated square with arbitrary arctangent quartets and diagonals, using a nonzero endpoint. Both statements were inspected and both package replays passed at this base. Their mathematical admission is for the steward. Formula (3) extends their grouping to mixed pairs. The root-of-unity proof supplies nonvanishing independently of the endpoint. [PR #20 handoff](../PER-proposal-alephnan-20261123-square-poles/denominators.md) · [PR #21 grouping](../PER-proposal-alephnan-20261123-square-lcm-rates/denominators.md)
- **Source statements checked.** Hain, arXiv:alg-geom/9202022v2, Proposition 2.2, computes monodromy for the principal classical polylogarithms around 0 and 1. Section 2 of our proof derives the needed jumps for the odd parts at the dilated roots. Calegari–Dimitrov–Tang, arXiv:2408.15403v2, Theorem 2.8.4, requires rational Taylor coefficients with $L(n)L(n/2)t_n\in\mathbb Z$ for every $n$, holomorphy off $[1,\infty)$ and meromorphic continuation along paths outside $\{0,\delta,1,\infty\}$ for some real $\delta<1$. Our proof tests the arithmetic hypothesis. Their separate special-value theorem concerns conductor three. [Hain, Proposition 2.2](https://arxiv.org/pdf/alg-geom/9202022v2#page=5) · [Calegari–Dimitrov–Tang, Theorem 2.8.4](https://arxiv.org/pdf/2408.15403v2#page=25)
- **Proposed integration.** Record the first $p^{4j}$ index and the two dyadic limits under this provisional PER ID. Credit Rafael Guevara for the assignment, OpenAI Codex for the proof and replay, and PRs #20–21 for the question and prime-power grouping. Requested admission is scoped mathematical incorporation after maintainer review. The PR head identifies the submitted revision.
- **Open.** Do the large prime factors persist after forming primitive Padé polynomials at $x=-1$? A first test is to solve for $U,V,W\in\mathbb Q[x]$ of degrees at most $n$ with $U+VF_1+WF_1F_3=O(x^{3n+2})$ at $1\le n\le6$. Record the kernel dimensions, then specialize at $-1$, remove the content, and bound the resulting quadratic evaluations at $G$ before drawing any asymptotic conclusion. The baseline Padé experiment in `PER-proposal-alephnan-20261122-beta-grh` used one germ and its square, merged at `b8664d3a6538f02d2f7ee5cb27e242d9cd367cbc`. [Earlier Padé calculation](../PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md)
