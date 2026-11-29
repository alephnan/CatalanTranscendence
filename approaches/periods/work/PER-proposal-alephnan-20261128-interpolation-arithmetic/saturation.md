# A moving mixture whose primitive linear form has subexponential growth

**Theorem 3.** Let $N=4m$, $m\to\infty$. There are explicitly constructible nonnegative integral weights supported on $[m,N]$ with $w_m,w_N>0$ and $\sum w_j=O(m^{10})$. Their reduced mixture $P/q=V/U$ satisfies
$$
 G-P/q=2^{-m+O(\log m)},\qquad
 \log q\le m\log2+o(m),\qquad 0<qG-P\le\exp(o(m)).                    \tag{6}
$$
In particular $\limsup m^{-1}\log(qG-P)\le0$. The common odd denominator of the two input sums divides the odd denominator of a *single increment*, $a_{m+1}$, times an integer of logarithm $o(m)$. This is a bound on the full primitive height, including primes above $2N$. Roth's real test with these errors would require $\liminf (\log q)/m<(\log2)/2$. The bound on the linear form in (6) permits growth by an unbounded subexponential factor.

Retain the definitions of [Theorem 1](prime-floor.md). We give the exact moves and the clearing proof. The argument uses rational coordinates and integer weights for the specified Euler germs.

## Two rational adjustments preserving the first coordinate

For $j\ge1$ put
$$
 \begin{aligned}
 b_0&=-j^2(j+1),\\
 b_1&=2(j+1)(3j^2+9j+5),\\
 b_2&=-(2j+5)(6j^2+27j+26),\\
 b_3&=2(j+4)(2j+5)(2j+7).
 \end{aligned}
$$
Write $\mathcal L_j z=\sum_{i=0}^3 b_i z_{j+i}$ and
$$
 D(j)=(j+2)(j+3)(j+4)(2j+3)(2j+5)(2j+7),\qquad
 d(j)=j(3j^4-10j^3-199j^2-584j-488).
$$
Then
$$
                 \mathcal L_j a=0,\qquad \mathcal L_j c=a_j d(j)/D(j).   \tag{7}
$$
Here is a direct rational-function verification. In PR #77's (2)–(3), $c_j=a_j(s_j H_j+t_j)$ with $s_j=1/(2j)+1/(j+1)$. Starting with $\alpha_0=\beta_0=1$, $\tau_0=\eta_0=0$, set $x=j+i$ for an update from $i$ to $i+1$ and take
$$
 \alpha_{i+1}=\frac{x\alpha_i}{2x+3},\quad
 \beta_{i+1}=\frac{(2x+3)\beta_i}{2x+4},\quad
 \tau_{i+1}=\frac{(2x+3)\tau_i}{2x+4}+\frac1{(x+2)^2},\quad
 \eta_{i+1}=\eta_i+\frac1{2x+3}.
$$
Thus $a_{j+i}=a_j\alpha_i$, $t_{j+i}=\beta_i t_j+\tau_i$, $H_{j+i}=H_j+\eta_i$. Substitution of the displayed $b_i$ gives
$$
 \sum b_i\alpha_i=\sum b_i\alpha_i\beta_i=\sum b_i\alpha_i s_{j+i}=0,\qquad
 D(j)\sum b_i\alpha_i(s_{j+i}\eta_i+\tau_i)=d(j).
$$
Expanding these four rational expressions, or the polynomial-identity check in the [replay](replay.py), verifies them identically. Hence the stated output follows for the actual two cutoff sequences. [PR #77, coefficient formulas](../PER-proposal-alephnan-20261125-zero-ratio/real.md)

Multiply the four coefficients of $\mathcal L_j$ by the integer $D(j)/(j+2)$, or by $D(j)/(2j+3)$. Moving these signed multiples of the individual increments $(a_{j+i},c_{j+i})$ gives the two changes
$$
        B_j=\left(0,\frac{a_j d(j)}{j+2}\right),\qquad
        H_j^*=\left(0,\frac{a_j d(j)}{2j+3}\right).                    \tag{8}
$$
Their coefficients in the increments are $O(N^8)$ for $j+3\le N$. These identities preserve $U$ exactly at every place.

## Prime ranges and the first available pole

Use odd primes
$$
 m/\sqrt{\log(N+2)}\le p\le 2N+1,\qquad p^2>2N+1.
$$
Omit the finitely many fixed primes $p\le 173$, divisors of $m+1$, and primes within four of $N$ or $2N$. All these omissions cost $o(m)$ in the eventual common clearing. Write $k=(p-1)/2$. By (2) of PR #77,
$$
       a_j=-\frac{2^{j-1}}{j(2j+1)\binom{2j}{j}}\quad(j\ge1).
$$
For $j\le N$, $v_p(a_j)$ equals $-1$ if $j\bmod p$ is $0$ or at least $k$, and equals $0$ otherwise. There is one binomial carry when the residue exceeds $k$, no carry at $k$, and at most one power of $p$ in $j$ or $2j+1$. For $p\nmid\operatorname{den}(a_{m+1})$ the first $j\ge m+1$ with $v_p(a_j)=-1$ is consequently the first $j_0\equiv k\bmod p$ after $m+1$. It satisfies $m+2\le j_0\le N-2$ for all the retained primes. Indeed for $p\le2m+3$ the wait is at most $p$, and for larger $p$ the first such index is $k$. The omitted endpoints provide room for the adjacent increments. Until $j_0$ all $a_i$ in this interval are $p$-units.

For $p\le N$ the first cubic coefficient that we will use is at $j_1=rp-1$, with $r$ the least integer giving $j_1\ge m+1$. We have $j_1\le N$, and the cubic residue of $c_i$ vanishes for $m+1\le i<j_1$. The only possible supports are $tp-1,tp$ by (3) of [the pole proof](prime-floor.md); the previous $tp$ does not equal $m+1$ by the excluded divisors. At $j_1$, $p^3c_{j_1}\equiv2e_{r-1}\ne0\bmod p$ for large $m$. Indeed $r=O(\sqrt{\log N})$. The denominator of $e_h$ divides $2^{h+1}\operatorname{lcm}(1,\ldots,2h+1)^3$ by the defining series. Since $0<e_h<1$, the numerator and denominator of $2e_h$ have size at most $\exp(O((h+1)\log(h+2)))=N^{o(1)}$ in this range, smaller than $p$.

## Positive implementation and successive choices

The adjustable quantities will be individual increments or signed integral combinations of four increments. Each has a predetermined budget $M-1$ and a coefficient $t\in[0,M-1]$. For a summand $b(a_j,c_j)$ with $b\ge0$, initially put $b(M-1)$ units at cutoff $j-1$ and move $bt$ of them to cutoff $j$. If $b<0$, initially put $|b|(M-1)$ units at $j$ and move $|b|t$ of them to $j-1$. Use separate allocations even when cutoffs coincide. Add one anchor unit at each of $m,N$. Include the initial allocations for **all three steps** before choosing any coefficients. Every allowed operation then preserves the total mass and keeps all weights nonnegative.

1. **Individual increments.** At every $j_1$ impose $p^3 V\equiv0\bmod p$. At every first pole $j_0$ for $p\nmid\operatorname{den}(a_{m+1})$ impose $pU\equiv0\bmod p$. For $p>N$ there is also one equation at $k+1$, namely $p^2V-bpU\equiv0\bmod p$ for $b=p c_k/a_k$. Formula (5) of [the construction](construction.md) gives a unit in the $k+1$ column, and the coefficient in the $k$ column vanishes identically. For these $p$, $k=j_0$ and no cubic pole was possible. Process these coordinates in descending order. The cubic and $U$ equations have units at their first allowed pole and smaller indices preserve them. After the step at $k$, $p^2V\equiv0\bmod p$ as well when $p>N$. At a shared index $j$, different prime requirements are compatible by the Chinese remainder theorem. The cubic prime divides $j+1$, the $U$-prime divides $2j+1$, and the additional prime is $2j-1$. Each of the first two integers has at most one prime divisor exceeding $\sqrt{2N+1}$. Use the product of the moduli for $M$. At this stage all retained $p$ have $v_p(V)\ge-2$, all retained $p>N$ already have $v_p(V)\ge-1$, and $U$ is $p$-integral except possibly at primes of $\operatorname{den}(a_{m+1})$.
2. **Double poles of the second coordinate.** For each retained $p\le N$ let $j=rp-2$ be the first such index $\ge m+1$. It satisfies $j+3\le N$, by $N=4m$ when $p\le m+2$ and by the terminal omissions otherwise. Use a multiple $0\le t<p$ of $B_j$ to impose $p^2V\equiv0\bmod p$. At this $j$ we have $v_p(a_j)=-1$, $v_p(j+2)=1$, and $d(-2)=-24$, a unit modulo $p$. Thus the required coefficient is a unit after multiplication by $p^2$. For every other retained prime $q'$ we have $q'\nmid j+2$, as $j+2\le N+1$ and $pq'>2N+1$. Hence $v_{q'}(B_j^{(2)})\ge-1$, where the superscript denotes the second coordinate. These choices can be made in any order. Now the second coordinate has at most a simple pole at every retained prime.
3. **Simple poles of the second coordinate.** For every retained $p\nmid\operatorname{den}(a_{m+1})$ set $h=j_0-1$. Use a multiple $0\le t<p$ of $H_h^*$ to impose $pV\equiv0\bmod p$. Here $v_p(2h+3)=1$, $a_h$ is a unit, and $d(-3/2)=519/32$ is a unit at the retained primes. Distinct such primes have distinct $h$, since both cannot divide $2h+3\le2N+1$. Process these $h$ in descending order. For a later $h'<h$, $a_{h'}$ is a $p$-unit and $p\nmid2h'+3$, since $h'+1<j_0$. The equation just imposed persists. At every retained prime $q'$, every $H_{h'}^*$ has valuation at least $-1$ in its second coordinate. If $q'\mid2h'+3$, the residue of $h'$ is $(q'-3)/2$ and $a_{h'}$ is a unit. Otherwise use $v_{q'}(a_{h'})\ge-1$. In particular none of these adjustments reintroduces a double pole.

The common mass is $O(N^{10})$. Step 1 contributes $O(N^4)$ since a level carries at most three prime moduli. Each of steps 2 and 3 uses $O(N)$ sets of four coefficients of magnitude $O(N^8)$ and budget $O(N)$. The remaining freedom to divide all weights by a common gcd affects neither $V/U$ nor the conclusion.

## Full height and the first gap

Let $E$ be the least positive odd integer clearing the odd denominators of both $U,V$. Each retained prime costs zero powers unless it divides the denominator of $a_{m+1}$, in which case it costs at most one. For every omitted odd prime $\ell$ at most $3\lfloor\log_\ell(2N+1)\rfloor$ powers are needed by the original $Y$-series and convolution. All $\ell\le\sqrt{2N+1}$ together cost at most $3\pi(\sqrt{2N+1})\log(2N+1)=o(m)$ in $\log E$. The remaining primes below $m/\sqrt{\log(N+2)}$ cost $o(m)$ by the prime number theorem. The excluded divisors of $m+1$ and the finitely many endpoints cost $O(\log N)$. Thus $E$ divides $\operatorname{odden}(a_{m+1})$ times an integer of logarithm $o(m)$, where $\operatorname{odden}$ denotes the odd part of the reduced denominator. By the displayed binomial formula and Stirling's estimate,
$$
 \log E\le\log\operatorname{odden}(a_{m+1})+o(m)=2m\log2+o(m).
$$
At 2, $v_2(a_j)\ge j-O(\log(j+2))$ and the same bound holds for $[u^j]f_2$ by the harmonic formula in PR #77. Convolution gives $v_2(c_j)\ge j-O(\log(j+2))$. Both infinite sums at $1$ vanish in $\mathbb Q_2$ because $f_1(1)=0$. Their tails give $v_2(A_\ell),v_2(C_\ell)\ge\ell-O(\log(\ell+2))$. [PR #77, dyadic cutoff and common zero](../PER-proposal-alephnan-20261125-zero-ratio/dyadic.md)

The integral pair $(EU,EV)$ is divisible by $2^{m-O(\log N)}$. Since $0<U=O(S)$, reducing that pair gives $q\le 2^{m+o(m)}$. Convexity and the positive weight at $m$ bound $G-P/q$ between fixed multiples of $2^{-m}m^{-3/2}/S$ and $2^{-m}m^{-3/2}$ for all large $m$. This proves (6).

One cannot remove every odd denominator with these support and mass bounds. In any positive mixture of polynomial mass on $[m,4m]$, the positive integer $EU$ is divisible by $2^{m-O(\log m)}$, so $\log E\ge m\log2-O(\log m)$. A fixed saving below $\log E=(3\log2/2)m$ would suffice for the real Roth test, as could a comparably strong common factor after clearing. The remaining large primes are now confined to the denominator of $a_{m+1}$ and the corresponding integral gcd is unrestricted.

## Limits of replacing the clearing increment

**Proposition 4.** Fix $A>0$. Take any integers $r_j,t_j$ with $\sum_{j=m+1}^{4m}(|r_j|+|t_j|)\le m^A$, and form $Z=\sum_{j=m+1}^{4m}(r_j a_j+t_j c_j)$. If $Z\ne0$, then
$$
             \operatorname{odden}(Z)\ \ge\ 4^m/m^{O_A(1)}.                \tag{9}
$$
In particular, the logarithmic rate of the single increment $a_{m+1}$ in the uniform clearing proof is optimal among all nonzero rational linear combinations of this specified integral-coefficient type.

Indeed the coefficient estimates in PR #77 give $|a_j|,|c_j|\ll 2^{-j}(j+1)^{O(1)}$ and $v_2(a_j),v_2(c_j)\ge j-O(\log(j+2))$. Thus $|Z|\le 2^{-m}m^{O_A(1)}$ and $v_2(Z)\ge m-O(\log m)$. Multiplying by its odd denominator gives a nonzero integer divisible by $2^{m-O(\log m)}$. The ordinary lower bound on its absolute value gives (9).

There is also a bound for *individual* savings among distinct profiles. Fix $A>0$ and the explicit odd integer $D_m$ consisting of $\operatorname{odden}(a_{m+1})$ times the full omitted-prime powers in the proof of Theorem 3. Thus $\log D_m=2m\log2+o(m)$, and the common odd denominator $E$ of any mixture satisfying those local clearing conditions divides $D_m$. More generally, consider **all** positive mixtures supported on $[m,4m]$ with $S\le m^A$ and $E\mid D_m$. Count two mixtures as the same profile when their two normalized mean coordinates $(U/S,V/S)$ agree exactly.

For different profiles with odd denominators $E_1,E_2$, at least one of $Z=S_2U_1-S_1U_2$, $Z=S_2V_1-S_1V_2$ is nonzero. The coefficients of the cutoffs in $Z$ sum to zero, so telescoping expresses $Z$ in the increments at $m+1,\ldots,4m$ with coefficient norm at most $O(m^{2A+1})$. Also $\operatorname{odden}(Z)\mid\operatorname{lcm}(E_1,E_2)$. Equation (9) yields
$$
 \operatorname{lcm}(E_1,E_2)\ge 4^m/m^{O_A(1)},\qquad
 \gcd(D_m/E_1,D_m/E_2)=\exp(o(m))\ \text{as an upper bound}.            \tag{10}
$$
For any fixed $\delta>0$, at most $\lfloor 2\log2/\delta\rfloor$ different profiles can satisfy $E\le D_m e^{-\delta m}$ for all sufficiently large $m$. Indeed for each such profile choose one representative and set $K_i=D_m/E_i$. For any fixed number $t$ of representatives their least common multiple divides $D_m$ and is at least $\prod_i K_i/\prod_{i<j}\gcd(K_i,K_j)$. Equation (10) bounds its logarithm below by $t\delta m-o_t(m)$, which excludes $t>2\log2/\delta$.

For fixed $\eta>0$, at most **one** normalized mean profile can have both $v_2(U),v_2(V)\ge(1+\eta)m$. Otherwise the same nonzero $Z$ would have $v_2(Z)\ge(1+\eta)m$, while $D_m Z$ would be a nonzero integer of size at most $D_m\,2^{-m}m^{O_A(1)}=2^{m+o(m)}$. These are fixed-$m$ statements. A single exceptional profile for infinitely many $m$, or an additional common factor of the integral coordinates, remains possible.
