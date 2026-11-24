# Many distinct endpoint factors with one auxiliary coordinate

Suppose the real Catalan constant $G$ is algebraic of degree $d$, with primitive minimal polynomial $A$. The three-coordinate construction in the [contact theorem](contact.md) can force a growing number of **distinct irreducible factors** of the endpoint $W$. Keeping total degree at most $s$ in $(X,Z,K)$, the number obtained below is of order $s/(\log s)^3$ at all sufficiently large indices and $s/(\log s)^2$ on the common Davenport–Schmidt subsequence, for fixed $d$. The auxiliary germ can depend on the degree profile $s$. A second construction at the end uses a single fixed germ for all profiles and realizes infinitely many positive-density slopes.

## The finite list of slopes

Let $q_1,\ldots,q_R$ be distinct positive primes congruent to 1 modulo 4. Choose a power of two $M\ge\sqrt{\max q_i}$, and write $D_i=q_i/M^2$, $Q=64M$, $c=-1/32$. With $a=u(1-u)/64$, put
$$
 k(u)=\sum_{i=1}^R 2^{i-1}\frac{\arctan(\sqrt{D_i}\,a)}{\sqrt{D_i}} .
$$
Each summand has rational Taylor series, zero at both centers, and derivative with respect to $a$ equal to $(1+D_i a^2)^{-1}$. For every sign vector $\sigma\in\{-1,1\}^R$ put $c_\sigma=c\sum_i 2^{i-1}\sigma_i$. These $2^R$ rationals are distinct and nonzero, since the signed sum runs over the odd integers from $-(2^R-1)$ to $2^R-1$ without repetitions.

Use the following explicit rates, with $N_s=\binom{s+3}{3}$, $H_s=\sum_{i=1}^s1/i$, $E_D=2^{41}(D+1)(1+\log(D+1))$:
$$
 B_s(Q)=32(\log Q+4H_s)+8\log2,\quad
 b_s=\frac{B_s(Q)}{N_s-8},\quad h=2b_s,\quad V_s=2H_s+\log(3Q).
$$
The threshold $b_s$ comes from counting input and output boxes. The [contact theorem](contact.md) applies with
$$
 \tau=\frac{1}{4(U V_s+\log20)},\qquad
 U=d(1+E_{ds})\quad\hbox{or}\quad U=d(1+4ds)
$$
respectively at all large indices or on its unbounded common subsequence, for each sufficiently large fixed $s$. In either case $Uh<1/4$ is required in that argument.

Indeed $D_i\le1$. On $|u|\le3/2$ one has $|a|\le(3/2)(5/2)/64$, and on the endpoint circle $|v|=1/3$ one has $|y|\le3/4$ and $|a|\le(7/4)(3/4)/64$. The same Cauchy radii work. Each Taylor term in $a$ uses a single odd denominator $2j+1$, together with the fixed-scale denominator of $(-q_i)^j a^{2j+1}/M^{2j}$. At either center this scale contribution divides $Q^w$ through Taylor order $w$: the consumed orders of all factors add, and the power series for $y(v)$ is integral. Thus replacing 64 by $Q$ in both integer row clearings of the contact theorem suffices. The finite sum and its binary weights affect constants independent of $n$ at fixed profile. The counting and the small-value arguments in that theorem now apply verbatim. For functional nonvanishing, the differential in $u$ of each summand has a simple pole with nonzero residue above $a=i/\sqrt{D_i}$. This is a regular value of the quadratic map $u\mapsto a$, with preimages away from the singularities of the other two coordinates. Different summands have disjoint pole sets. A small loop translates $k$ by a nonzero constant while fixing the other two germs, giving the same algebraic independence as in the original monodromy proof.

For all sufficiently large primes let $\chi=(-1\mid p)$ and $\sigma_i=(-q_i\mid p)$, using Legendre symbols. Each joint class $(\chi,\sigma)$ has prime density $\delta=2^{-R-1}$ and the corresponding Chebyshev sum through $x$ is $(\delta+o(1))x$. Indeed $(q_i\mid p)=(p\mid q_i)$ and half the nonzero classes modulo $q_i$ give each sign. Specify $p\bmod4$ and these classes independently by the Chinese remainder theorem, then apply the [prime number theorem for fixed arithmetic progressions used in the return proof](return.md). The modulus is fixed before $n$ tends to infinity. No uniform theorem in growing moduli is assumed.

In the weighted reduction (R2) of that proof, replace the last addition $cw$ by $c_\sigma w$. In the first positive weight the only Taylor term supplying a denominator divisible by $p$ is the term of degree $p$ in $a$, since $a$ has order one in $v$. Its coefficient after multiplication by $p$ is $(-D_i)^{(p-1)/2}a'(0)^p\equiv c\sigma_i$, with $a'(0)$ taken in $v$. The Frobenius power has no other terms at exponents $p,\ldots,2p-1$. Higher weights vanish since the truncation is below $p^2$ and the denominator has at most one factor of $p$. All other coordinates in (R2) are unchanged.

## Factor count and multiplicity

For each joint class write $c_0=c_\sigma$ and let
$$
 S_{\chi,c_0}(Y,w)=(\alpha+2Yw+\chi w^2,\ Y+\chi w,\ c_0w),
 \qquad \alpha=G .
$$
If $\delta\tau/(2s)>h$, every endpoint in the height and contact class on the selected indices is divisible over $\mathbb Q$ by **every**
$$
                  A(X-2ZK/c_0+\chi K^2/c_0^2).
$$
To see this, use (R1) through $\lfloor\tau n\rfloor$ and (R2) at residual Taylor order zero. For primes of this class with $2sp<\lfloor\tau n\rfloor$, the whole polynomial $W(S_{\chi,c_0})$ vanishes modulo $p$; its $w$-degree is at most $2s$. A fixed denominator makes its coefficients algebraic integers and every conjugate has size at most $O_{s,\alpha,R}(e^{hn})$. The logarithm of the prime product is $(\delta\tau/(2s)+o(1))n$, forcing every coefficient to vanish by the norm. The parameters recover $w=K/c_0$ and $Y=Z-\chi K/c_0$. The graph equation divides $W$ over $\mathbb Q(\alpha)$, and multiplication over the conjugates gives the displayed factor. These factors are irreducible triangular transforms of $A$, each of total degree $2d$ and $X$-degree $d$. The $ZK$ and $K^2$ coefficients in their $X^{d-1}$ terms distinguish every pair. Taking their primitive associates gives integer divisibility for integral $W$.

The residual Taylor rows also give a simultaneous multiplicity estimate. Choose any
$$
 0<t<\frac{\delta\tau/(2s)-h}{V_s+\delta(1+1/(2s))}.
$$
Then every displayed factor has multiplicity at least $\max(1,\lceil(1-\delta)t/h\rceil)$ at the endpoint. Indeed the same prime interval $tn<p<(\tau-t)n/(2s)$ proves contact of order $\lfloor tn\rfloor$ on this returned graph by (R3): its logarithmic prime mass exceeds $h+V_st$. For a second return with joint class $(\chi',c')$, the coefficient linear in its return parameter, in the normal equation $X-\alpha-2ZK/c_0+\chi K^2/c_0^2$ on the original graph, is
$$
                 2(1-c'/c_0)Y+2(\chi-\chi')w .
$$
It is nonzero for every other class. If the exact graph multiplicity is $b\ge1$, divide $W$ by the $b$th power of its monic graph equation to obtain $L$ with $L(S_{\chi,c_0})\ne0$. At all sufficiently large primes of the other classes with $bp<\lfloor tn\rfloor$, the return at weight $b$ gives this same $L(S_{\chi,c_0})$ times the $b$th power of the indicated linear polynomial, zero modulo $p$. The linear polynomial has a unit leading coefficient in one of the variables, so it cancels even over $\mathcal O_{\mathbb Q(\alpha)}/p$. Monic division in $X$ at fixed degree bounds all conjugate coefficients of $L(S_{\chi,c_0})$ by $O_{s,\alpha,R}(e^{hn})$ after a fixed clearing. Combining the other classes gives prime mass $(1-\delta)t/b$ in exponential rate. This must be at most $h$. This argument uses all transverse classes together.

These horizon and norm estimates have a sharp total count up to constant factors. Put $L_0=\tau/(2sh)$. For any partition into distinct joint classes of densities $\delta_i$, this first return certifies a factor when $\delta_iL_0>1$. On each such class, the displayed choice of $t$ and $V_s>1$ bound the multiplicity guaranteed by the two estimates above by
$$
  1+(\delta_iL_0-1)/V_s\le\delta_iL_0.
$$
The sum of their guaranteed multiplicities is therefore at most $L_0$, even after combining every transverse class in the second step. This is a bound on what the stated estimates certify. It imposes no upper bound on the actual multiplicities in a given endpoint.

Take the $q_i$ to be the first $R$ primes in $1\bmod4$ and the smallest allowed $M$. The prime number theorem in this fixed progression gives $q_R=O(R\log(2R))$. For $R=O(\log s)$, $\log Q=O(1+\log\log s)$. Thus $h\sim1536\log(s)/s^3$ and $V_s\sim2\log s$. Choose $2^R$ to be the largest power of two at most $c_d s/(\log s)^3$ in the all-index case, or $c_d s/(\log s)^2$ on the common subsequence, with a sufficiently small positive constant $c_d$. The corresponding rate for $\tau$ gives $2^{R+1}<\tau/(2s h)$, hence the promised number of distinct factors. At fixed $d$ their total degree grows more slowly than $s$. The counting rates and comparison of the two contact conditions are examined in [the two-center construction](two-centers.md).

## An auxiliary germ fixed across all degree profiles

Set $b_m=v_2(\lfloor m/4\rfloor+1)$ and take, with the same $a=u(1-u)/64$,
$$
           k(u)=\log(1+2a)+\sum_{m\ge1}b_m a^m/m .
$$
The integer coefficients $b_m=O(1+\log m)$ give convergence of the second series on $|a|<1$. The first logarithm has nonzero monodromy at a simple preimage of $a=-1/2$, where the second series is holomorphic. Such a preimage has $u=(1\pm\sqrt{129})/2$, away from the singularities of the first two coordinates; choose continuation avoiding those singularities. This proves functional independence. All original row clearings and Cauchy radii work with $Q=64$. For large odd primes the last return slope is $c(2+b_p)$ by the same weight computation. For each $r\ge0$ and either $\chi$, the condition $b_p=r$ picks one odd residue class modulo $2^{r+3}$ after $p\bmod4$ is fixed. Its prime density is $2^{-r-2}$. Thus one fixed rational Taylor series realizes infinitely many distinct nonzero rational return slopes, each in both arctangent classes. For any fixed finite set of these joint classes, all sufficiently large profiles meet the first-factor condition for each of them. In fact the number it certifies on this one germ grows at least on the order of $\log s$. Neither the finite construction nor this fixed-germ result assumes the actual transcendence or algebraicity of $G$ when constructing the auxiliary germ; the graph divisibility conclusions assume its algebraicity.

The [exact replay](slope_check.py) checks the first return directly from rational derivatives in eight joint classes. It also checks transversality, the fixed-germ prime classes, and two examples at $d=2$, $s=2^{96}$. The all-index profile with $R=18$ certifies 524,288 distinct factors. On the common subsequence the profile with $R=60$ certifies $2^{61}$ distinct factors. [Replay output](slope-output.txt)
