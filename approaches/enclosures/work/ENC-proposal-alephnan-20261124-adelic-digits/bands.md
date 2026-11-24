# Which fixed formulas survive the odd-denominator test?

For $b=4096$, a fixed $v\in\mathbb Q^{24}\setminus\{0\}$ and $N\ge1$, put

$$B_v(k)=\sum_{j=1}^{24}\frac{v_j}{(24k+j)^2},\qquad
R_N(v)=\sum_{k=0}^{N-1}b^{-k-1}B_v(k)=a_N/q_N,\qquad X(v)=\lim_N R_N(v).$$

Take $q_N>0$ and $\gcd(a_N,q_N)=1$, and write $d_N=q_N/2^{v_2(q_N)}$. The reduced denominator of zero is one. All logarithms are natural. Write $a,b_0,c,d$ for the coefficients in positions $8,12,16,24$ in the following table, using $b_0$ to distinguish the coordinate from the base. Define $\mathcal E$ by setting all twenty other coordinates to zero and taking the union of the following rational subspaces.

| Subspace | Coordinates $(a,b_0,c,d)$ |
| --- | --- |
| Plane | $(0,t,0,u)$ |
| Plane | $(4t,-9t,0,u)$ |
| Plane | $(0,-36t,t,u)$ |
| Line | $(64t,0,0,-9t)$ |
| Line | $(0,0,4t,-9t)$ |

Here $t,u\in\mathbb Q$. The table is a **necessary** list for escaping the lower bound. Membership does not imply a favorable denominator or $X(v)=G$.

**Theorem 1.** For every such $v$,
$$
\liminf_{N\to\infty}\frac{\log d_N}{N}\ge2.
$$
Equality holds as a limit when only $v_{24}$ is nonzero. If $v\notin\mathcal E$, the lower bound improves to $104/25$. Consequently every fixed finite denominator-prime set $S$ has
$$
\liminf_N\frac1N\log\left(q_N^2|X(v)-R_N|\prod_{p\in S}|q_N|_p\right)
\ge \frac{208}{25}-\log 4096>0
\quad(v\notin\mathcal E).
$$

### Prime bands

For $r\in(\mathbb Z/24)^\times$ with representative in $[1,24]$ let $\chi_r=1$ for $r\equiv1,7\pmod8$ and $-1$ otherwise. Set $j_h=1+((hr-1)\bmod24)$. Use the rational linear forms
$$F_{r,H}(v)=\sum_{h=1}^H v_{j_h}\frac{\chi_r^h}{h^2}\,2^{(j_h-24-h)/2}.$$
For fixed $H\ge1$ and sufficiently large $N$, every prime $p\equiv r\pmod{24}$ in $(24N/(H+1),24N/H]$ is bigger than $H$, $\sqrt{24N}$ and every prime in the fixed coefficient denominators. Only the summands with underlying index $hp$ can contribute to $p^2R_N$ modulo $p$. Their block weight is
$$2^{-12\lceil hp/24\rceil}=
2^{(j_h-24-h)/2}\left(2^{-(p-1)/2}\right)^h.$$
Euler's criterion gives $2^{-(p-1)/2}\equiv\chi_r\pmod p$. Thus $p^2R_N\equiv F_{r,H}(v)\pmod p$. If the rational form is nonzero, only finitely many primes can divide its numerator. Every sufficiently large prime in that fixed band therefore contributes $2\log p$ to $\log d_N$. The prime number theorem in the eight fixed classes shows that for every fixed $K$,
$$
\liminf_N N^{-1}\log d_N \ge C_K(v):=\sum_{r}\sum_{h=1}^K\frac{6}{h(h+1)}\,\mathbf1_{F_{r,h}(v)\ne0}. \tag{1}
$$

This generalizes the prefix test in [PR #18, §2](../ENC-proposal-alephnan-20261123-ridout-bbp/denominators.md). For any nonzero unit coordinate its [three-band proof, §3](../ENC-proposal-alephnan-20261123-ridout-bbp/variants.md) already gives $9/2>104/25$. The input to its singleton argument is precisely the support of $v$ and applies to every rational vector with such a coordinate. The fixed-modulus PNT follows, for example, from Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2 at modulus 24. [Primary source](https://arxiv.org/abs/1802.00085)

### Finite certificate for the rational-vector quantifier

Here the coefficients can have **arbitrary height**. The [replay](replay.py) proves the required lower bounds on (1) with integer lower weights $\lfloor 10^{12}6/(h(h+1))\rfloor$, using threshold $(104/25)10^{12}$. It never asserts a zero from one modular computation.

1. Enumerate the $2^{16}-1$ possible nonempty nonunit supports. For each $r$, a prefix can switch from zero only on an active jump, and a nonzero jump cannot join two zero prefixes. Lower-bound the cost by keeping the minimum cumulative weight conditional on the prefix being zero or nonzero. An inactive step preserves both states. An active step maps $(z,n)$ to $(n,\min(z,n))$. Charge the current weight to the nonzero state. Initialize $(0,+\infty)$, with $100\cdot10^{12}$ as a safe finite substitute since the total weight over all classes is below $48\cdot10^{12}$. Minimize over the two final states and sum over $r$. Cutoffs 24 and 96 leave 83 and 56 supports, respectively.
2. For each surviving support take $K=160$. Group the nonzero rational row vectors $F_{r,h}$ by proportionality and add their weights. Split on one grouped linear form at a time. In the zero branch append its equation to the preceding homogeneous system, reduce all remaining rows and accumulated inequations by rational elimination, and regroup proportional rows. An inequation reducing to zero kills the branch. In the nonzero branch charge the weight and keep the form among the inequations. Required nonzero support coordinates are initial inequations. Stop a branch at threshold. An exhausted subthreshold branch is contained in its equation kernel. These rules cover every rational vector of the chosen support, including intersections of dependent hyperplanes. Repeating with threshold $2\cdot10^{12}$ certifies the bound $2$ except on the single 24th coordinate.
3. At the higher threshold the remaining supports lie in $\{8,12,16,24\}$ and none uses both $8$ and $16$. Outside the three planes, every remaining kernel is one-dimensional, giving 38 primitive rational lines. On each, evaluate the same forms modulo the prime $1{,}000{,}003$ and charge a band only on a nonzero modular residue. Its denominator is invertible for every $h\le13{,}000$. At $K=240,1000,13000$ there remain 12, 4 and 2 lines, the two shown in the table. The [exact output](certificate.txt) also records direct checks against reduced fractions.

On the single 24th coordinate $F_{r,h}$ vanishes identically for $h<24$. For $h\ge24$ its contributing indices are the multiples of 24, all with the sign of $v_{24}$. Hence (1), then $K\to\infty$, gives $8\sum_{h\ge24}6/(h(h+1))=2$. Conversely $24k+24=24(k+1)$, so up to a fixed constant the odd denominator divides $\operatorname{lcm}(1,\ldots,N)^2$. Its logarithm is $2N+o(N)$ by the PNT. This proves sharpness of the uniform lower bound.

### Real error and denominator weights

The rational function $B_v(k)$ has a distinct double pole for each nonzero coordinate. Some first moment $M_t=\sum_j j^t v_j$ is nonzero ($t\le23$ by the Vandermonde determinant). Its expansion at infinity gives
$$
X(v)-R_N\sim
\frac{(-1)^t(t+1)M_t}{24^{t+2}(4096-1)}\,4096^{-N}N^{-t-2}.
$$
The shifted geometric series is dominated after multiplication by $N^{t+2}4096^N$. This also shows that the errors and sufficiently late increments have a fixed nonzero sign. Each fixed odd $p$ satisfies $v_p(q_N)\le 2\lfloor\log_p(24N)\rfloor+O_v(1)$. Even if $2\in S$, the weighted factor $q_N^2\prod_{p\in S}|q_N|_p$ is at least $d_N^2/N^{O_S(1)}$ up to a fixed positive factor. Apply (1) and the real error asymptotic. The strict sign uses $6\log2<104/25$, for example $e^{52/75}>2$ by the first seven terms of its exponential series.
