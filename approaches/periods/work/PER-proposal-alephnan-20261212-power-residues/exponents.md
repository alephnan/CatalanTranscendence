# How many rows at fixed degree?

Use [the residue set (13)](parity.md). Fix $d\ge1$ and
integers $q_h\ge2$ with $\log q_h=o(h)$. Define
$$
    D_d(h)=\min\{N\ge h:\mathcal P(d,h,N,q_h)
                           =(\mathbb Z/q_h\mathbb Z)^{d+1}\}
$$
with value $+\infty$ if the set is empty. By (17), if
$G$ is algebraic of degree at most $d$, this is infinite for
all large $h$.

In the other case let $w_d(G),\widehat w_d(G)$ denote the
ordinary and uniform polynomial approximation exponents.
Use
$$
  \psi(X)=\min\{|P(G)|:0\ne P\in\mathbb Z[T],\
                      \deg P\le d,\ H(P)\le X\}.
$$
All these values are positive. The exponents are the limsup
and liminf respectively of $-\log\psi(X)/\log X$ as
$X\to\infty$. This is the largest-coefficient convention of
[Poëls, §1 after (1.1)](https://arxiv.org/pdf/2405.07219#page=1).
Equivalently, for a proposed exponent the inequality
$0<|P(G)|\le X^{-w}$ with $H(P)\le X$ is tested at arbitrarily
large $X$, or at every sufficiently large $X$, before taking
the supremum. No estimate from that paper is required.

**Proposition (proved here).** Whenever $G$ has no nonzero
rational relation of degree at most $d$,
$$
 \boxed{\displaystyle
      \limsup_{h\to\infty} D_d(h)/h=1+w_d(G),\qquad
      \liminf_{h\to\infty} D_d(h)/h=1+\widehat w_d(G).
 }                                                                   \tag{27}
$$
The formulas also hold with full coverage replaced by
attainment of all coordinate vectors $e_0,\ldots,e_d$.
For $d=1$ the limsup equals the irrationality exponent of
$G$. Indeed sufficiently small nonzero linear values give
rational approximations by division by the coefficient of
$T$, comparable to the height, and conversely multiplying the
rational approximation error by the denominator reverses
that step.

**Proof.** Write $r=d+1$. Let
$X_-=(16384d\epsilon)^{-1}$ and $X_+=4rq_h/\epsilon$.
Both have logarithm $\lambda h+o(h)$ by (20). For large
$h$, use the first at $N=D_d(h)$. A polynomial attaining
$\psi(X_-)$ is primitive, since dividing out content would
decrease the positive value. Some coefficient is nonzero
modulo $q_h$. Thus (14) for a coordinate vector gives
$$
            W_{D_d(h)}\ge 1/(1024\psi(X_-)).
$$
In particular $D_d(h)>h$ eventually. To see $\psi(X)\to0$,
one may take two of the fractional parts of $jG$,
$0\le j\le \lfloor X/2\rfloor$, at distance $O(1/X)$.
At $N=D_d(h)-1$ a missing residue gives by (15)
$$
            W_{D_d(h)-1}\le rq_h/\psi(X_+).
$$
Both arguments work for the first cutoff attaining just the
coordinate vectors. The cutoffs are finite by (17) and its
proof. Successive weights have ratio at most 512. Consequently
with $D=D_d(h)$,
$$
      -\log\psi(X_-)-O(1)\ \le\ \log W_D
               \ \le\ -\log\psi(X_+)+o(h).
$$
For either sequence $X_\pm$, sampling at these heights leaves
the two exponents unchanged. Indeed for any fixed $0<\delta<1$
and all large $X$, the indices nearest
$(1\pm\delta)\log X/\lambda$ bracket $X$ in sampled height,
with ratios of logarithms tending to $1\pm\delta$. Use
monotonicity of $-\log\psi$ and let $\delta$ decrease to zero.
This applies even when an exponent is infinite.

Finally (20) gives
$\log W_D=\lambda(D-h)+O(1+\log((D+1)/(h+1)))$.
Along bounded $D/h$ the error divided by $h$ vanishes, and
along $D/h\to\infty$ both normalized quantities diverge
together. This proves (27).

The formula identifies the obstacle to a bound on **every**
cutoff. The tests in [Theorems 1 and 2](proof.md) ask only for
one prescribed residue at unbounded indices.
