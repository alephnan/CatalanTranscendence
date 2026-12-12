# Finite certificate for the four coordinates

This proves both finite assertions of [§3](proof.md) for all sufficiently large primes. Run `python3 -B replay.py` with assertions enabled, in this directory, using Python 3.10 or newer. The [script](replay.py) uses exact integer and rational arithmetic up to the final illustrative prime counts and logarithms. The expected transcript is [output.txt](output.txt).

## 1. Local spaces

Fix $\xi$ in the thirty-three intervals. Use the five or fewer intervals of constancy in (R4), with widths $w$ and types $t=(a,d,k,b_0,m_0,n_0)$. A sum indexed by $t$ counts intervals and $E_t$ denotes (R5) for the given type.

`block` forms the rows for $Q_l=y^i$, $a\le i\le d$, taking $D_l$ to have coefficients $c_{m-i}$ at $m<k$ and zero above. Then come the free rows $Q_l=0$, $D_l=y^i$ with $k\le i<d$. With $n_0=0$ the first $k-b_0$ columns record $C_l$ and with $n_0=1$ the first $k-b_0-1$ record its successive differences as in §3. In these columns `M` and `Z` are $M^0,Z^0$ of [the entry formulas](digits.md), using the first-order diagonal difference for $M^0$.

Next are $m_0+n_0$ columns for the required local equations $Q_l(1)=0$ if $m_0=1$ and $D_l(1)=0$ if $n_0=1$. The final three columns record the evaluations in (R5). In particular $\widehat Q_l(1)$ is the original value when $m_0=0$ and the derivative at $1$ when $m_0=1$, with the same rule for $D_l,n_0$. These derivatives are the required quotient values on the subspace satisfying the local equations. A final row has $-1$ in each of the first $k-b_0-n_0$ columns and zeros elsewhere. Its coefficient in a row combination is $\lambda$.

Row reduction verifies that the columns preceding the final three have rank $k-b_0+m_0$, their full count. In particular, by prescribing zero in the local equations, the first $k-b_0-n_0$ columns still give all targets. On the left kernel of all $k-b_0+m_0$ columns, the last three columns and the coefficient $\lambda$ give the space $E_t$ by construction. The script also checks that this map is injective. The resulting dimensions satisfy
$$
            \sum_t w\dim E_t = (2-m_0)\xi+3=\sum_{i=1}^4 d_i(\xi).     \tag{C1}
$$
This equality is tested by `intervals`. It also follows by summing
$\dim E_t=(d-a+1)+(d-k)+1-(k-b_0+m_0)$ using the integrals in $z$ of the four functions in (R4), which equal $22,78,70,9$ respectively.

## 2. The weighted inequality

Put $U=S^\perp$, $s=\dim U=4-r$, and write $d_I=\sum_{i\in I}d_i$. For every such space we certify
$$
         \sum_t\frac w2\big(\dim(U\cap E_t)+\dim(U\cap J E_t)\big)
                \le \max_{I\in\mathscr B(U)}d_I .                     \tag{C2}
$$
For $s=0$ take the right side to be zero and this is immediate.

To get (R6), take $\xi=p/N$. Every endpoint in $z$ times $N$ is an integer. Each interval thus uses exactly $Nw$ labels $l$ and the two parities occur $Nw/2$ times each with errors opposite and of absolute value at most $1/2$. The two intersection dimensions differ by at most one, since $E_t$ and $J E_t$ share a subspace of codimension at most one in each, obtained by setting coordinate two to zero. Therefore the sum of the actual intersection dimensions is at most $N$ times the left side of (C2) plus $5/2$. The sets in $\mathscr B(U)$ are precisely the complements of those in $\mathscr B(S)$. Indeed, writing $S$ as a graph over a coordinate basis makes its annihilator a graph over the complementary coordinates and conversely. Subtract from $N$ times (C1) to obtain (R6).

## 3. Tests by exterior coordinates

For $1\le s\le3$ describe $U$ by a nonzero exterior vector $v$ which is the wedge of a basis of $U$. In the standard exterior basis it has coordinates $v_I$ indexed by the $s$-element sets, and $v_I\ne0$ exactly on $\mathscr B(U)$. Fix $E=E_t$ or $J E_t$. For each $1\le j\le\min(\dim E,s)$, the condition
$$
                         \dim(U\cap E)\ge j
$$
is equivalent to vanishing of the contractions of $v$ by all choices of $s-j+1$ distinct members of a fixed basis of $E^\perp$. In fact, the rank of those forms restricted to $U$ is $s-\dim(U\cap E)$. The contraction coordinates in an exterior basis from $U$ are signed minors of the restrictions, so all contractions vanish exactly when this rank is at most $s-j$. This includes the case of too few forms. `contract` uses
$$
 \iota_f(e_{i_1}\wedge\cdots\wedge e_{i_a})
      =\sum_{\ell=1}^a(-1)^{\ell-1} f(e_{i_\ell})
                    e_{i_1}\wedge\cdots\widehat{e_{i_\ell}}\cdots\wedge e_{i_a}.
$$
Hence `conditions` encodes each such event by a system of homogeneous linear equations in the $\binom4s$ coordinates.

To bound the left side of (C2) minus its right side, begin at $-\max_I d_I$. Add $w/2$ for every true event above, including both choices of $E$. For each pair of consecutive distinct levels $a<b$ in the list of costs $d_I$, add $b-a$ exactly when all coordinates with cost $>a$ vanish. These last increments telescope to $\max_I d_I-\max_{v_I\ne0}d_I$.

The procedure `maximum` bounds this score on **all** nonzero exterior vectors, which suffices even when some are not decomposable. It combines identical systems by adding their weights. It keeps the best score for each reduced row space of equations so far imposed. At the next system we can omit it or add it and earn its nonnegative weight. The latter option is discarded only when the combined rank reaches $\binom4s$. This is exact for the relaxed problem. In one direction a nonzero vector allows all systems true on it to be imposed. In the other direction any retained space admits a nonzero solution earning at least the recorded score. The retained maximum is nonpositive for all three $s$.

## 4. Coverage and reduction

In `crossings`, the interval endpoints in $z$ are $0,\xi$ and the four residues $u\bmod\xi$, $u=22,78,70,9$. Their order or quotient labels can change only at $\xi=|u-v|/k$ for two of the given values including $0$, $k\ge1$. In a band with lower endpoint $a$ one needs only $k\le78/a$. Include also all isolated changes of order between affine costs $d_I$ of equal set size.

On each resulting open subinterval the types are constant and the widths are affine. At an endpoint the surviving types agree by taking an interior $z$ in each noncollapsed interval, and collapsed intervals have zero weight. Thus (C1) and, for each fixed $U$, the two sides of (C2) interpolate linearly between vertex values. The program tests the vertices exactly and also checks the local ranks at each midpoint for coverage. The factors $m_0,n_0$ are fixed in each band since none meets $3$ or $6$. There are $187$ distinct types.

The program works over $\mathbb Q$. Only finitely many rational matrices and row spaces enter the tests. Excluding the finitely many primes dividing the cleared denominators, chosen nonzero pivots or nonzero minors witnessing the ranks, every tested rank and every basis for the local spaces and annihilators reduces correctly. All zero minors remain zero. This gives the same conclusions over $\overline{\mathbb F}_p$ for every sufficiently large prime, including for subspaces defined only in the algebraic closure. Equivalently, one can take the finite list of systems imposed in every subset in §3 and preserve their ranks simultaneously. No bound on the exceptional primes is used.

## 5. Three coordinates on the adjoining interval

For $59/2\le\xi\le39$ we still have the local rank check of §1, with $m_0=n_0=0$. Replace $E_t$ by the subspace
$$
            E'_t=\{(v_1,v_2,v_3):(v_1,v_2,v_3,0)\in E_t\}
$$
in three dimensions, and take the first three costs. The function `projection` does this by eliminating the last coordinate using a basis vector with nonzero last coordinate when possible. It checks that such a vector exists in every type **except** $(1,2,2,0,0,0)$.

In this smaller space (C1) need not hold. For $s=0,1,2$, `paired_certificate` checks the inequality
$$
    \sum_t\frac w2\big(\dim(U\cap E'_t)+\dim(U\cap J' E'_t)\big)
     -\max_{I\in\mathscr B(U)}d_I
     +\xi+6-\sum_t w\dim E'_t\le0,                                   \tag{C3}
$$
where $J'=\operatorname{diag}(1,-1,1)$, $\dim U=s$, and $d_1+d_2+d_3=\xi+6$. The first two terms vanish for $s=0$. For $s=1,2$ the same contraction and nonzero-vector test of §3 applies in dimension three. The vertices for the four costs include every crossing needed for the first three. With five vertices and eight types the upper bounds for (C3) are $0,-3,-4$ respectively. The affine interpolation and finite-exception arguments of §4 apply verbatim.

Taking complementary bases and allowing the same parity error $5/2$ gives (R6) in three dimensions with $E'_t,J'$ in place of $E_t,J$. Indeed, the extra two terms in (C3) are exactly the correction for the difference between total cost and total dimension.

## 6. Raw table controls

As a check on the passage to the smaller row systems, `raw_check` compares the two monomial congruences preceding (P5) with the direct rational recurrences (P1)–(P2). For $p=13,19,23$ and $H=(p^2-1)/4$ it tests all $0\le i,j<H$ in both tables after multiplying by $p^2$. These are finite checks of the formulas for arbitrary raw caps in their stated range, independent of the argument for all large $N$. The final sieve records the illustrative prime products of [§1 of the proof](proof.md).
