# One prescribed endpoint residue for all algebraic degrees

Put $\lambda=19/12$, $L=\lambda\log(3+\sqrt8)-\log4$, $p=5$, $n=(5^k-1)/2$, and $M=\lfloor\lambda n\rfloor$. Impose only $P(u-1,f(u))=O(u^M)$ in the full centered integral coefficient lattice of bidegree at most $(n,s)$. Let $W(X)=P(0,X)$. The [fixed-prime value-row construction](trace.md) gives a form of $X$-degree at most one with exact constant endpoint $D\equiv1\pmod5$. Multiplying it by any integer polynomial of degree $\le s-1$ proves that every raw endpoint residue through degree $s-1$ occurs. The resulting forms carry no useful archimedean height bound.

## A conditional transcendence criterion

For $j\ge1$ write $t=3^{j-1}$, $m=2t$, $s=m+1$ and prescribe the trinomial
$$
 S_j=X^{2t}+X^t+1\pmod5.
$$
This is $\Phi_{3^j}$ and is irreducible of degree $m$ over $\mathbb F_5$. Its roots have order exactly $3^j$; their Frobenius orbit lengths equal the multiplicative order of 5 modulo $3^j$. Since $5\equiv-1\pmod3$ and $v_3(5^2-1)=1$, that order is $2\cdot3^{j-1}$. Explicitly, cubing $1+3^a u$ with $3\nmid u$, $a\ge1$, increases the valuation of its difference from 1 by exactly one. Raising to a power prime to 3 preserves the valuation. This proves the order formula also for $j=1$.

Every integral $W$ of degree $\le s$ reducing to $S_j$ has no rational factor of any degree $2,\ldots,m-1$. Take the primitive integral part of such a putative factor. A nonconstant reduction would divide an irreducible degree-$m$ polynomial despite its smaller degree. A constant reduction would lose at least two degrees, whereas $W$ loses at most one. If the sole extra **exact** endpoint equation $[X^{s}]W=0$ is imposed, $W$ retains degree $m$ in reduction; in this lattice its primitive part is irreducible over $\mathbb Q$ and degree one is excluded as a factor as well. Interior coefficients of $X^s$ are still allowed. The same multiplying construction proves that $S_j$ is attainable in this lattice.

Take $H_b=\sum_{a=1}^b1/a$ and
$$
 C(\lambda)=\tfrac13+(\lambda-\tfrac12)\log3-\tfrac12\lambda^2\log2,
 \quad c_b=\frac{2\lambda^2 H_b+C(\lambda)}{b+1-\lambda},
 \qquad h_s=2c_{s-1}.
$$
For large fixed $s$, $h_s\asymp \log(s)/s$. The one-value-jet short-form theorem with power bound $s-1$ gives, for all large $n$, a nonzero endpoint form in both lattices with $H(P)\le e^{h_s n}$ before prescribing a residue. Its two rank hypotheses both reduce to $\lambda<s$ in this specialization. [PR #50, Proposition 2, equations (6)–(8)](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md)

Suppose that for unbounded $j$, and for each such **fixed** $j$ for unbounded $k$, the minimum centered height among lifts of $S_j$ in the uncut lattice is $\le e^{h_s n}$. Then $G$ is transcendental. Indeed, if its primitive minimal polynomial $B$ has degree $d\ge2$, choose $j$ with $m>d$ and $d h_s<L$. For every matching form at these fixed parameters, $|W(G)|\le H(P)e^{-Ln+o(n)}$. Its nonzero integer resultant with $B$ would be at most $C_{B,s}H(P)^{d-1}|W(G)|$, by bounding the other $d-1$ conjugate evaluations and the leading coefficient of $B$. For the short witnesses this tends to zero. Thus $B\mid W$, contradicting the modular factor exclusion. Degree one is excluded by the 2026 irrationality theorem for the same real alternating odd-square series. The source scope and statement were checked; this contribution did not rerun the Lean comparator. [OpenAI, *Catalan’s constant is irrational*, 24 September 2026](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) · [Official proof scope and comparator](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/005.md)

With the one extra endpoint equation, the same height hypothesis on that smaller lattice gives a standalone criterion for transcendence: the argument applies also at $d=1$. In either version the height hypothesis is open. The [prescribed-residue dual gap](trace.md) gives an equivalent exponential-rate test up to polynomial factors at each fixed $s$, with $66$ replaced by $s+1$ and, for the smaller lattice, the exact endpoint equation appended to the rational row matrix. In particular a lower bound $\delta_{S_j}\ge e^{-(h_s-\epsilon_s)n}$ for any $\epsilon_s>0$ at the indicated indices suffices. The unrestricted local lifts and the unconditioned short forms are distinct existence theorems.

## Optimal height at the first index in every sufficiently large profile

For every $j\ge4$, set $t=3^{j-1}\ge27$ and take $n=2$, $k=1$, $M=3$. Write
$$
 W=1+X^t+X^{2t},\qquad B=X^{t-17}+X^{t-18}+X^{t-19},\qquad
 P=(1+y)(W+yB).
$$
The coefficient rows are $W,W+B,B$. The two supports are disjoint, so every nonzero coefficient is 1. The actual centered height **equals 1**, the minimum possible for a nonzero integral form. The degree in $X$ is exactly $2t$, so the single extra top endpoint equation also holds. Along the germ the inner factor is $W(f)-B(f)+uB(f)$. Its constant vanishes since $W(1)=B(1)=3$. Its linear coefficient is $54f'(0)+3=0$, using $W'(1)-B'(1)=54$ and $f'(0)=-1/18$. The outer factor is $u$, so $P(y,f)$ vanishes through order two as required. The endpoint is the exact primitive positive-leading polynomial $W$, with coefficients 1 at exponents $0,t,2t$ and zero elsewhere, height 1, length 3 and $1<W(G)<3$. The proof covers all $j\ge4$ and the [replay](replay.py) checks the full three rational Taylor coefficients at $j=4,5,6$.

This reaches the stipulated height for unbounded $j$ at the single index $k=1$. The transcendence criterion requires unbounded $k$ for each of the selected fixed $j$. A subsequent [growing-degree construction](cyclotomic.md) gives height one at every fixed $k$ when $j$ is sufficiently large depending on $k$, and an explicit fixed-profile inequality limits arbitrary height-one lifts. A uniform endpoint estimate also yields a [single-sequence sufficient condition](cyclotomic.md): $s\to\infty$, $s=o(n)$, and $\log H=o(n)$. Further finite certificates meet the prescribed rate at $j=4$, $k=2,3$, and at $j=5$, $k=2$.

## A degree-31 target for the quadratic question

At $s=31$ instead prescribe the degree-30 polynomial
$$
 S=(X^3+X+1)^{10}\pmod5 .
$$
The cubic takes the residues $1,3,1,1,4$ at $0,1,2,3,4$. It is irreducible, hence $S$ has no root in $\mathbb F_{25}$. A primitive quadratic dividing an endpoint lift would either have a nonconstant reduction with a root in $\mathbb F_{25}$ or would lose two degrees while the whole endpoint loses at most one. Both are impossible. All such residues are attainable in the full one-contact lattice by the same degree-one correction. Proposition 2 with $b=1$, $s=31$ gives
$$
 0.6853747<c_{31}<0.6853748<0.7<0.7023609<L/2.
$$
Thus at every sufficiently large index there are matching forms with nonzero endpoint below the required height. The unknown is whether at unbounded selected indices any of the short forms realizes the stated residue. A positive answer would exclude exact degree two for $G$.

The degree 31 is the smallest for which these **particular one-contact arithmetic and analytic sufficient estimates** admit any Taylor ratio and a strictly feasible quadratic height. Put $a=\log(3+\sqrt8)$, $b=\log4$. For $\lambda<2/3$ the real exponent $a\lambda-b$ is negative. For $\lambda\ge2/3$ with $s+1-\lambda>0$, the difference between the norm budget $(a\lambda-b)(s+1-\lambda)/2$ and the cost $2\lambda^2H_s+C(\lambda)$ is the quadratic
$$
 -A_s\lambda^2+B_s\lambda+D_s,\qquad
 A_s=2H_s+(a-\log2)/2,\quad B_s=(s+1)a/2+b/2-\log3,\quad
 D_s=-(s+1)b/2-1/3+(\log3)/2.
$$
For $1\le s\le30$, $A_s>0$ and $B_s^2+4A_s D_s<0$. The [rational replay](replay.py) checks all 30 discriminants, the closest being between $-0.812$ and $-0.810$ at $s=30$. Hence their quadratics are negative even without restricting $\lambda$ to its admissible range. This calculation concerns the published sufficient estimates; it imposes no lower bound on the actual cost of short forms at small degrees.
