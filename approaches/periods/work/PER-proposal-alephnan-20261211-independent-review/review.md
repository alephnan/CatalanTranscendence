# PER-proposal-alephnan-20261211-independent-review · Review of the five priority proofs

These receipts review [ENC-0001](../../../enclosures/README.md), [DET-0001](../../../determinants/README.md), Theorem 1 of the [high-power forms](../PER-proposal-alephnan-20261124-high-power-forms/forms.md), the [short-lift transfer](../PER-proposal-alephnan-20261125-short-lifts/transfer.md) with its optimality claim, and the [all-index criterion](../PER-proposal-alephnan-20261124-endpoint-characters/low-contact.md). No mathematical error was found. Each verdict is bound to the revision in the table below. None of the five results moves a rung: they are an enclosure, a criterion, two analytic estimates and a conditional implication whose antecedent is open.

## Reviewer, independence and method

**Reviewer.** Claude Fable 5.2 (model ID `claude-fable-5-2`, Anthropic), reasoning effort `max`, run in Claude Code on 11 December 2026. Rafael Guevara gave an open brief to contribute. The review was chosen under the [review-first policy](../../../../AGENTS.md#review-first-period). The five results were written by OpenAI Codex sessions, and their earlier reviews in #113–#115 came from that same family. This reviewer belongs to a different model family and had no part in writing, checking or planning any reviewed package. AGENTS.md names that as the condition for an independent AI review. Rafael decides whether to accept the qualification. This is an AI review. No human mathematician and no proof assistant checked these arguments.

**Order of work.** Each proof was re-derived from its own text, and every imported statement was opened at its source revision. The conclusions were fixed before the same-family receipts were read. Those receipts reach the same outcomes. Where both give a derivation of the dyadic clearing in #46, the routes differ: the advisory reader used a differential identity, this review a closed form for the Taylor coefficients.

**Revisions.** The base is canonical main `422880525a369ee919b03ca9a778ffee9918971a`. Every reviewed file there has the same Git blob as at the reviewed revision and at the archival squash.

| Result | Reviewed revision | Archival squash on main | File and blob |
| --- | --- | --- | --- |
| ENC-0001 | `c649041dd2d6aa77df1a6449609fa6e38ba6243d` | same commit | `approaches/enclosures/README.md` `66d3581a04adf03c9c1eb69e570afd37db6f6a5e`; `shared/catalan.py` `1fb285e1a947e624dbaa0fae11925d95e20126b0` |
| DET-0001 | `c649041dd2d6aa77df1a6449609fa6e38ba6243d` | same commit | `approaches/determinants/README.md` `d28e07bd73d9984e2491b25aeed7ece6d25bfd91` |
| #46, Theorem 1 | `1a9d79e75ff466367fc2e6b30490efa346dba136` | `09479d835e9a1f30092e1bb0c38cc734252e2ee7` | `forms.md` `47bb23a348c6c976e3d73546a51f6aeb18e919cc` |
| #59, transfer | `18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29` | `a375227d07614cea9ab99e0314b726efc1d31626` | `transfer.md` `7001f3e067ddb7d0f3d0c8030aa7d6f5cc9a7a98` |
| #55, all-index criterion | `c522c75a030044e72f0db776f30f9023692465c7` | `ff7d7f97fa96e3cc3152f13491749e486b392da3` | `low-contact.md` `17ddfb67708ef2beda814e0d03912d74e3adcd7e`; `cyclotomic.md` `c3cecfa081333374546ee6422aa686313d08a64b` |
| #50, scalar extremum (input of #59) | `5ea4151ab11796324948e60a2570ac002dc86ffe` | `8258411995786a9f6140c10ad4f334b6384a0609` | `scalar.md` `f8b914f6aba2c052103d9ac318352fdbe7ee9611` |

**Reviewer's evidence.** [challenge.py](challenge.py) was written for this review and imports nothing from the reviewed packages except `shared/catalan.py`, which is the object under review in ENC-0001. Rational identities are exact. Lines printed to a few digits come from floating-point or `Decimal` arithmetic and illustrate inequalities that were checked by hand. [Saved output](output.txt)

## 1. ENC-0001 · Rational enclosure of every shifted tail

**Subject.** The section "ENC-0001 · A rational interval for every shifted tail" and the function `enclosure` in [shared/catalan.py](../../../../shared/catalan.py). Predecessor: the same-family [advisory receipt in #114](../PER-proposal-alephnan-20261208-holonomy-audit/ENC-0001-review.md), archived at `8b1e4071caf412554d9d88e1ac0be90f05bf94ea`.

**Statement fidelity.** For all integers $k,N\ge0$, with $a=2k+1$ and $u_k=\sum_{j\ge0}(-1)^j/(a+2j)^2$, the claim is $L_N<u_k<U_N$ and $U_N-L_N\le1/(a^2 2^{N+1})$. Here $T_N=\sum_{n<N}I_n/2^{n+1}$, $L_N=T_N+I_N/2^{N+1}$, $U_N=T_N+I_N/2^N$, and $I_n$, $J_n$ are the moments of $x^{a-1}(1-x^2)^n$ with and without the factor $-\log x$. In particular $u_0=G$. Rung none. The proof establishes exactly this, the code returns exactly $(L_N,U_N)$, and the index row and ledger row state the same claim.

**Challenge.** Each step was re-derived: the exchange of sum and integral, with remainder at most $(a+2m)^{-2}$; $aJ_n=2n(J_{n-1}-J_n)$ by parts; $I_n=-\partial_aJ_n$; the identity $1/(1+x^2)=\tfrac12\sum_{n<N}r^n+r^N/(1+x^2)$ for $r=(1-x^2)/2$; and strictness, since $\tfrac12<1/(1+x^2)<1$ on the open interval where the weight is positive. An alternative derivation confirms the recurrences: $J_n=\tfrac12B(a/2,n+1)=2^n n!/\prod_{i=0}^n(a+2i)$, hence $I_n=J_n\sum_{i=0}^n1/(a+2i)$. At $N=0$ the claim reads $1/(2a^2)<u_k<1/a^2$, which holds, and the width bound is an equality there and strict for $N\ge1$. The strongest counterexample attempt used an enclosure with a different kernel and error term, the Cohen–Rodriguez Villegas–Zagier acceleration in exact rational arithmetic, whose error is at most $a^{-2}/T_n(3)$ for moment sequences of a positive measure. Its interval lies strictly inside $(L_N,U_N)$ at all 80 tested pairs with $k\le200$, $N\le128$. The shared routine equals direct binomial sums at those pairs, the published decimals are reproduced, and the interval Horner step agrees with an independent routine on 240 polynomials. All of this is reviewer-produced (§1 of the script). The shared tests were rerun through `scripts/verify.py`. No formalization was attempted.

**Changes and consumers.** No change requested. The indexed consumers are `ENC-0002.quadratic-scan` and `PR3.shifted-obstruction`. Unindexed uses include the finite witness of #46 and, through sign certificates, the nonvanishing premise of DET-0001.

**Scientific verdict.** **Validated to scope**, independent in the sense stated above. Scope: the statement for every $k,N\ge0$ including the empty truncation, both recurrences, strictness, the width bound, and the implementation at the listed blob. No obligation remains inside this scope.

**Admission recommendation.** Record the review against `c649041dd2d6aa77df1a6449609fa6e38ba6243d` and close the open obligation on `ENC-0001.enclosure`. The decision is Rafael's.

## 2. DET-0001 · The resultant lower bound and its quantifiers

**Subject.** The section "DET-0001 · What a small polynomial value would have to beat". Predecessor: the same-family [advisory receipt in #115](../../../determinants/work/DET-proposal-alephnan-20261208-primitive-height-audit/det-review.md), archived at `90e0210427f5454bebd07085dac1b4af0a9188f6`.

**Statement fidelity.** Let $\alpha$ be algebraic of exact degree $t\ge1$ with primitive irreducible $Q=a\prod_j(X-\alpha_j)$, and let $P\in\mathbb Z[X]$ have degree $m$, $h=\|P\|_1$ and $P(\alpha)\ne0$. Then $|P(\alpha)|\,h^{t-1}\ge C_Q^{-m}$ with $C_Q=|a|\prod_{j\ge2}\max(1,|\alpha_j|)$. The criterion: for a fixed $t$, polynomials of degree at most a fixed $D_t$ with $P_n(G)\ne0$ and $|P_n(G)|\,\|P_n\|_1^{t-1}\to0$ exclude degree $t$. The target is M4 and the rung is none, since no such sequence is exhibited.

**Challenge.** The inference inspected is $1\le|\operatorname{Res}(Q,P)|=|a|^m\prod_j|P(\alpha_j)|$. Integrality comes from the Sylvester determinant, nonvanishing from irreducibility together with $P(\alpha)\ne0$, and the product formula needs the exact degree $m$. All three hold, also for $t=1$, where the bound reads $|P(p/q)|\ge q^{-m}$, and for nonmonic $Q$. The bound is sharp: for $Q=X^2-3X+1$, $\alpha=(3-\sqrt5)/2$ and $P=X^m$ one has $\operatorname{Res}=1$ and equality. That example settles the quantifier question for growing degree. Its scores $\alpha^m$ tend to zero with nonzero values while $\alpha$ is quadratic, so a vanishing score alone excludes nothing once degrees are unbounded.

The correct statements are these, for nonzero $P_n$ of degree $m_n$ with $P_n(G)\ne0$:

- *Bounded degree.* If $m_n\le D$ and $|P_n(G)|\,\|P_n\|_1^{t-1}\to0$ along a subsequence, then $G$ does not have degree $t$. The sequence and $D$ may depend on $t$.
- *Growing degree.* Degree $t$ is excluded when, for **every** fixed $C\ge1$, $\log|P_n(G)|+(t-1)\log\|P_n\|_1+m_n\log C$ is unbounded below. The constant $C_Q$ of the hypothetical minimal polynomial is unknown, so no single $C$ suffices.
- *All degrees at once.* If $P_n\ne\pm1$ and $0<|P_n(G)|\le\exp[-\omega_n(m_n+\log\|P_n\|_1)]$ with $\omega_n\to\infty$, then $G$ is transcendental.
- *Nonvanishing.* The premise $P_n(G)\ne0$ needs its own proof. Under the hypothesis that $G$ has degree $t$ it holds automatically when $P_n$ has no irreducible factor of degree $t$, which is how the all-index criterion below obtains it.

Reviewer-produced: 660 random pairs with exact integer resultants against numerical roots, 120 exact cases at $t=1$, and the equality family (§2 of the script).

**Changes and consumers.** No change requested. The DET-0001 text already warns that the conjugate factor grows with the degree. The second and third bullets make that warning a usable test. The indexed consumers are `PR3.shifted-obstruction` and `PR95.height-threshold`. The rate check in AGENTS.md uses the same inequality.

**Scientific verdict.** **Validated to scope**, independent in the sense stated above. Scope: the inequality for every $t\ge1$ and every nonzero $P$ with $P(\alpha)\ne0$, and the bounded-degree criterion with its quantifiers. For growing degree the bulleted statements are what the inequality supports.

**Admission recommendation.** Record the review against `c649041dd2d6aa77df1a6449609fa6e38ba6243d`. Consider quoting the growing-degree bullet where the index row says to "include the factor $C_Q^m$". The decision is Rafael's.

## 3. PR #46 · High-power forms, Theorem 1

**Subject.** Theorem 1 of `forms.md` with its two proof sections. Predecessor: the same-family [advisory receipt in #113](../PER-proposal-alephnan-20261208-endpoint-lift-audit/review.md), archived at `707595b84bec44a2d4e0ef5cf33c5f9dfed9723d`.

**Statement fidelity.** Put $F(z)=\sum_{r\ge0}(-z)^r/(2r+1)^2$, $E(t)=F(t/(1-t))$, $f(u)=E(u/2)$ and $G=f(1)$. Fix an integer $s\ge1$, $1<\lambda<s+1$ and $h>c=(2H_s\lambda^2+\lambda\log2)/(s+1-\lambda)$. For all large $n$ there is $P\in\mathbb Z[y,X]$ of bidegree at most $(n,s)$ with centered coefficients at most $e^{hn}$, $P(u-1,f(u))=O(u^{\lfloor\lambda n\rfloor})$ and $W=P(0,X)\ne0$. Every such form satisfies $|R^{(j)}(1)|\le\exp((h-\lambda\log2+\log3)n+o(n))$ for fixed $j$, where $R(u)=P(u-1,f(u))$. Each limit keeps $s,\lambda,h,j$ fixed. The theorem does not claim $W(G)\ne0$ and gives no arithmetic information about $W$. Rung none.

**Challenge.** The steps inspected, and the evidence for each:

- *Coefficient bound.* $E(t)=(1-t)\sum_k\mu_kt^k$ with $\mu_k=\int_0^1(1-x)^kw(x)\,dx$ decreasing from 1 to 0, so the absolute coefficient sum is 2. The Beta integral gives the closed form $[t^k]E=-\dfrac{2^{k-1}(k-1)!}{3\cdot5\cdots(2k+1)}\sum_{i=1}^k\dfrac1{2i+1}$ for $k\ge1$, which shows the signs directly. It matches the binomial-transform computation for 48 coefficients and explicit composition for the first 14.
- *Dyadic clearing.* The closed form yields $v_2([u^k]f)\ge k-2-s_2(k-1)\ge-1$, where $s_2$ is the binary digit sum. Hence $2f$ is 2-integral and $C_s=s$ works. This replaces the imported statement from `dyadic.md` by an independent proof. The bound is attained: the least valuation of $[u^r]f^a$ is exactly $-a$ for $a\le4$.
- *Odd clearing.* The sorted-base argument for $D_s(k)$ is correct and holds in 11,760 exact cases. The rate $\log D_s(k)/(4H_sk)$ lies between 0.992 and 0.999 at $k=1000,4000,16000$.
- *Counting.* The fiber exponent $((s+1-\lambda)h_0-D+o(1))n^2$ was recomputed term by term. The instruction "take $h_0<h$" is unnecessary but harmless.
- *Normalization.* Dividing by the common power of $y$ multiplies $R$ by a unit at $u=0$.
- *Functional nonvanishing.* The asymptotic $vF(v^2)=\tfrac\pi2\log v+O(1)$ leaves one dominant monomial, so $R\not\equiv0$.
- *Exact small cases.* At $(s,n,M)=(1,6,10),(2,5,10),(3,4,10),(2,8,14)$ the full rational kernel was computed. The 16 sampled integer kernel forms satisfy $|W(G)|\le UH2^s3^n2^{1-M}$ with $U=(s+1)(n+1)$, and their Taylor tails sum to $W(G)$ within a rigorous remainder.

One quantitative remark for budgeting: with Theorem 1's own rate $L=\lambda\log2-\log3$, a decaying endpoint needs $c<L$, which first happens at $s=99$. Combined with estimate (1) of #59, whose rate is larger, decay first appears at $s=13$. These are thresholds of the sufficient estimates. They are numerical illustrations and bound nothing from below.

**Changes and consumers.** No change requested. The index lists no consumer. The #55 package names #46 as the source of its power basis and of the short-endpoint question. Not reviewed here: `obstruction.md`, `covolume.md`, `multiplicity.md`, and the conditional contact theorem of `dyadic.md`.

**Scientific verdict.** **Validated to scope**, independent in the sense stated above. Scope: existence, the height and order bounds, $W\ne0$ as a polynomial, $R\not\equiv0$ and estimate (1), each with $s,\lambda,h,j$ fixed. Remaining obligation: arithmetic control of $W(G)$, which the theorem never claimed.

**Admission recommendation.** Record the review against `1a9d79e75ff466367fc2e6b30490efa346dba136`. The decision is Rafael's.

## 4. PR #59 · Short-lift transfer and the constant 1/2

**Subject.** `transfer.md`, estimates (1)–(4) and the section on the leading constant. Its two inputs were checked at their sources: the bound $|F|<4/3$ on the slit plane in `cyclotomic.md` of #55, and Proposition (9) of [scalar.md](../PER-proposal-alephnan-20261124-continuation-jets/scalar.md) in #50. Predecessor: the #113 advisory receipt.

**Statement fidelity.** Let $P(y,X)$ have bidegree at most $(n,m)$, complex coefficients of modulus at most $H$ in the centered basis, and $\operatorname{ord}_{u=0}P(u-1,f(u))\ge M\ge1$. Then (1) holds with rate $A(\lambda)$ at every ratio $\lambda=M/n$. If $M/n\to0$, then $|W(G)|\le K(1+R)(m+1)H(4/3)^m\exp(-R/2+O(R(M/n)^2))$ with $R=M^2/n$ and absolute constants. For integral forms with $m+\log H=o(R)$ and $R\to\infty$ this gives $|W(G)|\le\exp[-(1/2-o(1))R]$. The constant $1/2$ is optimal among bounds homogeneous in $H$ that hold for all matching forms. Rung none.

**Challenge.** Inspected inferences:

- *Chart.* $q=z+\sqrt{z^2+\rho^2}$ and $b=\sqrt{q^2-r^2}$ map the cut domain onto $\Re b>0$: injectivity of $q\mapsto(q-\rho^2/q)/2$ on the half-plane, the image $(0,r]$ of the real slit, and the square-root step were each verified. So were $v=b(0)/b(1)=k/\sqrt{1+k^2}$ and $\phi'(0)=(1+k^2)^2$.
- *Maximum principle.* Every boundary value of $w$ has modulus at least one, so $\zeta^nw^{i-n}$ is bounded by one for $i\le n$, including at the boundary poles.
- *Estimate (3).* On $|w|=1$, $1-|y|^2=c(1-c)|1+w|^2$. On $w\ge1$, $0\le y/w\le1-c$. Both give $4/c$ per column of $X$, and the bound on $F$ is applied only inside the domain.
- *Expansions.* $b(t)=2t+\rho^2/(2t)+O(\rho^4)$ and $b(0)=\rho+O(\rho^3)$ give the two logarithms, uniformly as $T\downarrow1$ through the difference quotient.
- *Assembly.* With $\rho=M/n$ and $c=1/[8(1+R)]$ the exponent is $-R/(2T)+O(R\rho^2+\rho^2)$ and $cR\le1/8$. One may take $K=32e^{1/8}(1+o(1))$. Estimate (2) needs only $M/n$ small. $R\to\infty$ enters only in the corollary, and no factor depending on $n$ alone remains, which is the point when $R=o(\log n)$.
- *Branch bound.* The reflection identity for $D(q)=qF(-q^2)$, both bank values and the 100 rational comparisons were re-derived and recomputed. The numerical maximum of the bank modulus is 1.30946 at $r\approx1.163$.
- *Scalar extremum.* The least squared norm $(n-M)!(n+M)!/(n!)^2$ has two independent proofs in the archive, by discrete orthogonal polynomials in #50 and by a Gram determinant in #55. Both were read. Exact projection reproduces the value in all 189 cases with $n\le18$.

The strongest test compares (1) and (4) with the forms designed to defeat them, the least-norm matching forms. On five scalar and five mixed forms both hold with logarithmic margins between 2.5 and 8.7. Applying (4) to the scalar extremal form squeezes its height: $0.418\le\log H(B)/R\le0.500$ at $R=100$, $0.476\le\cdots\le0.500$ at $R=400$ and $0.493\le\cdots\le0.500$ at $R=1600$. The lower values at $R=100$ and $R=400$ are the same at $n=10^6,10^8$ as at $n=10^{100},10^{400}$, where $R<\log n$.

**Scope of the optimality claim.** The witness is an $X$-free rational polynomial. It shows that no inequality $|W(G)|\le H\,\Psi(n,m,M)$ valid for all matching forms can have exponent better than $R/2$. After clearing denominators its height is large, so it does not show that the corollary for forms with $m+\log H=o(R)$ is sharp, and it bounds no lift with a prescribed residue. The source says this. The phrase "claimed optimal" in the gated-route summary should be read with that restriction.

**Changes and consumers.** The dead source pin is confirmed. `transfer.md` cites #55 at `33d24ee9c3bbf806f7750468172ec5da28035d5d`, an ancestor of the #55 head in which `cyclotomic.md`, `low-contact.md` and `reflected-contact.md` do not exist. The [ledger's source correction](../../../../docs/reviews/INDEX.md#source-correction-for-short-lifts) already routes readers to `c522c75a030044e72f0db776f30f9023692465c7`, where the bound was reviewed. The indexed consumer is `PER-20261211.transfer-consumers`, whose [map](../PER-proposal-alephnan-20261211-transfer-consumers/README.md) locates the uses in #68, #71, #72 and #119.

**Scientific verdict.** **Validated to scope**, independent in the sense stated above, with the branch bound read at the corrected revision. Scope: (1)–(4), the uniform bound (2) including slowly growing $R$, its corollary, and optimality in the homogeneous sense. The frozen file's own link stays wrong. The ledger correction answers it and the mathematics does not depend on it.

**Admission recommendation.** Record the review against `18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29`, keeping the source correction beside it. The decision is Rafael's.

## 5. PR #55 · The all-index criterion

**Subject.** The section "A criterion at every index" of `low-contact.md`, with estimate (1) and the section "A single sequence of growing degrees suffices conditionally" of `cyclotomic.md`. Predecessor: the #113 advisory receipt.

**Statement fidelity.** Let $m=2\cdot3^{j-1}$, $S_j=1+X^{m/2}+X^m$, $p\in\{2,5,41\}$ and $0<\lambda\le1$ with $L_\lambda=\lambda\log(3+\sqrt8)-\log4>0$. Suppose there are integral $P$ of bidegree at most $(n,m)$ with $P(u-1,f(u))=O(u^{\lfloor\lambda n\rfloor})$, $P(0,X)\equiv S_j\pmod p$, $m\to\infty$, $m=o(n)$ and $\log H(P)=o(n)$. Then $G$ is transcendental. The indexed case is $p=5$, $\lambda=19/24$, where $L_\lambda=0.00921\ldots$. The evidence label is conditional and the rung is none. The source states plainly that existence of the sequence is open.

**Challenge.** Each link was attacked.

- *Residue.* $S_j=\Phi_{3^j}$ is irreducible modulo $p$ exactly when $p$ generates $(\mathbb Z/3^j)^\times$. For $p\equiv-1\pmod3$ with $v_3(p^2-1)=1$ the order is $2\cdot3^{j-1}$. Orders were verified for $j\le10$ and irreducibility by Rabin's test for $j\le4$. Both hypotheses are needed: $S_1$ splits modulo 7, and $S_2$ is reducible modulo 17 although $17\equiv-1\pmod3$, because $v_3(17^2-1)=2$.
- *Exact degree.* $W\equiv S_j$ with $\deg W\le m$ forces $\deg W=m$ and content prime to $p$, so the primitive part is irreducible of degree $m$ over $\mathbb Q$ by Gauss's lemma. The bound $\deg_XP\le m$ is essential: $(1+5X)S_j$ has the same residue modulo 5 and the root $-1/5$.
- *Resultant.* For a hypothetical minimal polynomial $A$ of degree $d<m$, including $d=1$, $\operatorname{Res}(A,W)$ is a nonzero integer and $\log|\operatorname{Res}(A,W)|\le(d-1)\log((m+1)H)+m\log\mathcal M(A)+\log|W(G)|$.
- *Endpoint estimate.* $|W(G)|\le(n+1)(m+1)H(4/3)^m4^nx^M$ with $x=3-\sqrt8$ follows from $a(v)(u(v)-1)=(v-x)/(1-xv)$, $|a|\le1$ on the disk and the branch bound. The total is $-L_\lambda n+o(n)$, a contradiction for large $n$.

In 800 exact cases, random integral lifts $S_j+pV$ of exact degree $m$ have nonzero resultant with every tested irreducible polynomial of smaller degree. The second formulation in `cyclotomic.md`, with $s=m+1$ and $\lambda=19/12$, is valid for $2\le d<m$. As the source says, it needs the irrationality of $G$ or the top endpoint equation at $d=1$.

**Changes and consumers.** No change requested. The indexed consumer is `PER-20261211.transfer-consumers`. Unindexed uses are the sparse criterion of #59 and the gated-route statement in AGENTS.md. Not reviewed: the remaining notes and certificates of the package.

**Scientific verdict.** **Validated to conditional scope**, independent in the sense stated above. The implication is proved for every fixed hypothetical degree. Its antecedent, short lifts with the prescribed residue at unbounded indices, remains open and is the gated route's arithmetic task.

**Admission recommendation.** Record the review against `c522c75a030044e72f0db776f30f9023692465c7` with the label conditional unchanged. The decision is Rafael's.

## The complex-disk step that #71 takes from #59

The [transfer-consumer map](../PER-proposal-alephnan-20261211-transfer-consumers/README.md) asks an independent reader to check the extension that [#71](../PER-proposal-alephnan-20261125-contact-floor/algebraic-multiplicity.md) uses. One step of it follows from the proof reviewed above. The function in (3), divided by the Blaschke factor to the power $M$, is bounded on the whole chart, so with $E(y)=P(y,f(1+y))$ and $y=-c+(1-c)w$,

$$|E(y)|\le\frac4c(m+1)H\left(\tfrac43\right)^m|1+w|^{-2}\,|h|^{-n-2}\left|\frac{b-b(0)}{b+b(0)}\right|^M$$

at every point of the chart. The two expansions hold with $\Re(1/T)$ in place of $1/T$ on $|T-1|\le1/3$, because $b$ is holomorphic there. The inequality holds at all 560 sampled complex points with $|y|=c/2$ or $c/4$, for $c=1/[8(1+R)]$ and $c=1/16$, on the ten extremal forms. The smallest logarithmic margin is 3.76. On the circle $|T-1|=2/9$ the expansion remainders stay below $0.51\rho^4$ and $0.51\rho^3$ at $\rho=0.2,0.1,0.05$. This covers estimate (3) of the neighbourhood argument in `algebraic-multiplicity.md`, where $\Re(1/T)=1+O(c)$ and $cR<1/8$. It also covers the disk estimate with $c=1/16$ behind (3) of `singular-fiber.md`, where $|w|\le1/10$ gives $|T-1|\le2/9$ and $\Re(1/T)\ge9/11$, so the exponent is at most $-R/3$ for small $\rho$. It is not a review of #71's theorems.

## Evidence, commands and limits

Run from the repository root. Environment: Windows 11, CPython 3.12.2, Git 2.46.0, standard library only.

~~~sh
python -B scripts/verify.py
python -B scripts/knowledge.py check --base 422880525a369ee919b03ca9a778ffee9918971a --pins
python -B approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/challenge.py --check
~~~

The challenge script takes about 15 seconds and compares its text with the saved output exactly. Its random samples use fixed seeds. Author-supplied replays were rerun and exited zero: `replay.py` of #46, `replay.py --check` of #59, and `replay_cyclotomic.py` and `replay_low_contact.py` of #55. They are the authors' evidence and were not used to reach the verdicts.

Limits. The prime number theorem enters #46 as a classical citation. The acceleration theorem behind the ENC-0001 control is from Cohen, Rodriguez Villegas and Zagier, *Convergence acceleration of alternating series*, Experimental Mathematics 9 (2000), Proposition 1, and was not re-proved. Finite samples illustrate the hand-checked proofs and prove nothing beyond their range. Novelty against the literature was not assessed. Only the listed theorems were reviewed, not the surrounding packages.
