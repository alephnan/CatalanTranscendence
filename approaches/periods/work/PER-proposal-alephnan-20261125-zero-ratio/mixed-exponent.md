# The exponents of large and small optimized denominators

Let $I_n=[r_n,r_{n+1}]$ be the real intervals of the ordinary Euler cutoffs for $G=L(2,\chi_{-4})$. For $k\ge1$, let $b_{n,k}$ be the least reduced denominator of $s\in I_n$ with $v_2(s-1)=k$. Write $w_n=|I_n|$, $K=2^k$, $Q=\sqrt{K/w_n}$ and $B=\max(K,Q)$. The intervals eventually partition a one-sided neighborhood of $G$. In particular $G-r_{n+1}\sim w_n$, $G-r_n\sim2w_n$ and $w_{n+1}/w_n\to1/2$. These follow by subtracting the consecutive signed errors in Proposition 1. Only this real geometry, the rational interpolation of the whole interval, and the exact dyadic condition enter the result. [Real asymptotic](real.md) · [Rational interpolation](prescribed.md)

Set $\theta=1/(1-G)$. For each positive integer $D$, let $a(D)=D/2^{v_2(D)}$ and let $\|x\|$ be distance to the nearest integer. Define

$$
 W(D)=a(D)\|D\theta\|,\qquad
 \omega=\limsup_{D\to\infty}\frac{\log^+(1/W(D))}{\log D}.
$$

Here $\log^+x=\max(0,\log x)$. For the small-denominator side, define $\omega_{\rm low}$ by the same formula with $W(D)$ replaced by $a(D)\{D\theta\}$ when $D$ is even and $\lfloor D\theta\rfloor$ is odd. Assign value zero to the logarithmic quotient at the other integers. For $T\ge0$ write $f(T)=T/(2+T)$ and $f(\infty)=1$.

**Theorem 5 (proved here).** With $n$ tending to infinity and the supremum taken over all integers $k\ge1$ at each $n$, the two extremal exponents are

$$
 \Delta_+=\limsup_n\sup_k\frac{\log^+(b_{n,k}/B)}{\log B}
       = f(\omega),\qquad
 \Delta_-=\limsup_n\sup_k\frac{\log^+(B/b_{n,k})}{\log B}
       = f(\omega_{\rm low}).
$$

In particular $\Delta_-\le\Delta_+$. A fixed-power deviation on either side occurs infinitely often exactly when $a(D)\|D/(1-G)\|\le D^{-\epsilon}$ for some $\epsilon>0$ and infinitely many $D$. Large minima detect the full exponent even when the closest integer has the wrong parity for an admissible interpolant or the corresponding rational lies above $G$.

### A finite bound at the largest depths

For large $n$ the interpolants are exactly $s=1-Ka/q$, with $a,q>0$ odd, in $I_n$. A common odd factor can be divided out. Since $1-s$ is bounded above and below, $q\gg K$. Choose a positive odd $a\ll 1+(Kw_n)^{-1}$ large enough that the interval

$$
 [Ka/(1-r_n),Ka/(1-r_{n+1})]
$$

has length greater than two. An odd integer $q$ in it gives the uniform bounds

$$
 K\ll b_{n,k}\ll K+w_n^{-1}. \tag{1}
$$

Thus $Kw_n\ge1$ gives $b_{n,k}\asymp B$. For $Kw_n\le1$ the maximum of $b_{n,k}/Q$ and its reciprocal is $\ll(Kw_n)^{-1/2}$. In particular every schedule with $\liminf k/n\ge1$ satisfies $\log b_{n,k}/\log B\to1$ unconditionally. Both exponents in the theorem lie in $[0,1]$.

### From a denominator anomaly to one integer

In the range $Kw_n\le1$ use physical coordinates $q,D\in\mathbb Z$, $K\mid D$, with the centered norm

$$
 \max\!\left(\frac{|q|}{Q},\frac{Q}{K}|D-(1-G)q|\right).
$$

Write $\lambda$ for its first nonzero minimum. The determinant-one lattice and odd-coset covering in Theorem 4 give $cQ\lambda\le b_{n,k}\le C Q/\lambda$ with absolute positive constants for these cutoffs. The midpoint differs from $G$ by $O(w_n)$, so changing the center is a shear with bounded norm and bounded inverse. [Theorem 4, odd coset and fixed-center shear](critical-denominators.md)

If either ratio $b/Q,Q/b$ is at least $Q^\delta$ for infinitely many $(n,k)$ with $n\to\infty$ and $0<\delta<1$, then $\lambda\ll Q^{-\delta}$. A shortest vector has $qD\ne0$ for all sufficiently large indices. Indeed $q=0$ costs at least $Q$, and $D=0$ costs at least $(1-G)Q/K\ge1-G$. Change the overall sign so $D>0$. We have

$$
 D\ll Q\lambda,\qquad |D\theta-q|\le\theta K\lambda/Q,\qquad
 W(D)\le(D/K)|D\theta-q|\ll\lambda^2. \tag{2}
$$

The positive integers $D$ escape every finite set by irrationality of $\theta$. It follows that $\omega\ge2\delta/(1-\delta)$. Taking $\delta$ up to either extremal exponent gives $\max(\Delta_+,\Delta_-)\le f(\omega)$, also when the extremal exponent is one.

### From one integer to a large minimum

Suppose $W(D)\ll D^{-\eta}$ along an unbounded sequence with $\eta>0$. It suffices to use even $D$. Replacing an odd $D$ by $2D$ multiplies its size by two and gives $W(2D)\le2W(D)$. Take $K=2^{v_2(D)}$, let $q$ be the nearest integer to $D\theta$, and set $z=1-D/q$. Then $q\asymp D$ and

$$
 e=|z-G|=\frac{|D\theta-q|}{\theta q}>0 .
$$

Choose $n$ with $G-r_{n+1}\ge2e>G-r_{n+2}$. Thus $w_n\asymp e$ and $z>r_{n+1}$ for either sign of $z-G$. We have $Kw_n\ll (K/D)^2 W(D)\to0$, hence $B=Q$. For every admissible $s=1-Ka'/q'$ the nonzero integer $Dq'-K a'q$ is divisible by $K$. From $|s-z|\ll w_n$ we obtain

$$
 q'\gg\frac{K}{q w_n},\qquad Q\asymp\frac{D}{\sqrt{W(D)}},
 \qquad b_{n,k}/Q\gg W(D)^{-1/2}. \tag{3}
$$

This argument allows arbitrary common factors of $q,D$. Taking logarithms gives $\Delta_+\ge\eta/(2+\eta)$. Let $\eta$ increase to $\omega$. If $\omega=0$, the upper bound already gives equality.

### The parity and side of a small minimum

For an admissible optimum $s=p/q$ with $q=b\le Q^{1-\delta}$, put $D=q-p$. The reduced denominator is odd, $D$ is even, $v_2(D)=k$, and $q\asymp D$. Also

$$
 0<D\theta-q=\theta q(G-s)\asymp q w_n\ll Q^{-\delta}
$$

because $K/Q\le1$. Thus $q=\lfloor D\theta\rfloor$ is odd and $a(D)\{D\theta\}\asymp(q/Q)^2$. This gives $\omega_{\rm low}\ge2\delta/(1-\delta)$. Conversely, take even $D$ with odd $q=\lfloor D\theta\rfloor$ and $W'=a(D)\{D\theta\}\ll D^{-\eta}$. Now $z=1-D/q<G$ and approaches $G$. Choose an interval $I_n$ containing $z$. Its width is comparable to $G-z$, even at a shared endpoint. Dividing $D,q$ by their common odd factor preserves $v_2(z-1)=k$. Hence $b_{n,k}\le q$, $Kw_n\ll W'$ and $Q\asymp D/\sqrt{W'}$. This gives $\Delta_-\ge f(\omega_{\rm low})$ and completes the proof.

### The arithmetic input and a continued-fraction target

For algebraic irrational $\theta$, the real forms $D,\theta D-q$ and the dyadic forms $D,q$ are independent at their respective places. Their product at $(D,q)$ is at most $W(D)$ for the nearest $q$. Dividing by the common gcd divides the product by the square of the odd part of that gcd. Primitive height is $O(D)$. A fixed-power saving therefore puts the primitive vectors in finitely many rational lines by the two-place subspace theorem. Their slopes $q/D\to\theta$ exclude this. Consequently $\omega>0$ proves transcendence of $G$ over $\mathbb Q$. For the application to $G$ we use the irrationality supplied by Litsey v7, Theorem 1.1. The exponent identities themselves need only irrationality and the interval properties above. [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) · [Litsey v7, Theorem 1.1](https://hexagonmath.org/pdf/2610.00187v7)

There is an equivalent target in ordinary continued fractions. Write $D=2^j a$ with $a$ odd. If $W(D)<1/2$, take $h=\gcd(a,q)$ for the nearest $q$. Dividing both by $h$ gives $D'=D/h$ with $W(D')=W(D)/h^2$. Along power savings the reduced $D'$ are unbounded. Legendre's criterion makes $(q/h)/(a/h)$ a convergent of $2^j\theta$. For any such convergent $P_i/A_i$ the continued-fraction identity gives
$A_i|A_i2^j\theta-P_i|=1/(\alpha_{i+1}+A_{i-1}/A_i)$, where $\alpha_{i+1}$ is the complete quotient. The denominator on the right is between the next digit and that digit plus two. It follows that $\omega>0$ is equivalent to the existence of $\epsilon>0$ and infinitely many distinct $2^j A_i$ with odd $A_i$ for which the next digit of $2^j\theta$ is at least $(2^j A_i)^\epsilon$. A large next digit ensures that $P_i$ is the nearest integer. For $\omega_{\rm low}>0$ one also needs $j\ge1$, odd $P_i$, and $P_i/A_i<2^j\theta$. [Legendre's criterion, Proposition 1.6](https://www.imo.universite-paris-saclay.fr/~arnaud.durand/files/topics_mnt.pdf)

The product $W$ occurs in the mixed Littlewood problem. Its usual liminf-zero formulation allows savings slower than every fixed power. Indeed for almost every real $\theta$ the exponent $\omega$ is zero. On the unit interval the measures of $\|2^j a\theta\|\le(2^j a)^{-\epsilon}/a$ sum to at most $2\sum_{j\ge0}2^{-j\epsilon}\sum_{a\ {\rm odd}}a^{-1-\epsilon}<\infty$. Apply Borel–Cantelli for positive rational $\epsilon$. Thus a proof of a positive exponent for this particular $\theta$ needs arithmetic information about the Catalan value. [Bugeaud, Drmota and de Mathan, mixed Littlewood conjecture (3)](https://www.dmg.tuwien.ac.at/drmota/BDdMbis1.pdf)
