# Exact odd divisibility with simultaneous trace conditions

## 1. Rate check and decision

For $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$,
with the primitive character modulo four, use the rational
matrices of (1) below. In the two-graph test for a possible
quadratic of trace $r$ the input pairing is $q=u^t v$.
An odd divisor of log rate strictly above $c$ would force
an **integer** $q$ with $|q|\le\exp((c+o(1))n)$ to vanish.
The issue here is whether imposing all the trace equations
raises this rate above $10/3$, for example toward a cap
with $c=3.63$.

The [nonnegative-grid pairing result in #169, Theorem 2](https://github.com/alephnan/CatalanTranscendence/blob/b97a1353d556729c83e149b970a66641c19e3021/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/proof.md)
at `b97a1353d556729c83e149b970a66641c19e3021` addresses separate
linear restrictions. Coupling the two inputs can in principle
change even the existence of nonzero pairings. We find **no
increase in the odd rate** for (4), including every sublinear
shift order in both indices. The main new step is the
[finite-field moment lemma](pearson.md) for the large primes.
The proof below is independent of the pending #169.

The [extension to all operators](span.md) also proves
full linear span of the entire array of pairing values,
and no rate increase for **any** nonzero integral matrix
in the rational operator span with log height $o(n)$.
This rules out forcing a zero by a universal linear relation
or a larger common odd divisor before size selection.

[The height theorem](heights.md) preserves the same conclusions
with real log bounds $4.40n,13.44n$ on the two graphs and
dyadic accuracies $\lceil\sqrt n\rceil,\lceil21n/4\rceil$,
under the additional hypotheses there. These constants require
$C_1=3+2\log2<4.40$ for both the column height and a
positive rank margin, and $4+2\log2+4.40+(21/4)\log2<13.44$
for the row height. The [normalized controls](controls.md)
test both clearing factors. This is a benchmark only.

[A separate construction](single.md) attains a single
**positive odd integer** pairing whose log rate is at most
$10/3+(144+6C_0)/1000<3.51$ when
$\limsup (e+1)^2/n\le1/1000$. Here $C_0=4+2\log2$.
Thus the scalar cap $3.63$ on its own admits nonzero values
with a margin above $.12$. This construction uses a dyadic
rational column and an integral row. It places no bound
on the graph sizes or errors, so (18) is a different test.
The proposed quadratic test still needs much smaller real
errors simultaneously with the dyadic conditions.

[Finite certificates](controls.md) give lower and upper bounds
for the normalized natural log of the actual odd gcd, at $r=1$
with four trace equations and full rational input spaces. The
rates are rounded to six decimals. The ratio is that of
the two bounding divisors. The final column reports
$\log q/n$ for a single attained positive odd pairing
at that size, with the same four trace conditions.
These controls omit the optional commutation constraints.

| $n$ | lower log rate | upper log rate | ratio | single pairing |
|---:|---:|---:|---:|---:|
| 16 | 1.965128 | 2.608160 | 29393 | 2.608160 |
| 32 | 2.455647 | 2.679977 | 1311 | 2.714308 |
| 48 | 2.968339 | 3.029682 | 19 | 3.029682 |
| 64 | 3.016292 | 3.081990 | 67 | 3.081990 |

## 2. The theorem

Start at $T_0=0,T'_0=4X$, and iterate the recurrence and
its formal derivative on nonnegative integers. Write
$c_i=\binom{2i}i/4^i$ and use $0\le i,j<n$.
$$
 \begin{aligned}
  T(z+1)&=\frac{2z+2}{2z+1}\left(T(z)+\frac1{2z+1}\right),\\
  H(X)_{ij}&=\begin{cases}(T_i-T_j)/(i-j),&i\ne j,\\ T'_i,&i=j,\end{cases}\\
  H(X)&=H_0+X H_1,\quad H_1=4\operatorname{diag}(1/c_i),\qquad
  M=-H_1^{-1}H_0 .                                                  \tag{1}
 \end{aligned}
$$
The homogeneous derivative recurrence gives the displayed
$H_1$. Let $D=\operatorname{diag}(0,1,\ldots,n-1)$ and
$(Uv)_i=v_{i+1}$, with the last coordinate set to zero.
For any integer sequence $0\le e=e_n=o(n)$ use
$$
                   \mathcal B_e=\{D^i U^s:0\le i,s\le e\}.          \tag{2}
$$
Changing $D$ to $-D$ preserves the conditions. Fix $r\in\mathbb Q$
and two sequences $V,W\subset\mathbb Q^n$ of rational subspaces,
each of codimension $o(n)$, with no height bound on their equations.
Use **all** pairs satisfying
$$
 \begin{array}{lll}
  v\in V\cap\mathbb Z^n,&Mv\in\mathbb Z^n,& MDv\in\mathbb Z^n,\\
  u\in W\cap\mathbb Z^n,&M^t u\in\mathbb Z^n,& M^t Du\in\mathbb Z^n
 \end{array}                                                        \tag{3}
$$
and the exact trace equations
$$
               u^t O(2M-r I_n)v=0\qquad(O\in\mathcal B_e).           \tag{4}
$$

**Theorem (proved here, rung none).** For all sufficiently
large $n$ there exist pairs as above with $q=u^t v\ne0$.
If $\gamma_n$ is the odd part of the positive gcd of all these
pairings, then
$$
                        \log \gamma_n=(10/3+o(1))n .                 \tag{5}
$$
The same assertions hold on additionally requiring
$OMv=MOv$ and $O^t M^t u=M^t O^t u$ for every $O\in\mathcal B_e$.
They also hold for inputs and graph membership over
$\mathbb Z[1/2]$, defining the odd gcd by its odd valuations.
The family of all pairings $u^t O v$, for the admissible
pairs and $O\in\mathcal B_e$, has the same joint odd rate.
These statements initially concern unrestricted heights.
For the specific restriction (18) see [the height theorem](heights.md).

## 3. Proof

Use $\nu_p(p)=1$. For each odd prime $p$ let $g_p$ be the
minimum valuation of $q$, allowing the value infinity at zero.
Equivalently impose (3) at just $p$ on rational vectors,
since the two inputs can then be multiplied separately by
integers prime to $p$ to clear denominators. This equivalence
persists over $\mathbb Z[1/2]$. It is important that different
primes may use different pairs.

For the lower bounds use only (3), as in [the local proof](local.md).
For every fixed small $\epsilon>0$ and all sufficiently large $n$,
both inputs have every coordinate divisible by $p^2$ at
$\epsilon n\le p\le 2n/3$, and by $p$ at $2n/3<p<n$ except
possibly one prime. This applies also to every $u^t O v$
since the operators are integral. For the upper bounds the
[construction](coupled.md) imposes even the extra commutation
conditions. It proves the following bounds on $g_p$,
$$
 \begin{array}{c|ccc}
 p/n & [\epsilon,2/3] & [2/3+\epsilon,1) & [1+\epsilon,2-\epsilon]\\ \hline
 \text{upper bound}&4&2&0 .
 \end{array}
$$
Indeed high-label columns and a Cauchy minor suffice in
the first band. In the second band a divided difference
has full column rank off the chosen interval by the
first-order recurrence. In the third band we compress
the shifted columns to polynomial spaces and separate
the trace from the pairing by (9).

The [exceptional-prime bound](exceptional.md) proves nonvanishing
for all large $n$ and gives
$\sum_{p>2}(g_p-2a_p)_+\log p=o(n)$ where $a_p$ is the
least nonnegative integer making $p^{a_p}M$ integral at $p$.
By the entry estimates $a_p=0$ for $p>2n$,
$\sum_{2<p\le\sqrt{2n}}a_p\log p=o(n)$, and $a_p=O(1)$
in between. Thus the omitted primes cost at most
$O(\epsilon n)+o(n)$ by the prime number theorem.
We use $\sum_{p\le t}\log p=t+o(t)$ as follows from
[DLMF §25.16(i), (1), (3)](https://dlmf.nist.gov/25.16)
after removing higher powers of total weight at most
$\sqrt t\log t$. The source statement was checked.
Letting $\epsilon$ decrease to zero now gives the common
rate $4(2/3)+2(1/3)=10/3$. The identity operator supplies
the upper bound for the joint gcd as well.

## 4. Uniform coordinate divisor

**Corollary (proved here).** Let $D_n$ be the positive odd gcd
of the coordinates of all $v,u$ admitted in (3) with the full
input spaces, without trace equations. For each fixed $C\ge1$,
uniformly over integers $n\le n'\le Cn$,
$$
          \log\gcd(D_n,D_{n'})=(5/3+o(1))n .
$$
Indeed every prime in $[\epsilon n,2n/3]$ supplies two powers
at both sizes, by §3 with $\epsilon/C$. Every prime in
$(2n/3,n)$ supplies at least one power at both sizes, with
at most two exceptions. The prime number theorem gives the
lower bound as $\epsilon\to0$. The upper bound follows from
$D_n^2\mid \gamma_n$ and (5). These divisibilities persist over
$\mathbb Z[1/2]$ by clearing powers of two. The case $C=1.93$
gives the common odd divisor across sizes in the signed-shift
test as soon as the two label-weighted graph conditions in
(3) hold.
