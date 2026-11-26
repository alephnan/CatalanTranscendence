# Odd lifts on an unbounded sequence of totals

Use the full band and the constants and successive minima in the [fixed-total volume calculation](volume.md). Write
$$
 J=2\log2+d_3-2,\quad C=3\log2,\quad
 D=5\log2+d_3-2-S-2F=3\tau_{\rm vol}.
$$
The logarithmic size of the vertical step $W_m/L$ is $Jm+o(m)$. The product of the three successive minima has logarithm $Dm+o(m)$. All coefficient exponents below use natural logarithms. Define
$$
 \alpha_\pi=-(S+F+4/3)/2,\quad \alpha_R=-(S+F)/2,\quad \alpha_J=(C-S-F)/2,
 \qquad \tau_i=(D-\alpha_i)/2\quad (i=\pi,R,J).
$$

**Theorem 5.** For every fixed $\tau>\tau_\pi=1.93665\ldots$, the even totals with an actual odd affine lift at coefficient exponent $\tau$ have **positive lower natural density** relative to all even integers. If $G$ is algebraic the same holds at every $\tau>\tau_R=1.60332\ldots$. If both $G$ and the dyadic $\eta$ are algebraic it holds at every $\tau>\tau_J=1.08345\ldots$. The unconditional statement uses the proved ordinary irrationality exponent $\mu(\pi)=2$.

Hence zero lower natural density of successful totals at a fixed exponent above $\tau_R$ would prove real transcendence. Zero lower natural density of success above $\tau_J$ would prove transcendence of at least one of the two targets. Failure on an arbitrary infinite subsequence at a fixed exponent greater than $J-F=1.94285\ldots$ already suffices for real transcendence by the fixed-total result.

## An unconditional subsequence from the dyadic target alone

A direct argument gives an additional feature at the slightly larger exponent $J-F$. At an unbounded sequence of totals one can impose $\max(|u|,|p|)\le\exp((C/2+o(1))m)$ on the odd pair itself. In particular this affirmative bound does not need the irrationality exponent of $\pi$.

Let $\mathcal A_s=\{(u,p)\in\mathbb Z^2:p-2\eta u\in 2^s\mathbb Z_2\}$. Its index is $2^s$. Write $H_s$ for its shortest nonzero maximum norm. At arbitrarily large $s$ we have $H_s\ge 2^{s/2}/3$. Otherwise, for every large $s$ a shortest pair in $\mathcal A_s$ and one in $\mathcal A_{s+1}\subseteq\mathcal A_s$ have an integer determinant divisible by $2^s$, of absolute size at most $2\sqrt2\,2^s/9$. They therefore belong to one rational line for every large $s$. Write $(u_0,p_0)$ for a primitive pair on it. The number $p_0-2\eta u_0$ has finite valuation by irrationality of $\eta$, so a nonzero multiple of this pair in $\mathcal A_s$ has size $\gg 2^s$. This contradicts the assumed shortest-pair bounds.

At each of the resulting $s$ choose even $m$ with $3m-K\log(m+2)\ge s$ and $3m-s=O(\log m)$, where the fixed $K$ gives the uniform precision in [Theorem 2](smith.md). The actual projected lattice $\mathcal L_m$ of [the fixed-total argument](volume.md) is contained in $\mathcal A_s$, and has index $2^{s+O(\log m)}e^{O(\sqrt m)}$ in $\mathbb Z^2$. Its first minimum is at least $2^{s/2}/3$. Minkowski's second theorem in the square gives two independent pairs of maximum norm at most $2^{s/2}e^{O(\sqrt m)}$. Subtract nearest even multiples of these from any odd projected pair to obtain a genuinely odd pair with the same bound up to a factor two. This uses the actual projected congruence at its full depth. Its middle-coordinate lift nearest $(\pi/4)u$ has error at most $W_m/(2L)=e^{(J+o(1))m}$. Since $C/2<J$, both the real inner box and integral coefficient rounding in [Theorem 3](box.md) apply at exponent $J-F+o(1)$. The concurrent multiindex author suggested using variable dyadic depth to obtain such a subsequence.

There is a quantitative gap bound for these $s$. Put $\kappa=8/(4-2/\log2)$, the upper dyadic approximation exponent in [equation (15)](gaps.md). A run of small minima at all levels $s,\ldots,t$ forces the same primitive line there. Its height $H_0=\max(|u_0|,|p_0|)$ is at most $2^{s/2}$. For every $\epsilon>0$, (15) gives $v_2(p_0-2\eta u_0)\le(\kappa+\epsilon)\log_2 H_0+O_\epsilon(1)$: a primitive pair with positive precision has odd coordinates, and division by $2u_0$ costs just one bit. The multiplier of this line at level $t$ has size $\ll2^{t/2}/H_0$. Hence $t\le t/2+(\kappa-1+\epsilon)\log_2 H_0+O_\epsilon(1)$, so $t/s\le\kappa-1+o(1)$. For every fixed $K>\kappa-1=6.17\ldots$ and all sufficiently large $M$, an even $m\in[M,KM]$ therefore has the odd-pair and coefficient bounds just proved.

This bounded-pair construction occupies a positive lower density at coefficient exponent $J-F+o(1)$. Fix $r=51/50$. For any depth from $s$ through $rs$ following a good $s$, the same lower bound $2^{s/2}/3$ on the first minimum holds by nestedness. At each corresponding even total $m$ whose common depth lies in this interval, the second projected minimum and resulting odd pair have size at most $\exp((C(1-1/(2r))+o(1))m)$. This exponent is strictly less than $J$, so the nearest middle lift still has coefficient cost $e^{(J-F+o(1))m}$. Rounding the ends costs $O(\log m)$ in total degree. Good depths recur at ratios less than $7$. Every sufficiently large geometric block of ratio arbitrarily greater than $7r$ therefore contains a whole success interval of multiplicative length $r-o(1)$. This gives lower natural density at least $(r-1)/(7r)$ and lower logarithmic density at least $\log(r)/\log(7r)$ relative to even totals.

A variant gives the full two-dimensional approximation tradeoff at actual projected depth. For any fixed $a>0$, on its own unbounded sequence of even totals there are odd projected pairs with
$$
 |u|\le e^{(a C+o(1))m},\qquad |p-2Gu|\le e^{((1-a)C+o(1))m}.
$$
Use the parallelogram $|u|\le2^{as},\ |p-2Gu|\le2^{(1-a)s}$ at level $s$. If the first minimum is below a sufficiently small fixed $c_a>0$ at all late levels, two consecutive shortest vectors have determinant at most $c_a^2(2^a+2^{1-a})2^s$. Its dyadic divisibility forces a fixed rational line. For a primitive pair on that line, its real error is nonzero by irrationality of $G$, and its required integer multiplier grows at least as $2^s$ by irrationality of $\eta$. This contradicts its real error budget since $1-a<1$. At the infinitely many remaining levels proceed by the same inclusion $\mathcal L_m\subseteq\mathcal A_s$, second-minimum estimate, and odd rounding. For $a>1$ the real discrepancy decays exponentially; its product with the first bound still has exponent $C$. This variant was supplied by the concurrent multiindex author.

## Commensurability at adjacent totals

Use common rational coordinates $(u,r,p)=(u,V/L,P/L^2)$, with $p$ integral, for every $\Gamma_m$. The fixed real transformation $(u,r,p)\mapsto(u,r-(\pi/4)u,p/2-Gu)$ is independent of $m$. In these coordinates
$$
 [\Gamma_m+\Gamma_{m+2}:\Gamma_m]=e^{O(\sqrt m)},\qquad
 [\Gamma_m+\Gamma_{m+2}:\Gamma_{m+2}]=e^{O(\sqrt m)}.                 \tag{19}
$$
We prove both bounds by localization. Integrality of $p$ is the same restriction at the two totals. First consider an odd prime $\ell>4\sqrt{m+2}$ which is at most $2m-1$. Before imposing this restriction use the common local coordinates
$$
              (u,\chi\ell r,\chi\ell^2p/2),\qquad
              \chi=(-1)^{(\ell-1)/2}.
$$
These are exactly the coordinates of the [digit lemma](local.md), up to a unit on each individual primitive row. In particular the change of coordinates is independent of $L$. Both raw lattices are integral in these coordinates. When $\lfloor m/\ell\rfloor\ge30$ the [uniform high-digit argument](smith.md) gives the entire $\mathbb Z_\ell^3$ at both totals. For the finitely many smaller quotients, exclude primes dividing $\prod_{|j|\le K_0}(4m-j)$ where the fixed $K_0$ covers the uniform boundary margin in that proof and the shift $4(m+2)-4m=8$. Also omit the finitely many fixed primes dividing the nonzero high minors. The quotient $M$ and the open quartile containing the fractional part of $m/\ell$ now agree at $m,m+2$.

In every rank-three cell both raw lattices are full. At a rank-two cell with $M\ge1$, the **upper** space spanned over $\mathbb F_\ell$ by the high rational vectors depends only on $M$ and its quartile, by the [cell calculation](vertical.md). Its rank and the actual rank both equal two. The lattice has index exactly $\ell$, so it is the full inverse image of this plane. This proves equality of the two raw lattices, without needing their global row normalizers to agree. For $M=0$ both raw lattices contain exactly one odd pole and have index $\ell$; their common plane is the equality of their last two coordinates modulo $\ell$ by the [single-pole identity](height.md). Undo the common change of coordinates and intersect both sides with $p\in\mathbb Z_\ell$. This gives equality of the two $\Gamma$ lattices at every retained prime. At $\ell>2m+3$ the central consecutive determinant is a unit in the unscaled rational coordinates at both totals. Primes in the gap at $2m$ are among the boundary exceptions just listed.

For each remaining odd prime $\ell$ set $e=\max(v_\ell(L_m),v_\ell(L_{m+2}))$. Use the common ambient lattice with coordinates $(u,\ell^e r,p)$ integral. For either total $n=m,m+2$, put $e_n=v_\ell(L_n)$. The logarithm to base $\ell$ of the local index in that ambient lattice is at most
$$
             v_\ell(\Delta_n^{012})+2e_n+e-3e_n
             \ \le\ v_\ell(\Delta_n^{012})+e .
$$
Indeed imposing integrality of $P/L_n^2$ adds at most $\ell^{2e_n}$ before the coordinate change. The [central determinant bound](smith.md) gives $v_\ell(\Delta_n^{012})+e=O(1+\log_\ell(m+2))$. Primes at most $4\sqrt{m+2}$ have total log cost $O(\sqrt m)$ by $\pi(x)\ll x/\log x$. The remaining boundary exceptions divide a fixed product of nonzero bounded offsets of $4m$, hence contribute $O(\log m)$.

At two both lattices satisfy the common dyadic congruences
$$
 r\in2^{2m-O(\log m)}\mathbb Z_2,\qquad p-2\eta u\in 2^{3m-O(\log m)}\mathbb Z_2 .
$$
Choose integer lower levels valid for both totals. Their ambient index in $\mathbb Z_2^3$ is the product of the two displayed powers, since $2\eta\in\mathbb Z_2$. The actual indices at $n=m,m+2$ have valuations $5m+O(\log m)$, by (8) and (9) and the oddness of $L_n$. The local inclusion in the common ambient lattice therefore costs only $2^{O(\log m)}$. Multiplying the local bounds proves (19).

## Propagating two independent minima

Three lower bounds on the first homogeneous minimum enter the propagation. If the first minimum is at most $e^{(\alpha-\epsilon)m}$ with $\alpha\le\alpha_J$ and fixed $\epsilon>0$, a nonzero vector attaining it has $u\ne0$. Indeed $u=0$ forces $p=0$ by the real weight-two discrepancy since $F+\alpha_J<0$, and any remaining vertical vector has first-weight size at least $e^{(J+o(1))m}$. The following bounds concern $\liminf(\log\lambda_1)/m$.

* Unconditionally it is at least $\alpha_\pi$. Every vector in $\Gamma_m$ has $r$ of odd denominator dividing the [nested integer $E_m$](gaps.md) with $\log E_m=(2/3+o(1))m$. The single-pole cancellation used there needs only that $p$ is integral and holds regardless of parity. If $\lambda_1\le e^{(\alpha_\pi-\epsilon)m}$, then the integers $q=E_m u$, $n=4E_m r$ satisfy $|q|\le e^{O(m)}$ and $|q|\,|\pi q-n|\le\exp((4/3+S+F+2\alpha_\pi-2\epsilon+o(1))m)$. The exponent is strictly negative. Replacing the pair by its negative if needed makes $q>0$. Bounded denominators are incompatible with irrationality and vanishing error. Such pairs at unbounded totals would improve the ordinary irrationality exponent of $\pi$ by a fixed amount beyond two. [OpenAI, September 2026, theorem and formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/017.md)
* Under algebraicity of $G$ the lower bound is $\alpha_R$. If $\lambda_1\le e^{(\alpha_R-\epsilon)m}$, the integers $u\ne0,p$ satisfy $|u|\le e^{(S+\alpha_R-\epsilon+o(1))m}$ and $|p-2Gu|\le e^{(F+\alpha_R-\epsilon+o(1))m}$. The product saves a fixed exponential factor. Reducing the rational pair preserves a fixed improvement on exponent two, and irrationality excludes bounded primitive denominators. Roth's theorem gives the contradiction. [Roth, rational approximations to algebraic numbers](https://doi.org/10.1112/S0025579300000644)
* Under joint algebraicity one has the stronger lower bound $\alpha_J$ by the [two-place first-minimum criterion](volume.md).

For each of these three conclusions denote the corresponding lower bound by $\alpha$ and let $\tau_0=(D-\alpha)/2$. It suffices to prove the assertion for fixed $\tau>\tau_0$ arbitrarily close to $\tau_0$, since successful odd lifts work at larger bounds too. Suppose that all sufficiently large even $m$ fail at coefficient exponent $\tau$. Then
$$
 \lambda_3(m)\ge e^{(\tau-o(1))m},\qquad
 \lambda_1(m)\lambda_2(m)\le e^{(D-\tau+o(1))m},\qquad
 \lambda_2(m)\le e^{(\beta+o(1))m},\quad \beta=D-\tau-\alpha<\tau .
$$
For the first claim, take any odd point of $\Gamma_m$, which exists by [Theorem 2](smith.md), and three independent vectors at successive minima. Subtract the nearest even integer multiples of those vectors from the odd point in their real basis. The remainder stays odd and its zonotope gauge is at most $3\lambda_3(m)$. Its actual coefficient cost is at most that gauge plus $e^{O(\sqrt m)}$ by [Theorem 3](box.md). The other two bounds follow from the volume product and the lower bound for $\lambda_1$.

Choose vectors attaining the first two successive minima at each even $m$ and call their rational span $\Pi_m$. The determinant of the two at $m$ and any of the two at $m+2$, measured in the fixed real coordinates, has absolute value at most
$$
             \exp((S+2F+D-\tau+\beta+o(1))m).
$$
Indeed apply the outer box to each vector, factor out the product of its three gauges, and expand the determinant. Replacing $m+2$ by $m$ in the fixed exponents changes only a constant factor. Any nonzero mixed determinant has absolute value at least the covolume of $\Gamma_m+\Gamma_{m+2}$, namely $\exp((S+2F+D+o(1))m)$ by (19). Since $\beta<\tau$, every such determinant vanishes. Both vectors from $m+2$ therefore lie in the plane at $m$. Each pair is independent, so the planes coincide at every large even total.

Write this fixed rational plane as $A u+B r+K p=0$, with $A,B,K$ integers not all zero. For both selected vectors write $\lambda_i$ for their corresponding minima. We have $F+\beta<1.07<C$, $2F+D-\tau<C$, and $S+F+D-\tau<5\log2$ at all three thresholds. These strict comparisons, and the stated decimal exponents, use the [sharp full-band rates](volume.md). There are three cases.

* If $B\ne0$ and $(A,K)\ne(0,0)$, the irrationality of $\eta$ makes $A+2K\eta$ nonzero. The equality $(A+2K\eta)u=-Br-K(p-2\eta u)$ gives $v_2(u)\ge2m-O(\log m)$ on the plane. Its projection to $(u,p)$ is injective. The integer determinant of the two projected vectors is nonzero and divisible by $2^{5m-O(\log m)}$, by expanding it in the columns $u,p-2\eta u$. Its ordinary size is bounded using the columns $u,p-2Gu$ by $\lambda_1\lambda_2 e^{(S+F+o(1))m}$. This is exponentially smaller than the asserted divisibility.
* If $B=0$ and $K=0$, both $u$ coordinates vanish. The $p$ coordinates are divisible by $2^{3m-O(\log m)}$ and have ordinary size at most $e^{(F+\beta+o(1))m}$, so both vanish. Two independent vectors cannot lie on the remaining vertical line. If $B=0$ and $K\ne0$, the plane equation is $p=-Au/K$. At every total at least one vector has $u\ne0$, since $u=0$ again leaves just the vertical line. The dyadic congruence and irrationality of $2\eta$ now give $v_2(u)\ge3m-O(\log m)$. Dividing the ordinary discrepancy $|p-2Gu|\le e^{(F+\beta+o(1))m}$ by $|u|$ proves that the fixed rational number $-A/K$ equals $2G$, contradicting real irrationality. [Calegari, irrationality of the dyadic value](https://math.uchicago.edu/~fcale/papers/Beukers.pdf) · [OpenAI, irrationality of the real series](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)
* If $A=K=0$, the plane is $r=0$. The weight-one discrepancy gives $|u_i|\ll\lambda_i e^{(F+o(1))m}$. The second discrepancy gives the same bound on $|p_i|$. The nonzero integer determinant in $(u,p)$ is divisible by $2^{3m-O(\log m)}$ by the common dyadic congruence. Its ordinary size is at most $\lambda_1\lambda_2 e^{(2F+o(1))m}\le e^{(2F+D-\tau+o(1))m}$, again too small.

These cases exhaust the fixed planes. The independent checking worker on the endpoint track supplied the unconditional plane exclusion using the product of the minima and the lower bound from $\mu(\pi)=2$. The [exact replay](replay.py) verifies the threshold inequalities and six adjacent-total sum indices.

## Gaps between the successful totals

In each of the three cases of Theorem 5, every sufficiently large interval $[M,K M]$ contains an even total with an odd lift at the indicated fixed coefficient exponent. One may take $K=14$ unconditionally, $K=12$ under algebraicity of $G$, and $K=31$ under joint algebraicity. These constants describe different coefficient budgets. The same gap bounds hold for the stronger requirement of three independent homogeneous vectors of zonotope gauge at most $e^{\tau m}$. We prove this form and then transfer it to positive density.

Here is a quantitative version of the plane argument, suggested by the independent endpoint worker. Suppose $\lambda_3(k)>e^{\tau k}$ at every even total $k$ from $m$ to $n$, for a fixed coefficient exponent $\tau$ just above the corresponding $\tau_i$. The plane proof only used this bound on the last minimum, so it applies throughout the block. All adjacent pairs on that block have the same rational plane. Its primitive integer coefficients have height $H=\max(|A|,|B|,|K_1|)$, where $K_1$ denotes the coefficient called $K$ in the proof above. Set
$$
          L_\tau=2/3+S+F+D-\tau,\qquad L'_\tau=L_\tau-2/3,\qquad H_\tau=L_\tau-2\log2 .
$$
At the initial $m$, multiplying the cross product of the two small vectors by the odd denominator $E_m$ clears its single rational coordinate from every minor. Each unscaled minor is at most $\lambda_1\lambda_2 e^{(S+F+o(1))m}$ because the ordinary limiting vector $(1,\pi/4,2G)$ cancels in their exterior product and $F<S$. The cleared minors containing $r$ are divisible by $2^{2m-O(\log m)}$ because this divides each $r$ dyadically and $E_m$ is odd. The remaining minor in $(u,p)$ has the stronger divisibility $2^{3m-O(\log m)}$. Dividing this common integer power from the normal gives $\log H\le(H_\tau+o(1))m$.

If $(A,K_1)\ne(0,0)$, set $\theta=A+2K_1\eta\ne0$. With the same $\kappa$ as above, $\log2\cdot v_2(\theta)\le(\kappa H_\tau+o(1))m$, uniformly in these planes. Indeed remove $\gcd(A,K_1)$. A primitive pair with positive valuation must have both entries odd, whereupon (15) applied to $-A/(2K_1)$ costs only one further bit. The removed gcd contributes at most its logarithm, and $\kappa>1$. A zero entry is covered directly since $2\eta$ is a unit.

At the final total $n$, the first case of the fixed-plane proof now yields
$$
       (5\log2-L'_\tau)n\le \kappa H_\tau m+o(m+n),
$$
since the lower bound on $v_2(u)$ loses at most $v_2(\theta)$. If $B=0,\ K_1\ne0$, instead $v_2(u)\ge3n-v_2(\theta)-O(\log n)$. The projection onto $(u,E_n r)$ is injective. Its nonzero determinant gives
$$
       (5\log2-L_\tau)n\le \kappa H_\tau m+o(m+n).
$$
This last bound suffices in the unconditional case. Under algebraicity of $G$, a different bound is available even if $5\log2-L_\tau$ is negative. For a nonzero $u$ on the plane, the fixed slope gives
$$
 |2G+A/K_1|\le \exp(-(C-F-\beta)n+\kappa H_\tau m+o(m+n)).
$$
For each $\epsilon>0$, Roth's theorem gives a positive uniform lower bound of the form $c_\epsilon H^{-2-\epsilon}$ for the same nonzero left side, because the reduced denominator is at most $H$. Hence
$$
         (C-F-\beta)n\le (\kappa+2)H_\tau m+o(m+n).
$$
The other plane cases give contradictions directly at the last total, as before.

At $\tau_i$ take $\beta=\tau_i$ when evaluating the limiting constants. The first ratio $\kappa H_{\tau_i}/(5\log2-L'_{\tau_i})$ is below $7.2,11.7,30.3$ in the three cases $i=\pi,R,J$, respectively. The second, used only for the unconditional case, is below $13.8$. The Roth ratios $(\kappa+2)H_{\tau_i}/(C-F-\tau_i)$ are below $11.7,11.0$ for $i=R,J$. These give the three claimed integer choices, with strict room to absorb endpoints and the uniform $o(m+n)$. For an arbitrary larger coefficient exponent, use a smaller one arbitrarily close to the threshold. The bounded first-pair construction above gives a separate, shorter gap bound at its own larger coefficient budget.

## From bounded gaps to positive density

For every fixed $0<\delta<1/10$, two even totals $m\le n\le(1+\delta)m$ satisfy
$$
 [\Gamma_m:\Gamma_m\cap\Gamma_n],\
 [\Gamma_n:\Gamma_m\cap\Gamma_n]\le \exp(C_0\delta m+o_\delta(m))
$$
for an absolute $C_0$. These indices equal the two indices in the sum lattice in opposite order. In the proof of (19), odd primes $\ell>4\sqrt n$ with $\lfloor m/\ell\rfloor\ge30$ are full at both totals. Smaller quotients can change cell, or cross the top pole cutoff, only when one of the finitely many numbers $j/4$, $1\le j\le132$, lies between $m/\ell$ and $n/\ell$. Such primes are covered by the intervals $[4m/j,4(1+\delta)m/j]$. Omit also the bounded additive boundary exceptions at both endpoints, costing $O(\log m)$ as before. The prime number theorem bounds the logarithmic prime mass of this fixed union by $O(\delta m)+o_\delta(m)$ uniformly in $n$, with absolute implied constant. Each such prime has bounded local index valuations. Smaller odd primes cost $O(\sqrt m)$, and the two dyadic indices in the common local lattice cost at most $2^{5(n-m)+O(\log m)}$. All remaining local lattices coincide by the proof of (19).

Given $\tau>\tau_i$, fix $\tau_0$ strictly between them. At every anchor $m$ with $\lambda_3(m)\le e^{\tau_0m}$, take three independent vectors realizing this bound. Their multiples by the index $[\Gamma_m:\Gamma_m\cap\Gamma_n]$ lie in $\Gamma_n$ and remain independent. By the preceding estimate and the common real coordinates in [Theorem 3](box.md), their new gauges are at most $\exp((\tau_0+(C_0+|F|)\delta+o_\delta(1))m)$. Indeed the first permitted radius grows from $m$ to $n$ since $S>0$, and the two other radii shrink by at most $e^{|F|\delta m+o(m)}$. Fix $\delta>0$ small enough that this new coefficient exponent is strictly below $\tau$. At every even $n\in[m,(1+\delta)m]$, subtract nearest even multiples of the three independent vectors from an existing odd point, then apply integral coefficient rounding. The resulting odd lift meets the actual coefficient bound $e^{\tau n}$.

Let $K$ be the corresponding constant $14,12,31$ above. For every sufficiently large $X$, there is an anchor between $X/(K(1+\delta))$ and $X/(1+\delta)$ up to integer endpoints. A whole success interval follows it below $X$. The lower natural density is therefore at least $\delta/(K(1+\delta))>0$. Applying the same count to disjoint geometric blocks gives lower logarithmic density at least $\log(1+\delta)/\log(K(1+\delta))$. The regular local prime cells and the fixed uniform dyadic target make the transfer possible. The endpoint worker independently supplied the same interval-transfer argument.
