# Local covering numbers of roots of short integer polynomials

Let $U=\{z\in\mathbb C:0<|z|<1\}$ and let $Z_L\subset U$ be all roots of nonzero integer polynomials with coefficient length at most $L$. For bounded $A\subset\mathbb C$, let $N_\epsilon(A)$ be the least number of closed Euclidean disks of radius $\epsilon$, with arbitrary centers in $\mathbb C$, covering $A$.

**Theorem.** Suppose $\alpha\in Z_k\setminus Z_{k-1}$ and $L\ge k$. Let $K\subset U$ be a closed disk with $\alpha$ in its interior and $K\cap Z_{k-1}=\varnothing$. Then
$$
N_\epsilon(Z_L\cap K)\asymp_{K,L,\alpha} (1+\log(1/\epsilon))^{L-k}
\qquad(\epsilon\downarrow0).
$$
Such disks exist because each $Z_j$ is [relatively closed in $U$](phase_roots.md). The exponent is the number of extra coefficient units beyond the minimum defining length of $\alpha$. The constants concern the fixed disk and fixed length.

## Approximating roots by truncations

Normalize polynomials by removing powers of $X$ and making the constant positive. Every polynomial of length at most $L$ with a root in $K$ has at least $k$ coefficient units. Their first $k$ exponents, counted with multiplicity in increasing order, are uniformly bounded. Otherwise take a sequence with the $k$th exponent tending to infinity and roots tending to $z\in K$. Pass to fixed length and signs and to exponents each constant or diverging. The terms that survive form a nonzero polynomial of length at most $k-1$ with root $z$, contradicting the choice of $K$.

Choose $\max_K |z|<r<R<T<1$. For any normalized polynomial $Q$ of length at most $L$, let $m$ count its zeros in $|z|<R$ with multiplicity. For a zero $\zeta$ and $s> |\zeta|$, the factor
$$
B_{\zeta,s}(w)=\frac{s(w-\zeta)}{s^2-\overline{\zeta}w}
$$
has modulus one on $|w|=s$. Divide $Q$ by the factors $B_{\zeta,T}$ for those $m$ zeros. The quotient is analytic on $|w|\le T$ and bounded by $L$ there by the maximum modulus principle. At zero its magnitude is at least $(T/R)^m$, since $|Q(0)|\ge1$. Thus $m\le M=\lceil\log L/\log(T/R)\rceil$.

Next divide $Q$ by the factors $B_{\zeta,R}$ for the same zeros. The resulting function $H$ is zero-free on $|w|<R$, with $|H|\le L$ and $|H(0)|\ge1$. Apply Harnack's inequality to the nonnegative harmonic function $\log(L/|H|)$. For $|w|\le r$ this gives $|H(w)|\ge c=L^{1-(R+r)/(R-r)}>0$. If every root in $|z|<R$ is at distance at least $\epsilon$ from $w$, each removed factor at $w$ has magnitude at least $\epsilon/(R+r)$. Consequently
$$
|Q(w)|\ge c\left(\frac{\epsilon}{R+r}\right)^M \qquad (0<\epsilon<R+r).
$$

For a root $w\in Z_L\cap K$, truncate its normalized polynomial above exponent $n$ to obtain $Q$. Then $|Q(w)|\le Lr^{n+1}$. Taking $n=O_{K,L}(1+\log(1/\epsilon))$ sufficiently large makes this smaller than the preceding lower bound and forces a zero of $Q$ within $\epsilon$ of $w$. There are $O_{K,L}((1+n)^{L-k})$ possible truncations, since the first $k$ exponents are bounded and at most $L-k$ further positions must be specified. Each truncation gives at most $M$ centers in $|z|<R$. This proves the upper bound.

## Separating perturbed roots

For $L=k$ the root $\alpha$ gives the lower bound. Otherwise put $t=L-k$ and choose a defining polynomial $P$ of length $k$. Fix a circle about $\alpha$ inside $K$ on which $P$ has no zero. Choose an integer $h$ with $q=r^h<1/4$, then $J$ with $hJ>\deg P$ and $q^J/(1-q)<\min_{\text{circle}}|P|$. For each $t$-element subset $A\subset\{J,\ldots,n\}$, the polynomial
$$
P_A(X)=P(X)+\sum_{j\in A}X^{hj}
$$
has length $L$. Rouché's theorem provides a root $w_A$ inside the circle.

Set $u=\min_K |z|>0$. For $A\ne B$, at $w_B$ the first differing exponent in $P_A-P_B$ dominates all later ones by the geometric bound $q/(1-q)<1$. Thus $|P_A(w_B)|\ge u^{hn}(1-q/(1-q))$. On the segment from $w_A$ to $w_B$ the derivative satisfies $|P_A'|\le L/(1-r)^2$. Integration gives $|w_A-w_B|\ge c_1u^{hn}$ for a constant $c_1>0$, including nonreal $\alpha$. Choose $n$ maximal with $c_1u^{hn}>2\epsilon$. Then $n\asymp\log(1/\epsilon)$ and the $\binom{n-J+1}{t}$ roots need distinct covering disks. This proves the lower bound.
