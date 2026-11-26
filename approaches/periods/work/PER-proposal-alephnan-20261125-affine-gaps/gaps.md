# An unconditional density of empty coefficient boxes

Write $A_b^{(2)}=A_2/B$ and retain $T_m=2^{\lfloor m/8\rfloor}$ and the full band $m/3\le b\le m/2$. Choose an integer $t_m=3m-O(\log m)$ at which $2 A_b^{(2)}\equiv2\eta\bmod2^{t_m}$ for every profile. Write $e$ for the odd representative of $2\eta\bmod2^{t_m}$. Put
$$
 N_m=8T_m\sum_b U_b,\qquad D_m=8T_m\sum_b2U_b|A_b^{(2)}-G| .
$$
Call an even total occupied if some **odd positive** $u\le N_m$ and integer $p$ satisfy
$$
 p\equiv e u\pmod{2^{t_m}},\qquad |p-2Gu|\le D_m .                 \tag{13}
$$
This set depends only on two scalar inequalities and one dyadic congruence. It contains every successful total for the actual affine coefficient condition (4), after changing the sign of all coefficients if necessary. The factor 8 gives exactly the wider finite strip in the multiindex all-profile dual construction.

**Theorem 4.** The occupied totals have upper natural density less than $0.99$ and upper logarithmic density less than $0.963$, both relative to the even integers. Hence a positive lower natural and logarithmic density of all even totals admits an odd integer $h_m$ with
$$
       \sum_{b\in\mathcal J_m}\left\|\frac{h_m P_b}{2L^2}\right\|
                       <\frac1{2T_m}.                              \tag{14}
$$
Each certificate (14) proves that the actual box for (4) is empty. No algebraicity hypothesis at either place is used. The numerical constants are conservative and do not give a full-density obstruction.

## Constants and an irrationality measure at two

Let $c_0=26952439429304/62896461292665>0.4285$. The multiindex integral for $c(q)$ gives $c(q)\ge c_0$ for $1/3\le q\le1/2$. Here is an exact finite proof of the bound. Partition that interval into 24 equal subintervals $[l,r]$. Truncate its positive defining integral at $1\le x\le24$. On each subinterval use the sufficient conditions $\{x\}<1/2$ and
$$
 \lfloor x\rfloor-\lfloor rx\rfloor-\lfloor(1-l)x\rfloor\ge1.
$$
These imply a carry for every parameter in the subinterval. Split at half-integers and at each $j/r,j/(1-l)$ in the $x$ interval, test a midpoint, and add $1/a-1/b$ whenever the full interval $(a,b)$ contributes. The minimum lower sum is $c_0$, as reproduced with rational arithmetic in [the replay](replay.py). [Multiindex content integral (13)](https://github.com/alephnan/CatalanTranscendence/blob/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/heights.md)

Put
$$
 A=2.246+\tfrac98\log2-c_0,\quad B=1.105-\tfrac98\log2+c_0,\quad
 C=3\log2,\quad \kappa=\frac8{4-2/\log2}.
$$
The uniform bounds of the multiindex construction yield $\log N_m\le(A+o(1))m$, $\log D_m\le(-B+o(1))m$, and $t_m\log2\ge(C-o(1))m$. A constant factor in $N_m$ or $D_m$ disappears into these errors.

For any rational $x$ of primitive height $H$, as $v_2(x-\eta)\to\infty$ one has
$$
       (\log2)\,v_2(x-\eta)\le (\kappa+o(1))\log H .                 \tag{15}
$$
We include the comparison because the same rational may occur at several total degrees. Let $c_j/d_j$ be Calegari's comparison quotients in lowest terms. Their primitive heights $J_j$ satisfy $\log_2 J_j\le(4+2/\log2+o(1))j$ by his (4.11). With the 2013 recurrence normalization $v_2(c_j/d_j-\eta)=8j-5-2s_2(j)-2s_2(j-1)$. For $k=v_2(x-\eta)$ take $j=\lceil k/8+\sqrt k\rceil$. The comparison precision is strictly greater than $k$ for all large $k$. The integer cross determinant with $x$ is nonzero, has absolute size at most $2HJ_j$, and is divisible by $2^k$ since both reduced denominators are integers. Therefore $\log_2 H\ge(1-(4+2/\log2)/8-o(1))k$, giving (15). The same references identify the normalization and fix the sign of $\eta$. [Calegari 2005, (4.11)–(4.15)](https://math.uchicago.edu/~fcale/papers/Beukers.pdf) · [PR 41, exact precision (2)](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

## A gap between clusters, even when slopes repeat

Put $\rho=(B+C)/A>1.09$ and $R=\kappa A/C$. A point satisfying (13) defines the rational $p/(2u)$. For points $(u,p)$ and $(v,q)$ at $m\le n$, the integer $pv-qu$ is divisible by $2^{\min(t_m,t_n)}$. Its absolute value is at most $vD_m+u D_n$. Given any $1<\rho'<\rho$, these comparisons force $pv=qu$ for all sufficiently large $m\le n\le\rho' m$. Uniformity follows by bounding $t_j\log2\ge(C-\epsilon)j$, $\log N_j\le(A+\epsilon)j$, and $\log D_j\le-(B-\epsilon)j$ throughout the tail. This proves uniqueness already at the same total.

Conversely if points at $m\le n$ give one rational $x$, its primitive height is at most $e^{(A+o(1))m}$ by the first representation. Its precision at $n$ satisfies $v_2(x-\eta)\ge t_n-1$ since $v_2(u)=0$ for each representative. Formula (15) gives $n/m\le R+o(1)$. Thus, for any $R'>R$, group successive occupied totals whenever the ratio to the preceding total is at most $\rho'$. Each resulting cluster has a single slope, its last and first totals have ratio at most $R'$, and the first total of the next cluster is greater than $\rho'$ times the last total of the preceding cluster. This remains true if a slope reappears in a later cluster.

For clarity the extremal upper densities of any sets with such clusters are bounded by
$$
 \overline d_{\log}\le
 \frac{\log R'}{\log R'+\log\rho'},\qquad
 \overline d_{\rm nat}\le \frac{R'-1}{R'-1/\rho'}.                  \tag{16}
$$
In logarithmic coordinates the occupied intervals have length at most $\log R'$ and intervening gaps have length at least $\log\rho'$. The harmonic sum over even integers differs from half the corresponding length by $O(1/a)$ on an interval starting at $a$. These errors sum to $O(1)$ since the cluster starts grow at least geometrically.

For the natural density let $a_i,b_i$ be the endpoints of a cluster and let $X=b_i$. In ordinary interval length, if all preceding occupied intervals cover at most $d b_{i-1}$, then at this endpoint their total length is bounded by $d a_i/\rho'+b_i-a_i$. For $d=(R'-1)/(R'-1/\rho')$ this is at most $d b_i$, since $b_i\le R'a_i$. An initial finite segment contributes $O(1)$ throughout the induction. At an intermediate point of a cluster the same inequality applies to its truncated endpoint, and along a gap the covered length is constant. The counts of even endpoints add $O(\log X)$ as the starts grow geometrically. This proves (16). Let $\rho'\uparrow\rho$ and $R'\downarrow R$. The rational log enclosures in the replay give the constants of the theorem.

If (13) is empty, the continued-fraction construction in the multiindex predecessor supplies (14). Its size hypothesis $N_mD_m<2^{t_m}$ holds for every sufficiently large $m$ since $A-B<C$. In particular the derivation of this particular multiplier needs only the emptiness of the wider strip, not the arithmetic nature of either target. Multiplying (4) by an odd $h_m$ would give a half-integer modulo one, whose distance to zero contradicts (14) and $|z_b|\le T_m$. [Multiindex continued-fraction construction, (18)](https://github.com/alephnan/CatalanTranscendence/blob/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/dual.md)

## The remaining real-only window

For actual coefficient lifts additionally satisfying $|u_*|\le e^{0.782m}$, the upper logarithmic density is below $0.045$ and the upper natural density is below $0.076$, relative to the even totals. This includes the entire sharpened sufficient real cap $0.781699\ldots$ of the multiindex construction. The estimates here constrain a necessary condition for actual lifts and leave room for exceptional totals.

Set $k=0.782$, $d=2/3$, $J=2\log2$ and retain the constants $B,C,\kappa$ above. The first-weight proof clears $R_1$ by the *nested* odd integer
$$
 E_m=\prod_{\substack{p\ {\rm odd\ prime}\\p\le 2m/3}}p^{\lfloor\log_p(2m-1)\rfloor},
 \qquad \log E_m=(d+o(1))m .
$$
At $m\le n$ the determinant $E_n(R_{1,m}u_n-R_{1,n}u_m)$ is an integer. It has dyadic valuation at least $2m-O(\log(n+2))$ since $u_m,u_n$ are odd. Its real size is at most $\exp((k+d)n-Bm+o(n))$ whenever $n/m$ is bounded. Here the bound with the sharper $B$ follows by inserting $c_0$ in the first-weight estimate (7).

First group the successful totals by the weight-two slope $p/(2u)$ as in the preceding proof, now with the height cap $k$. For any constants strictly inside the eventual gap and duration, adjacent groups are separated by the factor $\rho_2=(B+C)/k$ and each group has duration ratio at most $R_2=\kappa k/C$, in the limiting sense of (16). Within a group the fixed rational slope has odd primitive half-denominator $u_0>0$, meaning the reduced denominator is $2u_0$. Each $u_m$ is an odd integer multiple of $u_0$. At the last of any two totals $m\le n$ in the group, (15) gives $\log u_0\ge(C/\kappa-o(1))n$ since the real slope is close to $G$ and its primitive height is $O(u_0)$. Divide the preceding integer first-weight determinant by the odd integer $u_0$. It is still an integer with the same dyadic lower bound. It must vanish for $n/m$ strictly below
$$
   \rho_1=\frac{B+J}{k+d-C/\kappa}.
$$
Thus within the group, two changes of first-weight slope $R_1/u$ must be separated by corresponding gaps. If the first-weight slope at $m$ and $n$ agrees, its nonzero reduced numerator has absolute value at most $\exp((k+d+o(1))m)$ by its first representation. Its second representation has numerator divisible by $2^{2n-O(\log n)}$ after reduction, since both the odd denominator of $R_1$ and $u_n$ are odd. Therefore a first-weight cluster has ratio at most $R_1'=(k+d)/J$ in the limit. The inequalities $R_2<\rho_1^2$ and $\rho_2>\rho_1>1$ leave at most two such clusters per weight-two group. This argument works if separate groups happen to have a repeated slope.

Here are details of the resulting densities. For slightly weakened bounds $R>R_1'$, $r<\rho_1$ and $g<\rho_2$, every group consists of $j=1$ or $j=2$ clusters of length at most $\log R$ in logarithmic coordinates. Its internal gaps have length at least $\log r$ and the gap before the next group has length at least $\log g$. The limiting upper logarithmic density is at most the maximum over $j=1,2$ of
$$
 \frac{j\log R}{j\log R+(j-1)\log r+\log g}.
$$
For natural density, after a gap of ratio $t$ and a cluster of ratio at most $R$, an upper endpoint density $s$ increases to at most $1-1/R+s/(tR)$. This follows by filling the whole cluster, and the relative coverage increases with its length when the earlier density is at most one. Applying this update first with $t=g$ and then, if necessary, with $t=r$, shows that the larger of the two fixed points
$$
  \max_{j=1,2}
 \frac{(1-1/R)\sum_{i=0}^{j-1}(Rr)^{-i}}
      {1-1/(g R^j r^{j-1})}
$$
bounds the upper natural density. Partial clusters or partial groups obey the same bound, as in (16). Both overheads from even integer endpoints are negligible. The exact constants approach $R=1.04499\ldots$, $r=1.84652\ldots$ and $g=3.62298\ldots$. The logarithm enclosures in the replay give the stated strict density bounds. A separate worker auditing the lattice supplied the first-weight clustering and the cancellation of its common odd factor.
