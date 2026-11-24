# Sparse integer polynomials at Catalan’s constant, with unrestricted exponents

Write $G=\sum_{k\ge0}(-1)^k/(2k+1)^2$. Normalize a nonzero integer polynomial by dividing out its lowest power of $X$. This gives a nonzero integer constant coefficient $a$. The inequalities below concern this normalization. Since $G>0$, they also exclude zeros of the original polynomials at $G$. The constant coefficient can have arbitrary magnitude.

| Positive-degree terms | Maximum absolute coefficient of a positive-degree term | Uniform lower bound for the normalized absolute value |
|---:|---:|---:|
| At most one | $2^{4096}$ | $2^{-4110}$ |
| At most two | $2^{12}$ | $2^{-57}$ |
| At most two | $2^{64}$ | $2^{-164}$ |
| At most three | $2^8$ | $2^{-66}$ |
| At most three | $2^{12}$ | $2^{-79}$ |

In particular, for every integer $n\ge1$, if $G^n$ is rational then its reduced denominator exceeds $2^{4096}$. The complete minimizing binomial for this height is known. Up to overall sign, it is $qX^{1877}-p$ with the [recorded integers](sparse-output.txt). Its absolute value belongs to $[5843972649,5843972650]\cdot2^{-4142}$.

## Binomials

The [project enclosure routine](lattice.py) evaluates the Euler-transformed series with directed integer arithmetic. It supplies integers $0<L<U<S=2^t$ with $L/S\le G\le U/S$. Starting at $l_0=u_0=S$, compute
$$
 l_{n+1}=\lfloor l_n L/S\rfloor,\qquad u_{n+1}=\lceil u_n U/S\rceil.
$$
Both products are nonnegative, so $l_n/S\le G^n\le u_n/S$ by induction. At height $H$, once $2Hu_n\le S$, every later power satisfies $H G^m\le1/2$. This leaves $|a+bG^m|\ge1/2$ for $a\ne0$ and $|b|\le H$.

At an earlier $n$, let $x=l_n/S$ and compute $r_n=\min_{1\le b\le H,\,p\in\mathbb Z}|bl_n-pS|$. Euclidean division applied to $S,l_n$ gives the continued-fraction convergents $p_j/q_j$. Stop at the last with $q_j\le H$ before the next denominator exceeds $H$, or at an exact convergent with denominator at most $H$. Then $r_n=|q_jl_n-p_jS|$. Indeed $(q_j,p_j),(q_{j+1},p_{j+1})$ are an integral basis with alternating signed errors. For $0<b<q_{j+1}$, an integer combination using both with the same sign cannot have first coordinate $b$. Opposite signs give errors adding in absolute value. A multiple of the first vector has error at least its error. The case of an exact convergent is immediate. The replay tracks the Euclidean remainders and successive $q_j$, and uses
$$
 |a+bG^n|\ \ge\ \frac{r_n-H(u_n-l_n)}{S}.                              \tag{1}
$$

At $H=2^{4096}$ the half-unit tail begins at $n=32353$. Among the preceding $32352$ powers the least bound in (1) occurs at $1877$. Taking its actual convergent yields the displayed upper endpoint for that power. The lower bounds for every other power, including the tail, exceed this endpoint. At $1877$ the convergent is primitive and its error $E$ is less than $1/(2H)$. For any nonproportional $p',q'$ with $1\le q'\le H$,
$$
 1\le|qp'-pq'|\le q|q'G^{1877}-p'|+H E.
$$
Since $q\le H$, the other error exceeds $E$. All nontrivial integer multiples give larger errors. This proves the claimed uniqueness.

## A finite reduction by the number of terms

Suppose $P(X)=a+\sum_{j=1}^s b_j X^{e_j}$, where $a\ne0$, $0<e_1<\cdots<e_s$, and $0<|b_j|\le H$. For each $k$, let $m_k>0$ be a certified lower bound at $G$ for the prefix through its first $k$ terms, counting the constant. It can depend on the actual prefix exponents, or be uniform over all such prefixes. One may take $m_1=1$. If $|P(G)|<\epsilon$ for $0<\epsilon<\min m_k$, then
$$
 m_k-\epsilon < H\sum_{j=k}^s G^{e_j}
                 \le H(s-k+1)G^{e_k},\qquad 1\le k\le s.                \tag{2}
$$
This follows by subtracting the omitted terms and applying the triangle inequality. Thus the actual finite tests at the next support size can use separate upper cutoffs for every exponent. This induction requires a positive lower bound at each previous size. It does not supply one at the next size by itself.

When the two omitted terms have exponents $j<k$, the sharper gap test in (2) uses $G^j+G^k$. In terms of their midpoint and separation it equals
$$
 2G^{(j+k)/2}\cosh\big((k-j)\log(1/G)/2\big).
$$
For a fixed $j$ the sum decreases with $k$. The checker compares outward dyadic powers directly and discards the entire remaining range as soon as the gap inequality fails.

## Trinomials and the integral lattice

For $a+bX^i+cX^j$, $0<i<j$, let a lower bound for all normalized binomials at this $H$ be $2^{-k_2}$. The case $2HG^i\le1/2$ gives $|a+bG^i+cG^j|\ge1/2$. The case $HG^j\le2^{-k_2-1}$ gives at least $2^{-k_2-1}$ by deleting the last term. The remaining ordered pairs are finite.

Choose $V=2^E$ and integers $R_i,R_j$ with $|R_e-VG^e|\le1$, verified against both endpoints of the power intervals. Use the integral lattice
$$
 \{(b,c,aV+bR_i+cR_j):a,b,c\in\mathbb Z\}.
$$
Starting from its evident basis, integer row reductions and swaps give a basis $B$. The replay checks $|\det B|=V$. For its successive nonzero leading Gram determinants $D_0=1,D_1,D_2,D_3=V^2$, each $D_h/D_{h-1}$ is a squared Gram–Schmidt length. Every nonzero lattice vector has squared length at least $W=\min_h\lfloor D_h/D_{h-1}\rfloor$, by projecting off the earlier basis vectors at the last nonzero integer coordinate. Consequently
$$
 |a+bG^i+cG^j|\ge
 \frac{\lfloor\sqrt{W-2H^2}\rfloor-2H}{V}                             \tag{3}
$$
whenever the numerator is positive. The replay uses exact integer arithmetic throughout. The choice of reduced basis affects the strength of (3). Its validity follows from the verified basis and Gram minors.

For $H=2^{12}$, $V=2^{76}$, the cutoffs on $i,j$ are 111 and 237, exclusive, and 19,855 ordered pairs are tested. For $H=2^{64}$, $V=2^{232}$, the cutoffs are 522 and 1098 and the checker tests 435,556 pairs. The weakest squared norm lower bound in the latter case is $143613501345210255961187133575130066837410$ at $(4,81)$. [64-bit-height result](sparse-output.txt)

## Four terms

For $a+bX^i+cX^j+dX^k$ with $i<j<k$, the uniform prefix bounds $1,2^{-k_2},2^{-k_3}$ give the three terminal tests
$$
 3HG^i\le\tfrac12,\qquad 2HG^j\le 2^{-k_2-1},\qquad HG^k\le 2^{-k_3-1}.
$$
At each ordered pair $i,j$ in the remaining box, (1) gives an individual lower bound $m_2(i)$ and (3) gives one for $m_3(i,j)$, combined by taking the maximum with $2^{-k_3}$. For a prospective $k$, valid lower bounds for the four-term value include
$$
 1-H(G^i+G^j+G^k),\qquad m_2(i)-H(G^j+G^k),\qquad m_3(i,j)-HG^k .
$$
These all increase as $k$ increases. If any is at least the target $1/V$, the rest of this $k$ range is settled. This is the two-tail gap test (2) using the actual exponent separation.

For each remaining triple, the lattice for the four terms has vectors
$$
 (b,c,d,z)=(b,c,d,\,aV+bR_i+cR_j+dR_k).
$$
The initial basis consists of a reduced basis of the $i,j$ lattice embedded by inserting a zero in the $d$ coordinate, and $(0,0,1,R_k)$. The verifier explicitly checks the determinant of the three-dimensional prefix basis. The four-dimensional covolume is $V$. It computes the Gram matrix of the displayed four-dimensional basis, then uses exact integral shears and row/column exchanges. For a shear $v_k\gets v_k-tv_j$ the new diagonal entry is $g_{kk}-2tg_{kj}+t^2g_{jj}$ and each other entry in row and column $k$ changes by the corresponding bilinear formula.

Write $D_h$ for the leading Gram minor of order $h$. The checker verifies $D_1,D_2,D_3>0$ and $D_4=V^2$ using the determinant identity $D_2D_4=D_3 D_{013}-D_{013,012}^2$. Here $D_{013}$ is the principal minor on indices $0,1,3$, and $D_{013,012}$ uses rows $0,1,3$ and columns $0,1,2$. This identity follows by projecting rows 2 and 3 off the first two and taking their two-dimensional Gram determinant. As before,
$$
 W=\min_{1\le h\le4}\lfloor D_h/D_{h-1}\rfloor
$$
bounds the squared norm of every nonzero lattice vector from below. Under $|P(G)|<1/V$, unit rounding errors would give $|z|<1+3H$, hence $|z|\le3H$ and squared norm at most $12H^2$. Every tested core lattice has $W>12H^2$. One can also use the quantitative lower bound $(\lfloor\sqrt{W-3H^2}\rfloor-3H)/V$, combined with all recorded tail and pruning margins.

At $H=2^8$, the terminal indices for $i,j,k$ are $(84,206,451)$. Of the resulting ordered triples, 1,833,579 require a four-dimensional lattice and 2,600,696 are settled by the individual gap inequalities. At $H=2^{12}$ the indices are $(116,245,553)$, with 4,754,350 lattices and 3,875,710 gap-pruned triples. The smallest certified squared lattice norm in the latter case is $35,817,470,977$ at $(43,89,196)$, compared with $12H^2=201,326,592$. [Four-term records](sparse-output.txt)

## Reproduction and controls

Run `python -B sparse_replay.py` from this project directory. The [replay](sparse_replay.py) imports the existing [dyadic enclosure](lattice.py), generates the inputs at 768 and 8448 bits, compiles [the one-thread checker](sparse.cpp) in a temporary directory, and compares the complete results against the [recorded certificate](sparse-output.txt). It requires Python 3, a C++17 compiler, and GMP with C++ headers. The command `python -B sparse_replay.py --small-only` runs the controls alone. No numerical estimate is used to accept a polynomial or stop an exponent range.

The [controls](sparse_replay.py) check the continued-fraction subroutine against enumeration for all $2\le S\le91$, $1\le A<S$, $1\le H\le33$. They enumerate all possible shorter vectors in 120 small three-coordinate-plus-residue lattices, including degenerate residue columns. A known binomial zero at $2/3$ triggers a failure at exponent one. The checker passes at $17/41$ for height two, consistent with the rational-root theorem. At the isolated positive root of $1-X-X^2-X^{11}$, the prior binomial and trinomial tests pass at height one, and the four-term test detects the planted zero at exactly $(1,2,11)$. Separate directed inequalities verify $1-G-G^2+G^3>0$ and $1-G-G^2-G^3<0$. Both independently powered endpoints at exponent 1877 also recover the same minimizing rational using Python’s bounded-denominator continued fractions and confirm the printed interval. [Exact control output](sparse-output.txt)
