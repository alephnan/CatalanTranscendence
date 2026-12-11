# Prescribing the complete finite-field pencil at a quadratic number

**Proved here.** Let $\xi,\xi'$ be the two distinct roots of any fixed irreducible real quadratic over $\mathbb Q$. Let $p$ run through sufficiently large primes, $N=4p$, $m=211p$ and $d=m/N$. For every $p$ prescribe *any* degree-$m$ polynomial $T_p\in\mathbb F_p[Y]$ with nonzero constant. For any rates
$$
 0<t<s,\qquad s+t<d\rho,\qquad \rho=265.483,
$$
there exist primitive positive-leading $R_N\in\mathbb Z[p^2X]$ of degree $m$ satisfying
$$
 \begin{aligned}
 R_N(Y/p^2)&\equiv T_p(Y)\pmod p,\\
 N^{-2}\log|R_N(\xi)|&\longrightarrow-t,\qquad
 N^{-2}\log|R_N(\xi')|\longrightarrow s,\\
 \sup_{|z-\xi|\le e^{-\rho N}}|R_N(z)|&\le e^{(-t+o(1))N^2},
 \qquad N^{-2}\log\|R_N\|_1\longrightarrow s .
 \end{aligned} \tag{1}
$$
The sign of the leading coefficient is included in the construction. The polynomial $T_p$ may in particular be the *entire* reduction of the G239 determinant, including its scalar, all exponents and all three seed polynomials. The earlier v7 comparison at a quadratic number supplied local restrictions on coefficients and root valuations. Here every coefficient in the moving-prime reduction is prescribed, and the signed growth and decay can be chosen separately. [Prior quadratic control, theorem and (8)](https://github.com/alephnan/CatalanTranscendence/blob/911a02b79f7af729b75ed60541571262508b1b17/approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/quadratic-control.md)

## Proof

Set $k=(s+t)/(2d)$, $u=(s-t)/2>0$ and $T=e^{kN}$. Take consecutive regular continued-fraction convergents $h_i/q_i$, $i=0,1$, to $p^2\xi$, beginning at the first $q_0\ge T$. Write $U=q_0Y-h_0 Z$ and $V=q_1Y-h_1 Z$. Their coefficient matrix $B$ has determinant $\pm1$.

Here are uniform bounds despite the varying argument $p^2\xi$. There is a constant $c>0$ with $|v\xi-w|\ge c/v$ for all integers $v\ge1,w$. In fact $|v^2 A(w/v)|\ge1$ for the primitive minimal polynomial $A$, and its linear factor at $\xi'$ is bounded after restricting $|w/v-\xi|\le1$. Distances outside that interval satisfy the estimate as well after reducing $c$. Hence $|q p^2\xi-h|\ge c/(p^2 q)$. Consecutive convergents obey $|q_j p^2\xi-h_j|<1/q_{j+1}$ by the continued-fraction recurrence and their determinant is $\pm1$. In particular $q_{j+1}\le p^2q_j/c$. Applying this at the two steps through $T$ shows
$$
 T\le q_i\le O_\xi(p^4T),\qquad
 |q_i p^2\xi-h_i|=e^{-kN+O_\xi(\log N)}.
$$
At the conjugate the absolute values $|q_i p^2\xi'-h_i|$ are $e^{kN+O_\xi(\log N)}$ since $\xi'-\xi$ is fixed and nonzero. On $|z-\xi|\le e^{-\rho N}$ both linear forms at $(p^2z,1)$ have modulus at most $e^{-kN+O_\xi(\log N)}$ because $\rho>2k$.

Homogenize $T_p$ to a binary form of degree $m$ and compose it with $B^{-1}$ over $\mathbb F_p$. Lift the coefficients to $0,\ldots,p-1$. Choose a nonzero lifted coefficient $a$. At a different position replace the coefficient $b$ by $b+pj$ with $0\le j<a$ so it is $1$ modulo $a$ (when $a=1$, leave it alone). These two coefficients are coprime, and every lift is at most $p^2$. At a third position add $p\lceil e^{uN^2}\rceil$. Let the resulting homogeneous form be $H(U,V)$ and set
$$
 R_N(X)=H(q_0p^2X-h_0,\ q_1p^2X-h_1).
$$
Substitution by $B$ is invertible over $\mathbb Z$ and preserves content of binary forms. Replacing $Y$ by $p^2X$ in the dehomogenization can add only $p$ to the prime support of the content, and $R_N(0)\equiv T_p(0)\ne0$. Thus $R_N$ is primitive. Its degree is $m$ since its leading coefficient in the $Y$ chart reduces to the nonzero top coefficient of $T_p$. The leading coefficient in $X$ is positive because $q_0,q_1>0$ and all lifted coefficients are nonnegative. Substitution back by $B$ gives the prescribed reduction exactly.

At $\xi$, the distinguished monomial has logarithmic size $(u-dk)N^2+O_\xi(N\log N)$. The sum of the absolute values of all other monomials is at most $\exp[-dkN^2+O_\xi(N\log N)]$. This proves the limit $-t$, including nonvanishing. At $\xi'$ the same comparison gives $u+dk=s$. The disk bound follows by summing absolute values there. The lengths of the two linear polynomials are $e^{kN+O_\xi(\log N)}$, giving the upper length exponent $s$. Evaluation at $\xi'$ gives the matching lower exponent, since $\max(1,|\xi'|)^m=e^{O_\xi(N)}$.

## The G239 budget

For example take $s=6500$, $t=58.600232$ and $\Lambda_*=6461.151038$. Then $s+t<d\rho=14004.22825$ and $t+\Lambda_*=6519.75127$. One can match the paper's factorial normalization, its raw disk bound, and any specified scalar in the local identity. Put $n=232p$ and choose
$$
 B_N=p^{2n}2^{j_N},\qquad
 j_N=\left\lfloor(\Lambda_*N^2-2n\log p)/\log2\right\rfloor .
$$
This is a positive integer for all sufficiently large $p$. In (1) prescribe $2^{j_N}T_p$ and put $\widetilde\Delta_N=R_N/B_N$. Then $p^{2n}\widetilde\Delta_N(Y/p^2)\equiv T_p(Y)$, the raw disk decay rate is at least $D$, and its center has limiting decay rate exactly $D$. The clearing $B_N$ has exponent $\Lambda_*$ and $m!B_N\widetilde\Delta_N=m!R_N$ has primitive part $R_N$. At the second conjugate the normalized growth exponent is $6500$, exceeding the actual center decay $58.600232$. These are comparison polynomials. Their construction prescribes the determinant polynomial modulo the index prime. The Catalan moment entries and their valuations at other primes supply additional information about the actual family.

## Exact challenge

At the actual witness $p=1429$, $N=5716$, the replay uses $\xi=\sqrt2$ and $T=2^{8N}$. It transports each of the three complete degree-211 seed lists through the inverse matrix, preserves two coprime coefficients, adds $p2^{4\cdot211N}$ to a third and verifies all 636 coefficients after transporting back. Multiplying the three primitive lifts with exponents $1,714,714$ realizes (3) of the [determinant proof](proof.md) up to the allowed unit. The represented degree is $301519$. Exact convergence, gcd and integer comparisons give $|R_N|\le 2^{-3mN}$ throughout $|z-\sqrt2|\le2^{-18N}$ and $|R_N(-\sqrt2)|\ge2^{12mN}$. This cheaper choice of parameters exercises the proof at a finite size. The asymptotic rates $6500$ and $58.600232$ above follow from the theorem. [Replay](replay.py) · [Pinned seed data](seeds.json)
