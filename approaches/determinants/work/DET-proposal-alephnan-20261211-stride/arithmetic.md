# Common clearing for stride 128

## 1. Column estimates and deletions

Use the design, raw moment columns $F_j$ ($b\le j<L$), filter and minor family of [the proof, §§1–2](proof.md). The raw columns replace $B_j(s)$ by $s^j$. The aim is a common integer multiplier for values at **every** integer $x$, with log at most $(6489.82164+o(1))N^2$. We separate the external inputs of hypothesis A from the finite calculation for this design.

**Source inputs for A.** We use the column estimates in [OpenAI, §2, proof of the estimate at two][oai] and [§3, digit reductions, paired layer and central layer][odd], at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in the general-design form of [Litsey, §3][v7] at `1afb01bed3b3cc15af87dd75456210b39711f364`. We assume the following local statements for our design. Their source statements have been checked. Their use here is unreviewed.

1. At two use the source decomposition into smoothed and exceptional columns of types $E,B$. The exception involving the argument is proportional to $4x-M_{\rm s}(0,0)$ in the source notation, with valuation bounded below uniformly in integral $x$. The source bounds after summing the entry valuations for $a$ columns of type $E$, $l$ of type $B$ and $m-a-l$ smoothed columns, for distinct raw indices and distinct exceptional vector indices within each type, give
$$
 \tfrac32 a^2+\tfrac12 l^2-(H+C-b)a-Cl+Cm-O(N\log N).
$$
   The count is unchanged when restricting to $m$ rows. Repeated exceptional vector indices within a type make the term zero by alternation. The $a$ distinct raw column indices of type $E$ still sum to at least $ab+a(a-1)/2$.
2. Odd primes $p\le2\sqrt H$ cost $O(1+\log_p H)$ powers per entry. The entries are integral at $p>H$.
3. For $2\sqrt H<p\le H$ write $X_j=p^2 F_j\bmod p$. The columns before reduction are $p$-integral after multiplication by $p^2$. For $0\le\ell<p$ with $\ell\ge H-2p$, the paired-layer formula gives
$$
 X_\ell=V_\ell,\quad X_{p+\ell}=U_\ell-V_\ell,\qquad U_\ell=0\ \ (\ell<A_0)
$$
   wherever the columns exist. The vectors $V_\ell$ are defined by coefficient extraction even for absent low columns. The vanishing uses the lower supports of $tP_i,D_i$ in the proof. For $2p>H$, put $J_*=H-p$, $K_*=L-p$. For $\max(b,J_*)\le j<\min(p,L)$ the central formula gives
$$
 p F_j\equiv-\sum_{0\le\ell<J_*}\frac{V_\ell}{j-\ell}\pmod p .
$$
   The denominators here are units. For integer $x$ the affine slope is $p$-integral so these formulas are unchanged.
4. Use the corank input of §2 below in the stated gain window.

**Effect of deletions.** Let $e\le2$, $m=n-e$. Every retained determinant expands as an integer combination of $m$-minors of the raw $n$ by $n+q$ matrix. This follows by Cauchy–Binet for the row changes and filter. Over the local integers, a bound for every such minor after invertible column operations on the whole raw pool transfers back by expanding the inverse. No chosen pair of raw columns needs to survive in a particular minor.

At two, writing $s=m-a-l$, the expression in item 1 before the error equals
$$
 -\Lambda_2(m)+2(a-(m+H-b)/4)^2+s(C-m+a)+s^2/2,
 \qquad \Lambda_2(m)=\frac{(m+H-b)^2}8-\frac{m^2}2 .
$$
Hence $\Lambda_2(n)+O(N\log N)$ suffices. The small odd primes contribute $o(N^2)$ in total by item 2.

For $2p\le H$ in item 3, there are
$$
 d_0=(\min(p,L-p,A_0)-\max(b,H-2p))_+
$$
disjoint pairs of opposite leading residues. Add each low column to its high partner. Every $m$ chosen columns include at least $(d_0-q-e)_+$ such improvements. The loss in powers of $p$ is at most $2m-(d_0-q-e)_+\le 2n-(d_0-q)_+$.

For $2p>H$ put
$$
 T=(\min(A_0,K_*)-b)_+,\quad E=(\min(b,J_*)-\max(0,K_*))_+,\quad
 R_*=(K_*)_++(J_*-b)_+-T.
$$
Here $b<p$, $J_*<L$, $K_*\le J_*<p$. Replace the $T$ high columns with $b\le\ell<\min(A_0,K_*)$ by pair sums. The $R_*$ other noncentral columns have possible loss two. Their leading residues supply all $V_\ell$ for $0\le\ell<J_*$ up to sign, except possibly the $E$ indices $\max(0,K_*)\le\ell<\min(b,J_*)$. Indeed the low column suffices for $\ell\ge b$, and the unpaired high column suffices for $\ell<b,\ \ell<K_*$. Subtract suitable $p$ multiples of these noncentral columns from the central columns using item 3. The remaining central residues after scaling by $p$ span dimension at most $E$. A change of basis modulo $p$, lifted to the local integers, leaves at most $E$ central columns with loss one and the others integral. The resulting bound for the loss is
$$
 \min(2m,m+R_*,2R_*+T+E)\le\min(2n,n+R_*,2R_*+T+E).
$$

For the additional saving keep the **filtered** matrix. Let $\nu^*$ be a lower bound for the corank of $p^2\mathcal A(0)\bmod p$. The rank bound is unchanged for $p^2 U_0\mathcal A(x)$ since the slope is integral at $p$ and $U_0$ is invertible there. Every $m$-minor has valuation at least
$$
 -2m+\max(0,\nu^*-e)\ge-2n+\nu^* ,
$$
by eliminating unit pivots and extracting one $p$ from each remaining row. We take the better of the pole and corank estimates.

## 2. Exact input for the corank saving

Use [Sean Litsey, G239, Theorem 3.1][paper] and the family in [`BetaLawGain.lean`][gain], at `e0600b0eb920c02237c14515057b77f2638423e8`. The definitions below specify exactly the part of that source assumed here. Use the matched scheme $(1/2,2,-3/2)$ for the exponent and two coefficients, and shape $(7424,1118,405,676,490)/128$ at scale $N$. By [`betaParametersAt_exact` and `betaRawMatrix`][descriptor] the parameters are integral, and what the Lean source calls the raw matrix is our **filtered** $\mathcal A(x)$ before any row operation. This differs from the larger raw column pool in §1. The finite implementation is [`arithmetic.py`](arithmetic.py). We have checked the source statements and formulas, including [the transfer to the digit matrix][gain] in `betaLawGaussGain`. Specifically its first two steps take `betaLawGain_le_corank` through [`betaActualPool_corank_le`][pool] to $n$ minus [the first-digit rank][digit] at zero. The determinant conclusion alone would not suffice for the minors. No Lean build is claimed.

For $p\ge5$, $H\le p^2-p$, $2g<n$, $p\le\min(n,(n+q-g+h)/2)$, assume that the corank above is at least the maximum of zero and the following linear expressions, called atoms in the source. The [finite cuts and bounds][finite] use $m_p=(p-1)/2$. Take the four cuts in label order
$$
 (b,\ A_0+1,\ L,\ H)\bmod p,
$$
and form $I_0,\ldots,I_4$ as consecutive gap lengths after ordering the cuts and adjoining $0,p$. Start with active labels $\{a,l_1,l_2\}$ from the universe $\{a,l_1,l_2,b,h_1,h_2\}$. On passing each cut, respectively add $b$, remove $a$, remove both $l$ labels, or add both $h$ labels, according to its identity. Denote [the active set][fibre] on gap $i$ by $D_i$. Use the four bounds
$$
 (e_0,e_1,e_2,e_3)=
 (q\bmod p,\ p-((h+m_p)\bmod p),\ p-(h\bmod p),\ p-m_p).
$$
The *plus* labels are $0,1,2$, distinct from the six row labels. Order them by increasing $e_j$. Let $P_j$ be the first $j$ plus labels and let the minus label be $3$. Ties can be broken by index. Set
$$
 d_*=\left(5+2\lfloor H/p\rfloor-\lfloor(A_0+1)/p\rfloor-2\lfloor L/p\rfloor
 +\lfloor b/p\rfloor+\lfloor q/p\rfloor-\lfloor h/p\rfloor-\lfloor(h+m_p)/p\rfloor\right)_+ .
$$

**Row atoms.** Write $r(X)=\min(|X|,d_*)$ and $m(X,Y)=r(X)+r(Y)-r(X\cup Y)$. A [row atom][atoms] with parameters $(r_0,c_i,f_j,u)$, $f_0=0$, has value
$$
 p(-4-r_0+f_3+u)+
 \sum_i I_i\big((d_*-|D_i|)_++c_i\big)+
 \sum_{j=1}^3 e_{\pi_j}(1-f_j+f_{j-1})+e_3(1-u),
$$
where $\pi_j$ is the $j$th plus label. Use the all-zero parameters in every dimension. When $d_*\ge4$, for all row subsets $X$ and every prefix $Y=P_j$ with or without the minus label adjoined, also use the following two choices.

* For $W=X\cup Y$, take $r_0=r(W)$, $c_i=m(W,D_i)$, $f_j=m(W,P_j)$, $u=m(W,\{3\})$.
* Put $s=m(X,Y)$. For $1\le r_0\le s$ let $f(c)=(r_0+c-s)_+$. Take
$$
 c_i=f(\min(s,(m(X,D_i)+r(Y)-d_*)_+)),\quad
 f_j=f(m(X,Y\cap P_j)),\quad u=f(m(X,Y\cap\{3\})).
$$
These use [`betaLawF2Atom` and `betaLawF1Atom`][gain], with the nonnegative subtractions of the source.

**Comb atoms.** For $\epsilon=0,1$ put $d'=d_*-1+\epsilon$, $g(k)=(k-9+d')_+$,
$s_i=g(9-|D_i|)-g(6-|D_i|)$, $t_i=d_*-|D_i|-4$. The expression with parameters $(j,c_i,w)$ is
$$
 \sum_i I_i\big((t_i)_++c_i+\epsilon{\bf1}_{t_i\ge0}-j-\epsilon\big)
 +\sum_{k=0}^2 w_k e_k+\epsilon e_3 .
$$
Take $(3,s_i,(1,1,1))$, and for $\epsilon=1$ also $(0,0,(0,0,0))$. For every row subset $X$ and $1\le r\le3$ add the following choices, using [the coordinate guards][guards].

* If $|X|+r>9-d'$, take $j=1$, $c_i={\bf1}_{X\cap D_i=\varnothing\ {\rm or}\ s_i=3}$ and weight one at the smallest bound among the last $r$ plus labels, zero elsewhere.
* If $|X|+r>d'$, take $j=2$, $c_i=s_i-{\bf1}_{s_i>0,\ X\not\subset D_i}$ and weights one except zero at the largest bound among the first $r$ plus labels.

Indeed, for the two source guards the comparison is strict growth of $(k-9+d')_+$ or of $(k-d')_+$ from $|X|$ to $|X|+r$. Choosing those particular sets of $r$ plus labels meets the pivot tests. The masks in `atoms` are $1,2,4,8,16,32$ for the row labels in the order above, $64,128,256,512$ for the bounds. The constant term multiplying $p$ is absorbed into all five gap coefficients because $\sum I_i=p$. Duplicates are discarded.

## 3. Integration certificate

Use the **integer** parameters $(n_*,b_*,q_*,g_*,h_*)=(7424,1118,405,676,490)$ and the induced $A_*,L_*,C_*,H_*$. Write $z=Sp/N$, $S=128$. Let $\ell(z)$ be the pole loss of §1 substituting starred parameters and $z$ for $p$. Use the first branch through $H_*/2$, the second above it. Let $\kappa(z)$ be the maximum in §2 with the same substitution, replacing $A_0+1$ by $A_*$, $m_p$ by $z/2$ and $u\bmod z$ by $u-z\lfloor u/z\rfloor$. On
$$
 S/24\le z\le z_G=\min(n_*,(n_*+q_*-g_*+h_*)/2)=7643/2
$$
the pole loss equals $2n_*$. For example in the lower branch $\min(z,L_*-z,A_*)\le A_*$, and $H_*-2z\ge H_*-2z_G=A_*-q_*$. Thus the saving can be subtracted directly. Elsewhere we omit the extra saving.

The weighted prime number theorem gives a log clearing exponent at most
$$
 \frac{(n_*+H_*-b_*)^2-4n_*^2}{8S^2}\log 2+
 \frac1{S^2}\int_0^{H_*}\ell(z)\,dz -
 \frac1{S^2}\int_{S/24}^{z_G}\kappa(z)\,dz .
 \tag{A}
$$
In fact a linear loss $f(z)$ in the starred units costs $(N/S) f(z)\log p$ per prime. For a step function the assertion follows from $\sum_{p\le X}\log p\sim X$ by differencing, hence for bounded piecewise continuous functions by approximation. The cuts, floors and plus order on the retained interval have only finitely many changes. Away from any small neighborhoods of these changes, $+1$ and the half-unit in the exact model preserve the order and floors for large $N$ and change lengths and bounds by $O(1)$ in the original units. In the neighborhoods we may discard the saving, then shrink their total length to zero. The small odd primes and rounding errors in §1 cost $o(N^2)$.

**Exact evaluation.** In [`pole_cost`](arithmetic.py), each minimum or maximum chooses an affine expression at the midpoint. If any comparison crosses inside the interval, split and repeat. A piece with no such crossing integrates exactly by its midpoint. In `pieces`, all changes for $\kappa$ are included by adjoining the ratios $u/k$ in range for positive integers $k$ and
$$
 u\in\{b_*,A_*,L_*,H_*,q_*,2h_*,2(q_*+h_*)\}
 \cup\{|v-w|:v,w\in\{b_*,A_*,L_*,H_*\}\}.
$$
Indeed the two shifted $h$ bounds never coincide and their comparisons with the $q$ bound require $(q_*+h_*)/z$ to be an integer or half-integer. On each piece `lines` uses twice the gap and bound coefficients, so all intercepts and slopes are integers. Its last shift is $2\lfloor h_*/z+1/2\rfloor-1$. In `integrate`, for each slope retain the largest intercept. In increasing order of slopes a new line beats the previous one to the right of their intersection. Pop the previous line if this intersection is at or before its start. This gives the exact upper envelope by induction. Integrate each line and divide by two.

The [replay](replay.py) gives dyadic coefficient $49120457/131072$, pole integral divided by $S^2$ equal to $409795057/65536$, and saving divided by $S^2$ greater than $22.9180779$ from $14671$ line pieces. Using the full rational sum and an upper bound for $\log 2$ gives (A) **strictly below** $6489.82164$. The smaller checks at strides four and 32 use different cutoffs and are controls only.

Take a common integer multiplier from these valuation bounds for *all* inputs and minors, rounding the required powers up when necessary. Multiplying also by $(dN)!$ clears coefficients by finite differences in the binomial basis. This proves the arithmetic assertion used in [§6](proof.md).

[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[v7]: https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[gain]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/BetaLawGain.lean
[finite]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaFiniteModel.lean
[atoms]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaAtoms.lean
[guards]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaCombCutArithmetic.lean
[descriptor]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaDescriptor.lean
[pool]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaPoolCorank.lean
[digit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaFinite.lean
[fibre]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaFibre.lean
