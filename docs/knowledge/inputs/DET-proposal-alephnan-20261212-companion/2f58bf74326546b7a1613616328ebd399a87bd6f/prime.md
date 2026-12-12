# Exact rank of the additional equations at prime indices

**Prime theorem (proved here).** Use the split matrices of [the main proof](proof.md) at $N=p$. For all sufficiently large primes $p$, $p^2B$ is integral and invertible over $\mathbb Z_p$ and $A$ is integral there. For every fixed $r,s\in\mathbb Q$, for all sufficiently large prime indices the map
$$
 {\cal O}_{r,s}\colon (u,v)\longmapsto Bv+A(rv-su)
 \tag{P1}
$$
is an isomorphism from $\ker_{\mathbb Q}[B\ A]$ to $\mathbb Q^n$. Thus at those indices all $I$ extra equations in [Theorem C](cap.md) have independent restrictions to the kernel.

The prime invertibility is the mechanism of [Litsey v7, Proposition 3.6 and its proof](https://hexagonmath.org/pdf/2610.00187v7#page=15), based on [OpenAI, §3](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf). We give a direct proof in the split basis to specify exactly what is needed. It uses a single residual polynomial per digit class, with three nonzero evaluations.

## 1. Reduction to a line

Take $p>312$. Then $2\sqrt H<p$ since $H=78p$. Use (A4) and (A9) of [the arithmetic proof](arithmetic.md), which in particular give the stated integrality. Work over $\mathbb F_p$ and suppose a combination of rows annihilates $p^2B$ modulo $p$. For the resulting polynomials $P,D$ put
$$
 E(t)=(1-t^2)^{(p-1)/2},\qquad Q=tP E.
$$
The support, divisibility and contact conditions imply
$$
 \begin{aligned}
 P&=t^{22p}(1-t^p)^3 U(t),\quad \deg U<53p,\\
 D&=t^{22p}(1-t^p)^3 V(t),\quad \deg V<53p,\\
 Q&\equiv\sqrt{1-t^{2p}}\,D\pmod{t^{70p}}.
 \end{aligned}
$$
Indeed $(1-t)^{3p}=(1-t^p)^3$ and $E\sqrt{1-t^2}=\sqrt{1-t^{2p}}$ as formal series with constant one. Factor out the common polynomial and write
$$
 tEU=\sum_{\ell=0}^{p-1}t^\ell W_\ell(t^p),
 \qquad V=\sum_{\ell=0}^{p-1}t^\ell V_\ell(t^p).
$$
Here $\deg W_\ell\le53$, $\deg V_\ell\le52$ and
$$
 V_\ell(y)\equiv W_\ell(y)/\sqrt{1-y^2}\pmod {y^{48}}.
 \tag{P2}
$$
In particular $W_0(0)=0$.

For each $\ell$, the 58 filtered columns with indices $pj+\ell$, $0\le j<58$, apply the same 58 linear functionals to $(W_\ell,V_\ell)$. In fact $(1-s)^{3p}=(1-s^p)^3$ and the raw column at $p(9+j+v)+\ell$ in the formula following (A9) has reduced second index $9+j+v$. In the first index use the coefficients of $y^{22}(1-y)^3 W_\ell$ and $y^{22}(1-y)^3 V_\ell$. This gives the following rational model, reduced modulo $p$. Set
$$
 {\cal F}_j(R;a)=\sum_{v,w=0}^3(-1)^{v+w}\binom3v\binom3w
                       R(a+w,9+j+v).
$$
For $W=\sum_i w_i y^i$, $Z=\sum_i z_i y^i$ satisfying (P2) in place of $W_\ell,V_\ell$, the equations are
$$
 \sum_{i=0}^{53}w_i {\cal F}_j(M^0;21+i)
   -\tfrac32\sum_{i=0}^{52} z_i {\cal F}_j(Z^0;22+i)=0,
 \qquad 0\le j<58.
 \tag{P3}
$$
The shift by one in the first array is from the argument $u-1$ following (A9). Each pair has 59 coordinates, in order $w_0,\ldots,w_{53}, z_{48},\ldots,z_{52}$, since (P2) gives the other $z_i$.

**Finite certificate.** In this coordinate order form the $59$ by $58$ rational matrix whose columns represent (P3). Append the column for evaluation $W(e)$, with $0^0=1$. The [replay](replay.py) uses Gaussian elimination modulo $1009$ and gives

| $e$ | $0$ | $1$ | $-1$ |
| --- | ---: | ---: | ---: |
| determinant modulo $1009$ | $716$ | $435$ | $736$ |

All entries have denominators prime to $1009$ by (A3)–(A5). The three determinants are nonzero rational numbers. Excluding the finitely many primes dividing their numerators or any needed denominator, the solution of (P3) over $\mathbb F_p$ is a line, and a nonzero generator $(W_*,V_*)$ satisfies $W_*(0)W_*(1)W_*(-1)\ne0$.

## 2. The global divisibility and the output map

Consequently $tEU=f(t)W_*(t^p)$ for some $f$ of degree at most $p-1$. The factor $W_*(t^p)$ is coprime to $tE$ by the three evaluations. Thus $tE$ divides $f$. Since $\deg(tE)=p$ this forces $f=0$. The generator has $W_*\ne0$, so every residual pair vanishes. In particular $P=D=0$, and the split row basis stays independent modulo $p$ by its monomial leading coefficients. This proves the invertibility assertion.

Fix $r,s\in\mathbb Q$ and exclude also primes dividing their denominators. Stack the original and extra maps in a square matrix
$$
 \begin{pmatrix}B&A\\-sA&B+rA\end{pmatrix}.
$$
After multiplication by $p^2$ the matrix reduces to two copies of $p^2B$ on the diagonal, so it is invertible. This proves (P1) by the kernel dimension in Lemma 1 of [the main proof](proof.md). For the $I$ rows of (C2), the corresponding row combinations are independent before restriction, by the distinct lowest powers of their first polynomials. Surjectivity in (P1) preserves their independence. The subspace in the original kernel cut out by (C2) therefore has dimension exactly $n-I$ here. This still exceeds the lower bound $N/10$ for the span of short solutions under the hypotheses of Theorem C.

One additional consequence is $u\in p^2\mathbb Z^n$ for every integer pair in the original kernel at these prime indices. This follows from $(p^2 B)u=-p^2Av$. The proof needs no hypothesis about $G$ or its degree.
