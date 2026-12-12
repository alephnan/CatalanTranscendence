# A common multiplier modulo each odd prime square

The proof starts with the two sequences from (M2) and then takes
the diagonal (M4). It uses no division by a possibly nonunit
coefficient of that diagonal.

## Odd primes and notation

Write $\mathcal O=\mathbb Z[s]$, $s^2=2$. At an odd prime $p$,
all congruences mean coefficientwise congruences in
$\mathbb Z_{(p)}[s]$. Put
$$
 m=(p-1)/2,\qquad \chi=(-1)^m,\qquad
 u=4^{p-1},\qquad c=(u-1)/p .
$$
The letter $m$ on this page is local to the prime calculation.
Write $\mathcal C(\sum v_j z^j)=\sum v_{jp} z^j$.
In particular $\mathcal C(F(z)G(z^p))=(\mathcal C F)(z)G(z)$.

First, $A_j$ and $D_j^2 B_j$ are integral at every odd prime,
where $D_j=\operatorname{lcm}(1,\ldots,j)$, $D_0=1$.
It suffices in (M2) and (M4) to verify this for
$D_{2l+1}^2 h_{2l+1}$. The valuation of
$(2l+1)\binom{2l}l$ is
$$
     \sum_{k\ge1}\left(\left\lfloor\frac{2l+1}{p^k}\right\rfloor
                       -2\left\lfloor\frac l{p^k}\right\rfloor\right).
$$
Each summand is zero or one and vanishes for $p^k>2l+1$.

For $0\le j<p$, define
$$
 \dot a_{2j'}=2a_{2j'}(H_{2j'}-H_{j'}),\qquad
 \dot a_{2j'+1}=0,\qquad
 H_i=\sum_{h=1}^i\frac1h,\quad H_0=0.
$$
Let $H(z)=\sum_{j<p}a_j z^j$ and
$\dot H(z)=\sum_{j<p}\dot a_j z^j$.

## Three finite sums

The following estimates will be used twice.
$$
 \begin{aligned}
     H(1)&\equiv\chi\pmod{p^2},&
     H_m&\equiv-c\pmod p,\\
     \dot H(1)&\equiv\chi c\pmod p,&
     \sum_{k=1}^m a_{2k}/k&\equiv2c\pmod p .
 \end{aligned}                                                       \tag{P1}
$$
For $0\le k\le m$ the product of the pairs
$(2j-1-p)(2j-1+p)$ shows
$$
 a_{2k}\equiv(-1)^k\binom{m}{k}\binom{m+k}{k}\pmod{p^2},
 \qquad a_{2k}\equiv\binom{m}{k}^2\pmod p .
$$
The first expression sums to $(-1)^m$ by extracting degree $m$
in $(1+x)^m(1-(1+x))^m$. For $H_m$, expanding $2^p$ modulo $p^2$
gives $2(2^{p-1}-1)/p\equiv\sum_{j=1}^{p-1}(-1)^{j-1}/j
\equiv-H_m$ modulo $p$, since $H_{p-1}\equiv0$. The left side
is $c$ modulo $p$. Now
$2(H_{2k}-H_k)\equiv H_{m-k}-H_m-H_k$ by reflecting the odd
denominators. Symmetry in $k,m-k$ gives $\dot H(1)$.
Finally compare constant terms at $x=0$ in
$$
 \sum_{k=0}^m\frac{(-1)^k\binom m k\binom{m+k}k}{x+k}
        =\frac1x\prod_{j=1}^m\frac{j-x}{j+x}
$$
to get $-2H_m$ for the weighted sum. The rational identity follows
by matching its residues and its value at infinity.

We also use
$$
           \sum_{k=0}^m a_{2k}(H_k-H_m)\equiv-\chi c\pmod p.        \tag{P2}
$$
Differentiate $\sum_k\binom m k\binom x{m-k}=\binom{x+m}m$
at $x=m$. The negative of the required sum is congruent to
$\binom{2m}m(H_{2m}-H_m)\equiv\chi c$.

## Blocks before descent

With $0\le l,j<p$, put
$T_{lj}=u^{-l}(a_j+lp\dot a_j)$. We claim
$$
 a_{lp+j}\equiv T_{lj}a_l,\qquad
     p^2 b_{lp+j}(s)\equiv T_{lj}\chi b_l(\chi s)
                       \pmod{p^2}.                                \tag{P3}
$$
Here $a_l$ itself is rational. First, for even $l$,
$a_{lp}\equiv u^{-l}a_l$ modulo $p^2$ by the central binomial
formula. The binomial congruence
$\binom{2Lp}{Lp}\equiv\binom{2L}{L}$ for $2L<p$ follows by
removing multiples of $p$ from the factorials. Each complete
block of the other factors contributes $(p-1)!$ modulo $p^2$
since $H_{p-1}\equiv0\bmod p$. For odd $l$ both $a$'s vanish.

For $l=2L+1$ one has
$$
  \binom{lp-1}{Lp+m}\equiv
     \binom{2L}L\binom{p-1}m(1-2LpH_m)
     \equiv\binom{2L}L\,\chi u^l\pmod{p^2}.
$$
The first comparison takes the extra factors above $2Lp,Lp$
in the same factorials. The second uses
$\binom{p-1}m\equiv\chi(1-pH_m)$ and (P1). By (M2),
$p^2 h_{lp}\equiv u^{-l}h_l\bmod p^2$ for odd $l$.

In its block, a sequence following the homogeneous recurrence
of (M1) modulo $p^2$ has first offset $j=1$ equal to zero
modulo $p^2$ when the preceding term is integral, because
$(lp)^2\equiv0$. At $l=0$ use the stated initial values.
At even $j$ the transfer from offset zero is
$$
     \prod_{i=1}^{j/2}\frac{(lp+2i-1)^2}{(lp+2i)^2}
                  \equiv a_j+lp\dot a_j\pmod{p^2}.
$$
Consequently this proves (P3) for $a$. It applies also to the
sequence equal to $p^2 h_j$ at odd indices and zero at even ones,
including the first block where $p^2h_1\equiv0$.

In each of these two sequences a complete block thus sums to
$\chi$ times the corresponding compressed value, since
$u^{-l}(H(1)+lp\dot H(1))\equiv\chi$ by (P1).
When $l$ is even, (M2) at $lp$ uses the sum of odd $p^2 h_j$
over $l$ complete blocks. When $l$ is odd, it uses the sum of
$a_j$ over the same blocks, and the extra $s/2$ is unchanged by
$\chi\cdot(\chi s)/2$. This proves (P3) for $b$ at $j=0$.
Finally $p^2 b_j$ obeys the homogeneous recurrence modulo $p^2$
away from the multiples of $p$ by (M1), and the same transfer
proves the remaining offsets.

## Diagonal extraction

Define
$$
 L(z)=-2\sum_{\substack{j\ge1\ {\rm odd}\\p\nmid j}}\frac{z^j}j.
$$
Taking formal logarithms gives
$R(z)^{lp}\equiv R(z^p)^l(1+lpL(z))\bmod p^2$ since
$\log(R(z)^p/R(z^p))=pL(z)$ and $p$ is odd.
For $D_s(z)$ in (M4) we have
$$
 \begin{aligned}
 \mathcal C(D_s H)&\equiv D_{\chi s}\pmod{p^2},\\
 \mathcal C(D_s\dot H)&\equiv c(D_{\chi s}-1)\pmod p,\\
 \mathcal C(D_s H L)&\equiv
      c\left(\frac{2z}{1-z^2}-\frac{\chi s z}{1+z}\right)\pmod p .
 \end{aligned}                                                       \tag{P4}
$$
The first two equalities follow from (P1) since $H,\dot H$
are even of degree $<p$. To verify the third put $L_0=[L]_{<2p}$,
the terms of degrees below $2p$. Then
$L\equiv L_0/(1-z^{2p})\bmod p$. The odd polynomial $H L_0$
has degree below $3p$. Among multiples of $p$ only degree $p$
can contribute, giving coefficient $\sum_{k=1}^m a_{2k}/k$ modulo $p$.
The sum of all its coefficients is zero modulo $p$ by pairing
$j,2p-j$ in $L_0$.

For $z H L_0/(1+z)$, only degrees $p,2p$ can therefore
contribute. The coefficient at $p$ is the negative sum of the
coefficients of $H L_0$ of degrees below $p$, or
$$
 2\sum_{k=0}^m a_{2k}
       \sum_{\substack{j<p-2k\\j>0\ {\rm odd}}}\frac1j
   \equiv\sum_{k=0}^m a_{2k}(H_k-H_m)\equiv-\chi c\pmod p
$$
by $j\mapsto p-j$ and (P2). At $2p$ it is the negative sum
above $2p$. By $j\mapsto 2p-j$ in the upper tail this gives
$$
  -2\sum_{k=0}^m a_{2k}
       \sum_{\substack{j<2k\\j>0\ {\rm odd}}}\frac1j
  \equiv\sum_{k=0}^m a_{2k}(H_m-H_{m-k})\equiv\chi c\pmod p.
$$
Dividing the extracted numerator by $1-z^2$ proves (P4).

For either $U(z)=\sum a_j z^j$ or $U(z)=\sum p^2 b_j(s)z^j$,
let $T(z)$ be the corresponding compressed series
$\sum a_j z^j$ or $\sum\chi b_j(\chi s) z^j$.
Only the terms of $T$ of degrees $<p$ are used.
In the calculation modulo $p^2$ and through degrees $<p^2$,
(P3) reads
$$
     U(z)\equiv H(z)\big(T(z^p)-pc(\Theta T)(z^p)\big)
                +p\dot H(z)(\Theta T)(z^p),
 \qquad \Theta=z\,d/dz .
$$
Using (P4) after multiplication by $R^{lp}D_s$ gives, through
degrees below $p$ after extraction,
$$
 \mathcal C(R^{lp}D_s U)
  \equiv R^l\left(D_{\chi s}T-pc\Theta T
       +lpc(1-\Theta\log R-D_{\chi s})T\right).
$$
At degree $l$ the identity
$[z^l]R^l\Theta T=l[z^l]R^l(1-\Theta\log R)T$
cancels the derivative. The result is
$u^{-l}[z^l]R^l D_{\chi s}T$. Since $(-1)^{lp}=(-1)^l$,
(M4) proves
$$
 A_{lp}(s)\equiv u^{-l}A_l(\chi s),\qquad
 p^2 B_{lp}(s)\equiv u^{-l}\chi B_l(\chi s)\pmod{p^2}.              \tag{P5}
$$

For the offset $j$ use the shifted recurrence (5) of the
[main note](proof.md). The initial offset $j=1$ involves the
previous block only with coefficient $-(lp)^2$, so the
first-order expansion in the shift at zero applies from the
start of the block. For $l=0$ the possible initial term
$p^2 B_1$ is zero modulo $p^2$. All divisors $(lp+j)^2$ for
$1\le j<p$ are units. Thus the same multiplier
$A_j(s)+lp\dot A_j(s)$ applies to both congruences in (P5),
which proves (6).
