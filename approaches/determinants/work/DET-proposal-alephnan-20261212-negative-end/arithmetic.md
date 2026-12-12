# Common clearing for all the minors

**Result A.** For the design in [§1 of the proof](proof.md) there is a common positive integer multiplier for all values $P_{I,J}(x)$ at all $x\in\mathbb Z$ with log at most
$$
 (7240.41535+o(1))N^2.
$$
The same exponent suffices for clearing all coefficients. We prove this with the pole counts of [OpenAI, §3][odd] and [Litsey, §3][v7], and the first-digit method of [Litsey, G239, §3][paper]. The argument adapts the [preceding polynomial calculation][previous]. The [moment identities and local reductions](digits.md) and [filtered corank bounds](corank.md) have been proved here for the ranges used below.

## 1. Cost at one prime

Use $L=n+b+q$, $C=L+g$, $H=C+h$, $A_0=b+q+2g$. Write $e=|I|=|J|\le2$ and $m=n-e$. For an integer input $x$ use the $n$ by $n+q$ pool of raw columns $F_j(x)$, $b\le j<L$, given by [equation (3)](digits.md). The column filter is integral. By Cauchy–Binet, bounds on the valuations of **every** raw $m$-minor transfer to the filtered minors. At a fixed prime we may first make any invertible changes of the full column pool over the local integers, since their inverses have integral minors as well. This is why no specified pair of columns has to remain after deletion.

At two, [equation (5) of the local note](digits.md) gives a loss of at most
$$
 \frac{(n+H-b-2\kappa)^2}8-(n-g-\kappa)(g-\kappa)+o(N^2)
$$
powers of two. The small odd primes $p\le2\sqrt H$ together cost $O(n\sqrt H\log(H+2))=o(N^2)$ in the log by the entry bound in that note. No prime $p>H$ contributes.

For $2\sqrt H<p\le H$ every raw column loses at most two powers by [§3 of the moment proof](digits.md), including the polar part. We will only use the finer reductions (10)–(12) there when $p>2w$. Put $u_+=\max(u,0)$. We now bound the total loss by a function $\ell_N(p)$.

* **Lower range, $2p\le H$.** Take
$$
 d_0=(\min(p,L-p,A_0)-\max(b,H-2p))_+ .
$$
For $\max(b,H-2p)\le j<\min(p,L-p,A_0)$ both $F_j,F_{p+j}$ occur. Such a pair requires $2p>H-A_0$, which implies $p>2w$ since $H-A_0=6918N/128>4w$. Replace $F_{p+j}$ by the sum, which loses at most one power by [the paired formula (11)](digits.md). The $d_0$ pairs are disjoint. Every choice of $m$ columns from the new pool uses at least $(d_0-q-e)_+$ of these sums. The total loss is at most
$$
 2m-(d_0-q-e)_+\le \ell_N(p)=2n-(d_0-q)_+.
$$

* **Upper range, $2p>H$.** Write $J_*=H-p$, $K_*=L-p$. The design has $2w<H/2$, $b<H/2$ and $g+h\le L$, so $b<p$ and $K_*\le J_*<\min(p,L)$. Define
$$
 \begin{aligned}
 T&=(\min(A_0,K_*)-b)_+,\qquad
 E_*=(\min(b,J_*)-\max(0,K_*))_+,\\
 R_*&=(K_*)_++(J_*-b)_+-T.
 \end{aligned}
$$
The noncentral columns are the low columns $b\le j<J_*$ and the high columns $p+j$ for $0\le j<K_*$. For $b\le j<\min(A_0,K_*)$ replace each high column by its sum with the corresponding low one. As above $T$ sums lose at most one power and $R_*$ other noncentral columns lose at most two.

Those $R_*$ columns furnish all the vectors $V_l$ for $0\le l<J_*$ in [equation (11)](digits.md) as leading residues up to sign, except possibly the $E_*$ indices $\max(0,K_*)\le l<\min(b,J_*)$. Indeed if $l\ge b$ we have the low column. If $l<b$ and $l<K_*$ we have the unpaired high column with leading residue $-V_l$ because $l<b\le A_0$. By [equation (12)](digits.md), $pF_j$ at every remaining central index is integral with residue $-\sum_{0\le l<J_*}V_l/(j-l)$. For each represented $V_l$ take a representative column $Y_l$ with $p^2Y_l\equiv\sigma_l V_l$, $\sigma_l=\pm1$. Add $p\sigma_l Y_l/(j-l)$ to the central column. All denominators are units, and the operation is an invertible shear. Now the residues of the central columns scaled by $p$ span dimension at most $E_*$. Use a basis adapted to the kernel of this residue matrix and lift its change of basis to the local integers, where its determinant is a unit. Thus at most $E_*$ central columns still lose one power and all others are integral. Counting the losses on $m$ columns gives
$$
 \min(2m,m+R_*,2R_*+T+E_*)\le
 \ell_N(p)=\min(2n,n+R_*,2R_*+T+E_*).
$$
These operations are valid also when the high range is empty or there are no central columns.

## 2. Additional saving

For $\max(2w,2\sqrt H)<p\le\min(n,(n+q-g+h)/2)$ use also the [filtered corank bound](corank.md). Let $\nu_*(p)$ be the largest of zero and its expressions (3)–(4) with the choices specified there. The reduction of $p^2\widehat{\mathcal A}(x)$ has corank at least $\nu_*(p)$. Every $m$-minor then loses at most
$$
 2m-\max(0,\nu_*(p)-e)\le 2n-\nu_*(p)
$$
powers, by reducing unit pivots modulo $p$ and extracting a power from each remaining row. We may choose the better of this and the pole bound since both hold for the same filtered minors.

## 3. Integrating the costs

Write the fixed design as
$$
 (n_*,b_*,q_*,g_*,h_*,\kappa_*,w_*)=(7424,1113,380,735,229,-225,584),\qquad S=128,
$$
with $S\mid N$ and $(n,b,q,g,h,\kappa,w)=(N/S)(n_*,b_*,q_*,g_*,h_*,\kappa_*,w_*)$.
Thus $(L_*,C_*,H_*,A_*)=(8917,9652,9881,2963)$, where $A_*$ corresponds to $A_0$. In particular $|\kappa|<\min(g,h)$, $2g<n$, $b<H/2$, $g+h\le L$. Set $z=Sp/N$. Let $\ell(z)$ be the formula in §1 with starred parameters and $z$ in place of $p$. This gives exactly $\ell_N(p)=(N/S)\ell(z)$. Use the saving only for
$$
 1168=2w_*<z\le z_G=\min(n_*,(n_*+q_*-g_*+h_*)/2)=3649 .
$$
On this interval $H_*-2z\ge A_*-q_*$, so that the lower branch applies and $\ell(z)=2n_*$. For sufficiently large $N$ the lower endpoint gives $p>2\sqrt H$ as required. Let $\nu(z)$ be the bound $\nu_*$ of §2 in the same starred units with the following substitutions. Use $A_*$ for $A_0+1$, $z/2$ for $s_p$ and $u-z\lfloor u/z\rfloor$ for a remainder.

These expressions are piecewise linear with finitely many pieces on the retained interval. Indeed the quotients in [the count, §1](corank.md) and the orders of the cuts and plus bounds are constant on the interiors of the subintervals described below. Off any fixed neighborhoods of the finitely many breakpoints, the corrections of $+1$ in $A_0+1$ and $-1/2$ in $s_p$ preserve the quotients and order for large $N$. Each resulting error in a saving is bounded independently of $N$, since the ten labels and the ranks are bounded. For the retained design no two distinct cuts or ordered plus bounds coincide identically on an open interval. One can omit the saving on the neighborhoods and then shrink them.

The [prime number theorem, DLMF (25.16.1) and (25.16.3)](https://dlmf.nist.gov/25.16.i) gives $\sum_{p\le X}\log p=X+o(X)$. Indeed the contribution of the higher powers in $\psi(X)$ is at most $\sqrt X\log X$ by grouping terms at each prime. By differencing for step functions and approximation, the log of a common multiplier for the integer values divided by $N^2$ has limsup bounded by
$$
 \frac{(n_*+H_*-b_*-2\kappa_*)^2-8(n_*-g_*-\kappa_*)(g_*-\kappa_*)}{8S^2}\log 2
 +\frac1{S^2}\int_0^{H_*}\ell(z)\,dz
 -\frac1{S^2}\int_{2w_*}^{z_G}\nu(z)\,dz .
 \tag{A}
$$
Each prime in a fixed scaled interval contributes a cost in units $(N/S)\log p$, hence the $1/S^2$ factors. We may round all required powers upwards, with total rounding cost $O(N)$ by the same theorem.

**Exact computation.** In [arithmetic.py](arithmetic.py), `pole_cost` compares affine expressions at a midpoint and splits whenever a comparison has a crossing inside the interval. Once there are no crossings the integral is exact by the midpoint rule. For the corank saving `pieces` includes the two endpoints and all ratios $u/k$ in range, $k$ a positive integer, from
$$
 u\in\{b_*,A_*,L_*,H_*,q_*,h_D^*,2(h_P^*+w_*),2(q_*+h_P^*+w_*),q_*+h_D^*,|4\kappa_*+2w_*|\}
 \cup\{|v-w|:v,w\in\{b_*,A_*,L_*,H_*\}\}.
$$
Here $h_P^*=h_*+\kappa_*$ and $h_D^*=h_*-\kappa_*$. The differences locate exchanges among the four remainders. A tie of the two endpoint bounds requires $(2\kappa_*+w_*)/z$ to be a half-integer. Coincidence of the $q$ bound with one of them requires $(q_*+h_D^*)/z$ integral or $(q_*+h_P^*+w_*)/z$ a half-integer. On each piece `lines` computes twice the affine coefficients, which are integers. In particular the shift for the remainder of $h_P^*+w_*+z/2$ is $2\lfloor(h_P^*+w_*)/z+1/2\rfloor-1$. The minus bound $z/2+w_*$ introduces no internal breakpoint. The linear weights are exactly those of [corank.md, §§3–4](corank.md). For each slope retain the largest intercept. In increasing order of slope, a new line replaces the final line starting at their crossing. If the crossing is no later than the previous line's starting point, discard that previous line and repeat. This gives the upper envelope, restricted at integration to the original piece. Divide its integral by two for the doubled coefficients.

The [replay](replay.py) gives dyadic coefficient $55964161/32768$, pole integral after division by $S^2$ equal to $199822359/32768$ and normalized saving
$$
 \frac{490028095273}{11808276480}>41.4986976
$$
from $48$ line pieces. Using the exact rational saving and an upper bound for $\log 2$ gives (A) **strictly below** $7240.41535$.

Take the product of the prime powers for all inputs and minors, choosing a single bound at each prime. This gives the asserted common multiplier for integer values. Since the degree is at most $dN=n-g-\kappa$, a further factor $(dN)!$ gives integral coefficients by finite differences in the binomial basis. Its log is $o(N^2)$.

[previous]: https://github.com/alephnan/CatalanTranscendence/blob/51ea4920733476746eb6a6169dfea8c5080ccb3f/approaches/determinants/work/DET-proposal-alephnan-20261212-deformed-energy/arithmetic.md
[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[v7]: https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
