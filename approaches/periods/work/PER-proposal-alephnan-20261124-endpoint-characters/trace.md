# Residue tests in the full centered coefficient lattice

Let $A_0$ be the rational matrix of the matching equations in the original $y^i X^a$ coefficients, $\Lambda=\mathbb Z^{66(n+1)}\cap\ker A_0$, and $W(X)=P(0,X)$. On the fixed-prime sequence $p\ge5$, $n=p^k-1$, $M=\lfloor19n/12\rfloor$, the [local theorem](local.md) constructs $P_0\in\Lambda$ of $X$-degree at most three with $W_0(X)=D\equiv1\pmod p$. Its interior coefficients can be large. Write $L=(19/12)\log(3+\sqrt8)-\log4>1.4047$ and $h=0.7$. If $G$ has primitive quadratic minimal polynomial $B$, every matched form of height $H(P)\le e^{hn}$ satisfies $B\mid W$ for all sufficiently large $n$. Indeed, if $W(G)\ne0$, the nonzero integer resultant is bounded by $C_{B,65} H(P)|W(G)|\le C_{B,65} H(P)^2\exp(-Ln+o(n))<1$. Only the value matching is needed for this implication. Matching the derivative also gives $B^2\mid W$. [PR #50, conformal estimate](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md)

## Finite roots

For $t\in\mathbb F_{p^2}$ put $h_a(t)=(t^a+t^{pa})/2\in\mathbb F_p$, with $t^0=1$, and define
$$
 E_t(P)=\tfrac12\operatorname{Tr}_{\mathbb F_{p^2}/\mathbb F_p}(W(t))
       =\sum_{a=0}^{65}h_a(t)[X^a]W\pmod p.
$$
It is ordinary evaluation at $t$ when $t\in\mathbb F_p$. Every such character is surjective on $\Lambda$, since $E_t(P_0)=1$. No other endpoint congruence is imposed. There are $(p^2+p)/2$ Frobenius orbits to test.

Let $H_t$ be the least centered coefficient maximum of any $P\in\Lambda$ with $E_t(P)\ne0$. Writing $e_t$ for any integral lift of the coefficient row of $E_t$ and taking Euclidean distance in the original coefficient coordinates, define
$$
 \delta_t=\min_{c\in\{1,\dots,p-1\},\ z\in\mathbb Z^{66(n+1)}}
  \operatorname{dist}(ce_t/p+z,\operatorname{im}A_0^{\mathsf T}).
$$
Then [the bounds (1) and (4)](height.md) apply with $D=I$, $r=1$, $U=66(n+1)$, $m=\operatorname{rank}\Lambda$. In particular
$$
 (p\sqrt U\,\delta_t)^{-1}\le H_t\le
 (m\log2+2\log(4p))/(\pi\delta_t).
$$
This applies directly to every integral matched form in the prescribed degree box. The kernel of a rational matrix is primitive after intersection with the ambient integer lattice.

If for each $t$ there are unbounded selected indices with $H_t\le e^{hn}$, every hypothetical $B$ nonconstant modulo $p$ is excluded. Indeed $B\bmod p$ has a root $t$ in $\mathbb F_{p^2}$; Gauss's lemma gives $B\mid W$ integrally, whence $E_t(P)=0$ for all sufficiently large short forms. Each orbit can have its own indices and forms. An infinite set of fixed primes satisfying the criterion covers every $B$. Alternatively, with the [moving primes](local.md) $n/2<p\le n$, a uniform $\max_t H_t(n)\le e^{hn}$ for unbounded $n$ suffices, since eventually $p$ avoids the fixed leading coefficient of $B$.

## A single residue and the degree lost in reduction

If $W$ and primitive $B$ have $B^j\mid W$ in $\mathbb Q[X]$ and $W\bmod p\ne0$, then
$$
 \deg W-\deg(W\bmod p)\ \ge\ j\big(\deg B-\deg(B\bmod p)\big).
$$
Indeed Gauss's lemma gives the integral quotient, and degree losses add under products with nonzero reductions. This controls a quadratic reducing to a nonzero constant at the same prime used for its finite roots.

**Two contacts.** At $n=p^k-1$ the constant-endpoint lift has $X$-degree at most three. For every $S\in\mathbb Z[X]$ with degree at most 62, $P_0 S(X)$ matches both jets, by the product rule, and its raw endpoint is $D S(X)$. The raw endpoint image therefore contains all polynomials of degree at most 62 over $\mathbb F_p$. Take $S=X^{62}-1$ for $p\ne31$ and $S=X^{62}-X$ for $p=31$. This degree-62 residue is squarefree. For **every** matched lift of its residue, $\deg W-\deg(W\bmod p)\le3$. If a quadratic $B$ has nonconstant reduction, its square cannot divide the squarefree residue. If it reduces to a nonzero constant, $B^2\mid W$ would force a degree loss of at least four. Thus a sufficiently short lift of this **one raw residue**, on the full uncut original lattice, at unbounded selected indices would exclude exact degree two. The actual lift may have a repeated linear factor whose degree is lost at $p$. To certify a genuinely squarefree endpoint in characteristic zero, impose the three exact equations $[X^{63}]W=[X^{64}]W=[X^{65}]W=0$. The same $P_0S$ proves attainability there, and every lift in that restricted kernel retains degree 62 under reduction. Alternatively, for scalar tests on the uncut lattice, combine the finite-root characters above with $[X^{62}]W\bmod p$ (surjective by $P_0X^{62}$). A unit of this latter character forces loss at most three and excludes the case of quadratic $B$ reducing to a constant.

**One contact at one fixed prime.** Drop the derivative rows and take $p=5$, $n=\ell=(5^k-1)/2$, $M=\lfloor 19n/12\rfloor$ and $d=5^{2k}=(2n+1)^2$. Again $df$ is $5$-integral through order $M$ and has first nonzero reduction $\alpha u^\ell$, by the same first-pole calculation as in the local theorem. The $r$-th pivot on the value row is $(i,a)=(r,0)$ if $r<\ell$ and $(r-\ell,1)$ otherwise. Here $M<2\ell$ and $i<n$. The pivot diagonal is $1$ or $\alpha$. After multiplying the columns by $y$ and clearing unit denominators, we get a value-matched $P_0$ of $X$-degree at most one with exact endpoint $D\equiv1\pmod5$. Its multiples prove that **all** residue polynomials of degree at most 64 occur in the uncut one-contact lattice with $X$-degree at most 65. Prescribe
$$
 S=X^{64}-2\quad\text{in }\mathbb F_5[X].
$$
It has no root in $\mathbb F_{25}$: for $x\ne0$ the cube of $x^{64}$ is $1$, whereas $2^3=3\pmod5$. Every lift loses at most one degree in reduction. Therefore no primitive quadratic divides any such endpoint. A nonconstant reduction would possess a root in $\mathbb F_{25}$, and a constant reduction would cause a loss of at least two degrees. The initial norm argument for a *single* matched value gives $B\mid W$ under the quadratic hypothesis, already enough for a contradiction. This reduces that degree question to short lifts of one prescribed residue at one fixed prime in a larger one-contact lattice. The universal exclusion does not require the endpoint to be squarefree or the form to satisfy the derivative equations.

## Transference for a prescribed residue

Both constructions have supplied a nonzero attainable residue $S$ on the raw endpoint. Let $E$ be the $66$-coordinate raw endpoint map and let $K=E(\Lambda)\bmod p$. The image $K$ can be proper. Put
$$
 \Gamma=\{P\in\Lambda: EP=0\bmod p\},\qquad
 \Lambda_S=\{P\in\Lambda: EP\in\mathbb F_p S\bmod p\}.
$$
Their quotient has order $p$. Identify $S$ with its coefficient vector. The relative dual gap for this pair can be written in the original coefficient coordinates as
$$
 \delta_S=\min_{c\in\mathbb F_p^{66}:\,c\cdot S\ne0}\,
 \min_{z\in\mathbb Z^{66(n+1)}}
 \operatorname{dist}(E^{\mathsf T}c/p+z,\operatorname{im}A_0^{\mathsf T}).
$$
Indeed every linear functional on $K$ extends to $\mathbb F_p^{66}$; quotient duality and saturation of the integer kernel in its ambient lattice give that these projected cosets, without a uniqueness assertion on $c$, are exactly $\Gamma^*\setminus\Lambda_S^*$. If $H_S$ is the minimum actual coefficient maximum among forms with $EP=S\bmod p$, the minimizing character pairs nonintegrally with every lift of this fixed $S$. The same proof as for (4) gives
$$
 \frac{1}{p\sqrt{66(n+1)}\,\delta_S}\le H_S\le
 \frac{m\log2+2\log(4p)}{\pi\delta_S}.
$$
Hence a lower bound $\delta_S\ge e^{-(h-\epsilon)n}$ at unbounded selected $n$, for any fixed $\epsilon>0$, suffices in the respective lattice. This tests the actual shortest lift of the indicated residue to polynomial factors and does not require equidistribution of every residue.

## The dual character that a quadratic value would produce

Suppose $G$ is quadratic with minimal polynomial $B$; take an integer $T>0$ and integers $u_a,v_a$ such that $TG^a=u_a+v_aG$ for $0\le a\le65$. Fix $p\nmid T$ and a root $t$ of $B\bmod p$ in $\mathbb F_{p^2}$. By Gauss's lemma, $B$ divides $TX^a-u_a-v_aX$ in $\mathbb Z[X]$ whenever that polynomial is nonzero. Evaluation at $t$, followed by half the trace, gives $Th_a(t)=u_a+v_a h_1(t)\bmod p$.

Put $Q=\exp(Ln/2)$. Consecutive continued-fraction convergents $(b_0/q_0,b_1/q_1)$ bracketing $Q$ in denominator have $q_i\asymp Q$ and $|q_i G-b_i|\ll Q^{-1}$, by bounded partial quotients of a quadratic irrational. The two pairs $(q_i,b_i)$ form a unimodular basis. A linear combination with coefficients in $\{0,\ldots,p-1\}$ therefore gives $(q,b)\equiv(1,h_1(t))\pmod p$, $|q|\ll pQ$ and $|qG-b|\ll p/Q$. The endpoint vector with entries $(qu_a+bv_a)/p$ and all interior entries zero represents the nontrivial dual residue $Te_t/p$. Its distance to $(Tq/p)$ times the real endpoint vector with entries $G^a$ is $O(1/Q)$. The projection of that endpoint vector to the real matched space has norm $\le\exp(-Ln+o(n))$ by [the uniform conformal estimate](height.md). Thus
$$
 \delta_t\le\exp(-Ln/2+o(n)).
$$
The constants are uniform in the roots and also suffice for moving primes $p=O(n)$ with $p\nmid T$. This yields an explicit candidate obstruction on the full raw lattice at exponent $L/2>0.70236$, conditional on the quadratic hypothesis. A large enough unconditional lower bound for these character distances at the actual $G$ remains open.
