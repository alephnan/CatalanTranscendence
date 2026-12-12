# Local formulas for the moment and contact columns

**Proved here.** We give the physical identity (3), the dyadic estimate (5), and the odd-prime reductions (10)–(12) used in [arithmetic.md](arithmetic.md). For polynomial inputs the moment evaluation and prime reductions are due to OpenAI, [§2][moments] and [§3][odd]. The two-group calculation develops the [earlier polynomial construction][previous]. This proof adapts [the initial all-slope calculation][base] using the [Laurent reduction](../laurent.md). No earlier manuscript is used as a premise. All needed arguments are given here. We normalize $v_p(p)=1$ and $v_p(0)=+\infty$.

## 1. Rational arrays and the pencil

Use the full matrix [(R1)](rank.md) with integer $\kappa$ for the local estimates, or any real $\kappa$ for (3), $N$ a positive integer and
$$
 \begin{aligned}
 (n,b,q,g,h,r,k,\ell)&=(126,16,0,19,-4,19,-13,25)N,\\
 (A,B,L,H,h_P,h_D)&=(35,35,142,157,-17,9)N .
 \end{aligned}
$$
The two types of rows have respectively only $P$ or only $D$ nonzero. The inputs are
$$
 \begin{aligned}
 P_i&=t^i(1-t)^{h_P+\ell}(1+t)^{-\ell}
                   &&(A\le i<H-h_P),\\
 D_i&=t^i(1-t)^{h_D}
                   &&(B\le i<H-h_D).
 \end{aligned}
$$
These ranges contain $139N,113N$ indices respectively. Each input grows at most as $t^{H-1}$ at infinity. In particular the negative value of $h_P$ is allowed. The only possible finite pole is at $-1$ in $P$, of order at most $\ell$.

Use [the common formulas, §§1–2](../digits.md) with $w=\ell$ and $\lambda=\kappa$. The pole cap satisfies $2\ell=50N<H$. In particular $W^{[d]},\beta_d,\gamma_d$ here denote $W_d,B_d,K_d$ in those formulas, and $W_j(P)$ still denotes coefficient extraction at infinity. Equation (3) there gives
$$
   F_j(G-\kappa\pi^2/16)+(\pi^2/4)C_j=M(P,j)-\tfrac32 Z(D,j)
             \qquad (b\le j<L).
$$
All moments on the right use the same finite part at $-1$. Adding these multiples of contact columns preserves every minor retaining all of them.

## 2. Dyadic estimate

Take $x,\kappa\in\mathbb Z$. We use (P4) of [the common formulas](../digits.md).

Consider a full-matrix minor deleting $e\le6$ first-component rows and $e$ moment columns. Put $d_0=139N-e$. By (P4) the raw entries of a remaining first-component row decompose as
$$
  (S(P_i,j),0)_{b\le j<L}
  +\sum_{j=b}^{L-1} W_j(P_i) u_j
  +\sum_{j=b}^{L-1} ([t^j]_0 yP_i) v_j .
$$
Here the coordinates are indexed by pairs, each consisting of one moment and one contact. The fixed vectors $u_j,v_j$ are supported on pair $j$ and have entries $(4x-S(0,0),\kappa)$ and $(-S(0,1),1)$ there. Restrict this decomposition to the retained columns. The same vectors are used for every row index $i$.

The $S$ term has entries of valuation at least $i-O(\log(H+2))$. The entries of the fixed vectors have valuation bounded below independently of $N,x,\kappa$, since the parameters are integers. As $v_2(c_k)\ge-2k$ for integers $k\ge0$, the valuations of the multipliers of $u_j,v_j$ are respectively at least $j-i-h_P$ and $i-j$. Indeed the polynomial part of $P_i$ has integral coefficients and degree at most $i+h_P$, and the Taylor expansion at zero is integral with order $i$. The second-component rows cost $O(\log(H+2))$ powers each by (3) and the harmonic sums.

Expand multilinearly. Within each vector family a repeated label makes the determinant vanish. If $a_0$ rows use $u_j$, the total valuation of their multipliers is at least
$$
 a_0 b+\binom{a_0}2-a_0(H-h_P)+\binom{a_0+1}2-a_0h_P
       =a_0^2+(b-H)a_0 .
$$
This uses the smallest $j$ and largest row indices available. For the remaining $c=d_0-a_0$ first-component rows, use the smallest row indices and subtract the sum of the largest $c$ integers below $L$ to cover the $v_j$ multipliers. There are at most $c$ such labels, each distinct within that family, and $c\le139N<L$. Up to $O(n\log(H+2))$ the contribution is therefore at least
$$
 c A+\binom c2-cL+\binom{c+1}2=c^2+(A-L)c .
$$
Replacing $c$ by $139N-a_0$ costs $O(N)$ uniformly in $a_0$. Consequently the valuation of each surviving summand is at least
$$
 \begin{aligned}
  2a_0^2-312Na_0+4448N^2-O(n\log(H+2))
     &\ge -7720N^2-O(n\log(H+2)) .
 \end{aligned} \tag{5}
$$
Thus the same right-hand bound holds for every permitted minor. The left side is minimized over real $a_0$, with minimum of its quadratic part attained at $78N$.

## 3. First digit for both groups of columns

Take $2\sqrt H<p\le H$ prime and $s_p=(p-1)/2$, $\varepsilon=(-1)^{s_p}$, $E=(1-t^2)^{s_p}$ over $\mathbb F_p$. Apply (P2), (P3) and (9) of [the common formulas](../digits.md) with $x,\kappa\in\mathbb Z$.

For the primes under consideration, (P3) gives $v_p(\beta_d)\ge-1$ and $v_p(\gamma_d)\ge-2$ for $1\le d\le\ell$. Thus (P2) and (9) show $p^2F_j(x)$ is integral at $p$ for all raw columns. Every contact column is integral at these primes by (3). Write $Q=tPE$ for a rational function over $\mathbb F_p$. Collect terms by residue to write
$$
       Q=\sum_{a=0}^{p-1}t^a R_a(t^p),\qquad
       D=\sum_{a=0}^{p-1}t^a D_a(t^p).
$$
The $R_a$ may have a denominator $(1+w)^\sigma$ in their argument $w$, with $\sigma=\lceil(\ell-s_p)/p\rceil$. For $j=pJ+a$ write $X_j=p^2F_j(x)\bmod p$ and $Y_j=C_j\bmod p$. Then (3), (9) and [the Laurent formulas (L1) and (L1a)](../laurent.md) give
$$
 \begin{aligned}
 X_{pJ+a}&=\Phi_J(R_a)-\tfrac32\sum_{u\ge0} Z^0(u,J)[w^u]D_a,\\
 Y_{pJ+a}&=[w^J]_0\frac{R_a}{\sqrt{1-w^2}}+
    \kappa\varepsilon [w^{J+1}]_\infty\frac{R_a}{\sqrt{1-w^{-2}}}
        -[w^J]D_a .
 \end{aligned} \tag{10}
$$
Here $\Phi_J$ takes the rational moment on $R_a/w$ by partial fractions, with $M^0(-1,J)$ as in [the common formulas, §1](../digits.md). In the Laurent note $B_d,K_d$ mean $\beta_d,\gamma_d$ and its pole cap is our $\ell$. The $x$ term disappears by integrality. If $p>2\ell$, then $Q$ is a polynomial and $\Phi_J(R_a)=\sum_{u\ge0}M^0(u-1,J)[w^u]R_a$. In particular $q_d=t E W^{[d]}$ has degree $p-d$ and
$$
 p^2 M^0(W^{[d]},pJ+a)\equiv [t^a]q_d(t)\, k^+_{J+1}
       \qquad (1\le d\le\ell,\ p>2\ell).                        \tag{P5}
$$

## 4. Paired columns

For $p>2\ell$ the paired and central formulas (11) and (12) in [the common proof, §4](../digits.md) apply, using $a$ for the residue. Here $U_a=0$ when $a<A=B$. The inequality is strict because $D$ can start at $A$.

## 5. Finite checks

Run `python3 -B digits_check.py | diff -u digits.txt -` with assertions enabled in this directory. The [script](digits_check.py) builds rational arrays by the recurrences, compares the two finite sums (P3), and checks $\mathcal B_2(W^{[d]})$ and (P4) on the individual polar terms through $d=75$. The checks modulo $2^{100}$ use a cut at total degree $128$ in $S$ and the first $128$ nonconstant positions for $\mathcal B_2$. For (P4) the omitted terms have valuations at least $u+1-2\log_2(u+32)$ for $u\ge128$ by the estimate in [the common proof, §2](../digits.md), since the tested labels are at most $31$.

The [transcript](digits.txt) records the odd-prime tests separately by $N$. They use all monomial inputs $0\le i<H$ and polar terms $1\le d\le\ell$ at labels $0\le j<L$, with the finite prime lists in the script. They test both contact coefficients separately, and the polar tests reduce $R_a=(A+wB)/(1+w)^\sigma$ by using $W^{[\sigma]}/w=1/w-\sum_{j=1}^\sigma W^{[j]}$. For $p>2\ell$ they also check the paired and central identities wherever their labels occur. The case $N=3,p=151$ has $s_p=\ell$. These tests supply no asymptotic input.

[base]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/digits.md
[moments]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[previous]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/digits.md
