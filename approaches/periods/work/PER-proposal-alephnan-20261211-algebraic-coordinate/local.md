# Local bounds for a recovered parameter

Suppose there is at least one transcendental row. By [recovery (P3)](parameter.md#differential-fields) $\theta=c x^r+\cdots$ and $Y=Y_0(\theta)$ are meromorphic under every local template, with $c\in K^\times$. Throughout this note use **usual** local absolute values. Suppress the embedding on coefficients, write $\phi=\phi_\lambda$, $Z=\theta\circ\phi$, and let
$$
                       C_\lambda=|[\xi^r]Z|=|c\phi'(0)^r|.
$$
In fact $Z$ is holomorphic on every open disk. At a pole, adjoining $v=\sqrt{1-16Z}$ would give $H=Y/v$ as a formal Puiseux series at $s=1/v=0$, by ramified inversion. This contradicts (P1). We use [Newton–Puiseux in characteristic zero](https://arxiv.org/pdf/math/9810142v3#page=1) over the algebraically closed local fields. For precision, (P3) gives the twisted equation over the field of meromorphic functions by identity at the origin, with $d/dz=(1/Z')d/d\xi$. At a proposed pole $b$ that field embeds by Laurent expansion in $\xi-b$ on a smaller closed disk containing $b$ in its interior. The embedding extends to the algebraic square root by formal Puiseux series. A parameter $s$ of positive rational order becomes a power of a local coordinate times a unit. Extracting a root of the unit and inverting the resulting series with nonzero first derivative expresses the entire expansion in fractional powers of $s$. Derivations transform by the chain rule, so division by $v$ would solve (P1) over the local Puiseux field. This requires only formal inversion, including at residue characteristic two.

## Infinite places

At an embedding $\sigma$ the conjugate solution is
$$
           v(H+\delta E),\qquad \delta=\sigma(g)-g,\quad t=16Z.
$$
Only the distinguished embedding has $\delta=0$, since $K=\mathbb Q(g)$ and an embedding is determined by its value on $g$. A nonreal embedding cannot take this generator to the given real value. Use the signed sphere and basis $S$ in [the signed equation](parameter.md#the-signed-equation). Every based loop off the cusps has
$$
       S\mapsto M S,\qquad H\mapsto H+4i\kappa bS
$$
for $M\in\mathrm{SL}_2(\mathbb Z)$ and an integral row $b$. For the generators at $v=1,0$ the row is zero and the matrices are $M_0,M_1^2$. For $v=-1$ cross by a half-turn about zero. This sends $t$ once around one, with $C$ unchanged, and gives $H=2\kappa C-h(-v)$ near the endpoint. Therefore
$$
       M_-=P M_0 P^{-1},\qquad P=M_1^{\pm1},\qquad
       b_-=-\tfrac12(0,1)(M_--I)=(-1,\pm2).
$$
This proves the assertion by products and inverses. In particular at $v=-1$ on **any** path the coefficient of the logarithmic $C$ is
$$
                    2\kappa(1-2m)+i\delta n,\qquad m,n\in\mathbb Z .
$$
It cannot vanish by algebraicity of $\delta$ and [Lindemann's theorem](https://encyclopediaofmath.org/wiki/Lindemann_theorem) for $\pi$.

Remove the discrete preimages of the cusps from the template disk and continue $v$ from the positive branch near zero. Any return to the opposite branch would lead to $v=-1$ at the starting cusp, contradicting meromorphy of the recovered solution. Thus $v$ is single-valued, extends across the exceptional points by $v^2=1-t$ and omits $-1$. In particular $H+\delta E$ is meromorphic too. These continuation arguments can start at an ordinary point arbitrarily near the center, joining it to the real reference in the image by a short path. Ramification at the center or an arriving cusp never removes a nonzero logarithm.

If $\delta\ne0$, every loop in the punctured template disk fixes $E$ separately. Indeed it fixes $H+\delta E$, so $4i\kappa b+\delta(1,0)(M-I)=0$. The two terms vanish separately by transcendence of $\kappa$. Then $\tau=iC/E$ changes by even integer translations and $q=\exp(\pi i\tau)$ is single-valued. It maps to the unit disk by the [Legendre covering](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=44) and extends across the discrete punctures by boundedness. At the center $q=t/16+O(t^2)$ by [DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10). Schwarz's lemma with multiplicity $r$ gives $C_\lambda\le1$.

### The distinguished real place

Here $\delta=0$. All three matrices have upper-right entry divisible by four, lower-right entry one modulo four, and reduce to the identity modulo two. Consequently for a closed loop of winding $n$ around $v=-1$,
$$
                b_1\equiv n\bmod2,\qquad b_2\equiv2n\bmod4.           \tag{L1}
$$
Indeed these quantities add under row transport and agree on the three generators. Thus
$$
                        S_0=\log((1+v)/2),\qquad S_0(0)=0
$$
is holomorphic and omits $\pm2\pi i$ and $-\log2\pm2\pi i$. To check the first pair, an arrival there means $v=1$ with odd winding relative to the positive reference. Close the arriving path by the reverse reference, making small detours at the endpoints, which do not change that winding. The transported $H$ has a nonzero $C$ term by $b_2\equiv2\bmod4$. This is logarithmic at $v=1$. The second pair means $v=0$ with odd winding and the $E$ term is logarithmic there by $b_1\equiv1\bmod2$. Either contradicts meromorphy.

Set $X=(S_0+2\pi i)/(4\pi i)$. Then $X$ omits $0,1,i\alpha$ with $\alpha=\log2/(4\pi)$ and $X(0)=1/2$. Lift by $\tau(X)$ starting at $i$, and let $h=(\tau-i)/(\tau+i)$. This disk map fixes zero and omits the value $\eta$ corresponding to the direct branch at $i\alpha$ from $1/2$. Abel's identity and the logarithm at zero give $|\tau'(1/2)|=4/(\pi F(1/2)^2)$. Thus
$$
         |[\xi^r]h|=\frac{C_\lambda}{\pi D_0},
                    \qquad D_0=\pi F(1/2)^2/2 .
$$

Here $0<|\eta|<37/100$. For details, take the principal logarithm and write $z=i\alpha$. The zero-balanced expansion in DLMF above gives
$$
 \tau(z)=\frac i\pi\left(\log(16/z)+R(z)\right),\qquad
 R(z)=\frac{4\sum_{n\ge1}c_n(H_n-H_{2n})z^n}{F(z)},\qquad
 c_n=\binom{2n}n^2/16^n ,
$$
where $H_n$ are harmonic numbers. Since $c_n\le1/4$ for $n>0$, $H_{2n}-H_n<\log2$ and $.05<\alpha<.06$, we have $|R|\le(\log2)\alpha/(1-5\alpha/4)<.05$. Together with $3.14<\pi<3.142$ and $5.58<\log(16/\alpha)<5.77$ this gives $.48<\Re\tau<.52$ and $1.75<\Im\tau<1.86$. Hence $|\eta|^2\le(.52^2+.86^2)/2.75^2<.37^2$.

Move $\eta$ to zero by a disk automorphism, rotating so the new initial value is $u=|\eta|$. Its negative logarithm maps to the right half-plane with initial value $\log(1/u)$. The multiplicity-$r$ Schwarz estimate now gives
$$
           |[\xi^r] h|\le\frac{2u\log(1/u)}{1-u^2}
                           <\frac{.74}{1-.37^2}.
$$
The expression increases with $u$ by writing it as $a/\sinh a$ for $a=\log(1/u)$, and $\log(100/37)<1$. Finally $F(1/2)\le1+1/8+9/256+25/1024=1213/1024$ by bounding all coefficients from index three on by $25/256$. Thus
$$
                        C_\lambda<119/20=5.95.                        \tag{L2}
$$
The [exact replay](replay.py) checks these outward inequalities.

## Finite disks

We regard a meromorphic function on an open disk as a quotient of analytic functions on each smaller closed disk. Work over $\mathbb C_p$ with radii in its value group. A pole-free quotient is analytic, and for a nonconstant analytic map $Z$ fixing zero on a closed disk, the source meromorphic field is algebraic over the field $\mathcal M_R$ of meromorphic functions of $Z$ on the closed disk of radius $R=\|Z\|$.

For completeness rescale to unit disks. In the ring of series with coefficients tending to zero, normalize a nonzero denominator to norm one with last coefficient of norm one at index $n$, scaled to 1. Division by the monic polynomial truncation at $n$ does not increase the quotient or remainder norms, so extends by continuity from polynomials. Dividing the error from the omitted tail iteratively gives division by the full denominator because the error contracts. In particular division of $X^n$ gives a quotient at distance below one from 1, a unit. Thus the denominator is a unit times a monic polynomial with all roots inside the closed disk. Cancel any removable zeros to obtain the first assertion. For the second divide by the normalized map $Z(X)-U$ with $U$ an independent variable of norm one. The same argument works over the convergent series algebra in $U$ since $n>0$. Substitution $U=Z(X)$ expresses every convergent series as a combination of $1,X,\ldots,X^{n-1}$ over the series in $Z$. Substitution is injective by positive order. This proves the field assertion.

Since $Y_0(Z)$ is meromorphic, it follows by formal substitution at zero that $Y_0(z)$ is algebraic over $\mathcal M_R$ whenever $R$ occurs as such a source Gauss norm. This is impossible if the coefficients of $Y_0$ have unbounded norms at a radius $R_0<R$ where it converges on the open disk. Indeed clear a polynomial equation's denominators. As the Gauss radius increases to $R_0$ the analytic coefficients stay bounded with leading coefficient bounded away from zero in norm. Comparison of the highest power with the others forces bounded norms for $Y_0$, using multiplicativity of the Gauss norm by reduction to nonzero residue polynomials.

For odd $p$ use $R_0=1$. The [two integrations and prime powers (A1)–(A2)](arithmetic.md#the-first-block) give convergence and unbounded coefficients for $V$. Adding $\sigma(g)E$ and multiplying by $v$ preserves unboundedness since $E,v,v^{-1}$ have integral coefficients. Thus $\|Z\|\le1$ on every smaller closed disk, and $C_\lambda\le1$.

### Dyadic embeddings

Let
$$
 \rho_*=-\tfrac14\sum_{j\ge0}e_j\in\mathbb Q_2,\qquad
 D_*(z)=-\tfrac{1-16z}{4}\sum_{j\ge0}e_j(1-16z)^j .
$$
The factorial formula gives $\nu_2(e_j)=4j-2s_2(j)$ with $s_2$ the binary digit sum. Thus $D_*$ converges on $|z|_2<256$ and its Gauss norms there are unbounded towards the boundary. Indeed translation by one preserves Gauss norms on disks of radius above one in the variable $16z$, and $|e_j|_2\,16^j=4^{s_2(j)}$. The inhomogeneous recurrence and initial value give
$$
                 Y_0(z)=(\sigma(g)-\rho_*)A(z)+D_*(z).
$$
In detail $D_*/v$ satisfies the signed equation by the defining series converging near $v^2=1$, and has initial value $\rho_*$. There is at most one embedding taking $g$ to $\rho_*$ since $K=\mathbb Q(g)$. Such a matched place has completion $\mathbb Q_2$. There $\|Z\|\le256$ by the preceding unboundedness argument with $R_0=256$.

At every other dyadic place we claim $\|Z\|\le1$. Otherwise shrink the resulting $R>1$ to $1<R<4$. Since $v$ is an analytic unit there, $E=\sum\binom{2j}j^2 z^j$ would be algebraic over $\mathcal M_R$. All its conjugates solve its differential equation by uniqueness of extension of derivations. Their formal Puiseux expansions at zero are constant multiples of $E$, since the only indicial root is zero and the regular solution with fixed constant is unique. Taking a norm gives $E^l\in\mathcal M_R$ for some $l>0$. No pole is possible there. Away from zero the equation is ordinary on this disk, since $|1/16|_2=16$. More precisely, embed $\mathcal M_R$ in the Laurent series field at the proposed pole by translation of convergent series on the closed disk. Extend to $\mathcal M_R(E)$ by Newton–Puiseux. This respects the derivation by uniqueness in characteristic zero. The image of $E$ would be a local Puiseux root of the same meromorphic power and would solve the homogeneous equation with negative order, impossible by its leading second derivative. Hence $E^l$ is analytic on the closed disk. Yet
$$
          \nu_2([z^{2^j}]E^l)=2+\nu_2(l).
$$
The linear term in $E-1$ has exactly this valuation, while powers $i\ge2$ contribute valuation at least $2i+\nu_2(l)-\nu_2(i)$, strictly greater. This contradiction proves the claim.

## The two algebraic roots

Put $U=(1+v)/2$ and $a=\sqrt U$ with initial values one. At every archimedean place they are holomorphic by omission of $v=-1$. At finite places other than a match they are analytic since $|Z|<1$ in the open disk by the norm bounds and positive order. For odd primes both square-root recursions are integral at zero. At 2 the first square root converges for $|Z|_2<4$ and $|U-1|_2\le |Z|_2/4$ there by the binomial expansion. This gives the second root for $|Z|_2<1$.

At a match, $|Z(\xi)|_2\le256|\xi|_2^r$. Thus $v$ is analytic for $|\xi|_2<64^{-1/r}$, and $a,va$ for $|\xi|_2<256^{-1/r}$. These are exactly the three radii used in [the determinant](determinant.md).

Let $F_0$ be any field as in (D) containing $\theta$. If $v\in F_0$, it is meromorphic and hence holomorphic throughout the matched disk by its square. It has norm at most four since $v^2=1-16Z$. The leading nonconstant coefficient of $v$ is $-8c\phi'(0)^r$, so $C_\lambda\le32$. The same argument applies whenever $v$ is known meromorphic there, for instance in the parameter $x=(1-v)/2$ from #105.

Suppose instead that $v\notin F_0$ but $a\in F_0(v)$. Write $\iota$ for the nontrivial involution over $F_0$, $W=a a^\iota$, $B=a+a^\iota$. Then
$$
                        W^2=4\theta,\qquad B^2=1+2W .
$$
Both $W,B$ belong to $F_0$, are Taylor at zero and holomorphic on the matched template by their squares. Their norms there are at most eight and two. Necessarily $r$ is even. The leading nonconstant coefficient of $B$ in degree $r/2$ equals that of $W$ up to sign, and its square is $4c\phi'(0)^r$. Thus $C_\lambda\le16$. In particular if $C_\lambda>32$, both quadratic extensions in the tower have full degree.
