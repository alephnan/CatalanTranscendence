# A fourth quadratic relation on four coordinates

## 1. Rate, theorem and decision

This is a degree-two test for Catalan's constant $G=L(2,\chi_{-4})$ with the primitive odd character modulo four. The target is M3, the rung attained **none**. The rank assertion concerns integer arrays and a fixed real quadratic irrational. A separate argument gives a nonzero leading coefficient for suitable arithmetic inputs without a quadratic hypothesis. Whether the resulting error itself is nonzero for the Catalan inputs remains open. All logs are natural.

Set
$$
 \begin{gathered}
  \delta=1/16,\qquad B=418-\delta,\qquad b=143.8,\\
  d=\frac{86811680099425273}{3071425569111900}+33.5,\qquad
  e=31.75\log 2,\qquad I=d+e.
 \end{gathered}
$$
The rate check has two parts. For a product of two approximation errors to force an exact identity after the trace and congruence tests, the required inequality is
$$
            b<2\delta+2d+e=145.66101411\ldots .                       \tag{1}
$$
At this size, integer counting gives **three** independent tests on four coordinates. To force **four** under the quadratic hypothesis, the elementary bound for the product of successive minima would need $5b>2B-I$. It falls short by $L=2B-I-5b=33.10328\ldots$. We use this shortfall as an upper bound on the total height of three independent quadrics through a point of high degree-two height. The deciding inequality from a secant of a twisted cubic will be
$$
               15b-5B-2L>0 .                                         \tag{2}
$$
The left side is greater than $1.10$. For a separate nonzero coefficient under a linear independence condition, use $b_0=107.45$ with $7b_0>2B-I$ and $4b_0>B$, giving slacks above $.046$ and $11$ respectively. Without any prime conditions, take $b_0=119.42$ and replace $I$ by zero. An alternative without the quadratic hypothesis uses $b_2=128.26$, with $7b_2-(836+d)>.055$ and $2\delta+2d+e-b_2>17.4$. After primitive scaling and for $r$ differing from $2G,2\theta$ the accompanying log size per $N$ is at most $B+b_2-2d-e+o(1)<400.67$, with a positive denominator and a possibly zero error. An unbounded feasibility check for the linear exclusion uses $(B-I)/2>167>128.26$. This warrants the proof. The exact controls in [the transcript](output.txt) use the model scales $D_N=3^{\lfloor dN/\log 3\rfloor}$ and $s_N=\lfloor31.75N\rfloor$, at three sizes. They test the constants, independently of the source of any array or its actual prime products.

**Theorem (proved here).** Let $N$ tend to infinity through any sequence of integers. Let $U,V\in\mathbb Z^4$ and fix a real quadratic irrational $\alpha$, with monic minimum polynomial $F(X)=X^2-rX+\sigma$ over $\mathbb Q$. Suppose
$$
 \begin{aligned}
 \|V\|_\infty&\le \exp((418+o(1))N),&
 \|V-\alpha U\|_\infty&\le \exp((-\delta+o(1))N),\\
 D_N&\mid U_i,& \nu_2(V_i-\theta U_i)&\ge s_N \qquad (1\le i\le4),
 \end{aligned}                                                       \tag{3}
$$
where $D_N$ is a positive odd integer, $\log D_N/N\to d$, $s_N$ is integral with $s_N\log2/N\to e$, and $\theta\in\mathbb Q_2$ is fixed with $\nu_2(\theta)=-1$. Use $\nu_2(2)=1$.

For an integral quadratic form $P$ in four variables write $|P|_1$ for the sum of absolute coefficients in the ten ordinary monomials $z_i z_j$ with $i\le j$. Put
$$
 \begin{aligned}
 Q&=P(U),\qquad W=P(V),\qquad P[U,V]=P(U+V)-P(U)-P(V),\\
 S&=rQ-P[U,V],\qquad T=W-\sigma Q,\\
 P(V-XU)&=QF(X)+SX+T .
 \end{aligned}                                                       \tag{4}
$$
For all sufficiently large $N$ there are at least **four** $\mathbb Q$-linearly independent integral forms with
$$
                 |P|_1\le \exp(bN),\qquad S=T=0 .                     \tag{5}
$$
In particular all four pass the test
$$
                 S=0,\qquad D_N^2\mid\operatorname{den}(\sigma) W,    \tag{6}
$$
where the denominator is positive in lowest terms. If $r\ne2\theta$, every form at this radius passing (6) satisfies (5). If $(D_N,\operatorname{den}(\sigma))=1$, one can use $D_N^2\mid W$ throughout (6).

More generally, on **any finite number of coordinates**, allowed to vary with $N$, satisfying (3) uniformly with the same $D_N,s_N$, the span of (5) in the space of all rational quadratic forms has codimension at most six. Hence so does the span of (6) at this radius.

**Nonzero leading coefficient.** Under (3), either some nonzero integral linear form annihilates both $U,V$ at coefficient $\ell^1$ norm at most $\exp(107.45N)$, or (5) holds for at least one form with $Q\ne0$ at this smaller radius. With just the two real bounds in (3), the alternative holds at log radius $119.42N$. See [the proof and the resulting ratio test](nonzero.md). This conclusion concerns a leading coefficient, leaving the nonzero value problem open.

Even without the quadratic hypothesis, take (3) with any fixed nonzero real target $G$, and any fixed rational $r$. At log norm $128.26N$ one has either a simultaneous linear relation as above, or $S=0$, $D_N^2\mid W$ and $Q\ne0$ for some integral quadratic form. In the second case, if $r\ne 2\theta$ then $W/Q$ approximates $rG-G^2$ to within $\exp(-17N)$. See [the separate lattice argument](nonzero.md#4-a-nonzero-coefficient-without-any-quadratic-hypothesis).

The linear alternative is avoidable in this arithmetic setting. [The sharpness check](nonzero.md#5-sharpness-check-on-the-linear-alternative) constructs four positions for every fixed irrational real target and any prescribed profiles in (3) along an unbounded sequence of indices. Their shortest common linear relation has log rate $(B-I)/2$, the greatest possible. Thus the nonzero $Q$ in (17) occurs at unbounded indices. The construction uses no moment matrix. The controls in the transcript use $\sqrt2$ at sizes $2,5,9$.

**Application and open obligation.** Set $\alpha=G$ hypothetically of degree two. Only (3) is required. In particular these can be four retained coordinates chosen from different pairs in a short family with the prefix profile specified in [the comparison](scope.md). Finding, for every proposed $F$, such arrays at unbounded $N$ with the space spanned by (6) at the indicated radius of dimension at most three would exclude exact degree two. This test needs no assumption on $F(\theta)$ or exception at $r=2\theta$. Constructing or certifying these arrays remains open. In the usual case where the denominators are coprime, the space for (6) is computed using just $r,D_N,U,V$ and the radius.

### Elementary comparison and transfer

For any fixed $r,\sigma\in\mathbb Q$ and arrays with both $U,V$ of log size at most $418N+o(N)$ and the stated odd divisibility, the span of (6) at this radius has dimension at least three, without using a quadratic equation on $\alpha$. Otherwise eight of the ten coefficient axes would be independent modulo that span. Use all combinations of these eight axes with integral coefficients from zero through $\lfloor \exp(bN)/8\rfloor$. Recording $S$ and $\operatorname{den}(\sigma)W\bmod D_N^2$ is injective, since a collision gives a difference in the span. But $\operatorname{den}(r)S$ is an integer multiple of $D_N$ of size at most $\exp((836+b+o(1))N)$. The number of records has log at most $(836+b+d+o(1))N$, and $8b>836+b+d$. Using seven axes instead would need $6b>836+d$, which fails.

Under (3) with $F(\alpha)=0$, form (5) is equivalent within the radius to $P(x)=0$ for $x=V-\alpha U$, by irrationality. Clearly (5) implies (6). Suppose (6) and $r\ne2\theta$. Write $E=V-\theta U$. Then
$$
        (r-2\theta)Q=P[U,E],\qquad QF(\theta)+T=P(E) .
$$
Thus $\nu_2(Q),\nu_2(T)\ge s_N-O(1)$. The integer $\operatorname{den}(\sigma)T$ is divisible by $D_N^2$. If nonzero it has magnitude at least $\exp((2d+e+o(1))N)$ while $|T|=|P(x)|\le \exp((b-2\delta+o(1))N)$, contradicting (1).

The stronger restriction $S=W=0$ by itself does not suggest a witness. In fact $P(V-GU)=G(G-r)Q$ when $S=W=0$, independently of a quadratic equation. If $G(G-r)\ne0$ and $r\ne\theta$, evaluation at $\theta$ also gives $\nu_2(Q)\ge 2s_N-O(1)$. Then $D_N^2\mid Q$ and (3) with $G$ in place of $\alpha$ force $Q=0$ at any fixed log radius per $N$ below $2\delta+2I$, including $167.66$. The rank test (6) retains nonzero $W$.

## 2. Heights and the three small quadrics

For algebraic coordinates use the absolute logarithmic projective height $h$. Concretely, choose a number field containing the coordinates. At each place of $\mathbb Q$ average the logs of the maximum coordinate norms over all embeddings of that field in the corresponding algebraic closure, and sum the averages. Use ordinary complex modulus and $|p|_p=p^{-1}$, with the [absolute values extended to the algebraic closure](scope.md). Field enlargement replicates the embeddings equally. The sum for a nonzero scalar is zero by applying the rational product formula to its norm. This gives invariance under common scaling, nonnegativity by making one coordinate one, and for a primitive integral tuple the log of its largest absolute entry. Polynomial height means coefficient height. In bounded degrees and a fixed number of variables,
$$
                h(fg)=h(f)+h(g)+O(1).
$$
Locally the maximum norms multiply at finite places by reduction after scaling both to norm one. At infinity their ratio is bounded above and away from zero on the compact product of the two unit spheres. We use the same argument for other fixed polynomial maps without common zeros on the indicated unit spheres, checking finite places separately.

Write $y=V-\alpha' U$ for the conjugate vector. Assume $x\ne0$ since otherwise all ten monomials work. Define $H_x=h(x)+h(y)$, and, for independent $x,y$, put
$$
    H_1=h(x\wedge y),\qquad H_2=h(x^{[2]}\wedge y^{[2]}),
    \qquad x^{[2]}=(x_i x_j)_{i\le j}.
$$
All heights in the proof are logs, without division by $N$. We have
$$
 H_x\le BN+o(N),\qquad H_1\le(B-I)N+o(N),\qquad
                       H_2=H_1+H_x+O(1).                             \tag{7}
$$
Indeed, a fixed denominator makes $x,y$ integral at each finite place. The two real sizes in (3) give the first bound. The secant $x\wedge y$ is proportional to $U\wedge V$, whose integral entries have size $\le \exp(BN+o(N))$ by subtracting $\alpha U$ in the second column. Each has divisor $D_N2^{s_N}$ by the odd and dyadic hypotheses. For the last identity, locally the norm of the degree-two wedge is comparable to $\|x\|\|y\|\|x\wedge y\|$, with equality at finite places. Scale both vectors to norm one. A minor on entries $ik,jl$ expands by adding and subtracting $x_jx_k y_i y_l$, giving the upper bound. For the reverse bound choose a unit coordinate $x_i$ and a unit coordinate $y_j$. If $|y_i|<1/2$ at infinity, the minor on $ii,jj$ suffices. At finite places this case works for $|y_i|<1$. Otherwise the minors on $ii,ik$ give $x_i y_i(x_i y_k-x_k y_i)$, controlling the whole first wedge by eliminating its $i$-th coordinate. This proves (7). Also $H_1\le H_x+O(1)$.

The lattice of integer quadrics vanishing at $x$ is the integral orthogonal complement of the rational plane spanned by $x^{[2]},y^{[2]}$ when these vectors are independent. The plane is rational by expansion in $1,\alpha$. Its complement has rank eight and log covolume $H_2+O(1)$. Indeed, an integral basis of a saturated lattice extends to an integral basis of the ambient lattice, so its maximal minors have gcd one. The minors of the orthogonal complement are proportional to the complementary minors with signs by exterior duality, and the Euclidean norm of that primitive tuple equals the covolume. If $x,y$ are dependent, their projective point is rational, the complement has rank nine, and its log covolume is $2h(x)+O(1)=H_x+O(1)$.

In a lattice of fixed rank one can take independent vectors numbering its rank with product of lengths at most a constant times its covolume. Project off a shortest vector of length $l$, which is primitive. The projected lattice has covolume divided by $l$. Each nonzero projected vector lifts with longitudinal component at most $l/2$, so has length at least $\sqrt3 l/2$ and lifts with length at most $2/\sqrt3$ times its own. Induction proves the assertion. Changing to coefficient $\ell^1$ norms costs another fixed factor.

Suppose (5) fails along a subsequence. In rank nine at least six lengths would exceed $\exp(bN)$, impossible by $6b>B$. Hence consider rank eight. Choose the three shortest among the eight vectors just constructed and denote their quadrics by $q_1,q_2,q_3$ and the sum of their log $\ell^1$ norms by $l$. As the other five exceed the radius, (7) gives
$$
 \begin{aligned}
    0\le l&\le H_2-5bN+O(1)\le LN+o(N),\\
    H_1&\ge 5bN+l-H_x-O(1)\ge (5b-B)N+l-o(N).
 \end{aligned}                                                       \tag{8}
$$
Thus $H_1\ge301.06N-o(N)$ and $l\le33.104N+o(N)$. There is no rational linear form of height at most $143N$ vanishing at $x$, since multiplying its primitive representative by the four variables would give four independent forms in (5). The same observation about (5) forbids any four independent rational quadrics of height at most $143N$ through $x$.

## 3. The last inequality

We prove [in the elimination argument](elimination.md) that under (8) and these exclusions the span of $q_1,q_2,q_3$ over $\overline{\mathbb Q}$ must be the quadrics of a twisted cubic. Its common zero set is that cubic, so both conjugate points $x,y$ lie on it. The [local estimate for the secant](secant.md) gives
$$
                     3H_1\le2H_x+5l+O(1).                            \tag{9}
$$
Combining (8) and (9) gives $15bN\le 5H_x+2l+O(1)\le (5B+2L)N+o(N)$, contradicting (2). This proves the theorem.

## 4. Simultaneous arrays

For the generalization let $R_1$ be the rational span of integral linear forms of norm at most $\exp(bN)$ vanishing at $x$. Its codimension is at most four. Otherwise five coordinate axes are independent modulo $R_1$. Restrict $x,y$ to these five coordinates. If independent, the lattice of integral linear forms on them vanishing at $x$ has rank three and log covolume $\le(B-I)N+o(N)$ by the argument for the first exterior product in §2. Since $3b>B-I$, the length-product bound gives a short relation. For a nonzero rational projective point the lattice has rank four and log covolume $\le BN+o(N)$, also sufficient since $4b>B$. The zero point gives a coordinate relation. This proves the codimension claim.

Choose at most four coordinate axes spanning modulo $R_1$. Multiplying each defining short relation of $R_1$ by one coordinate variable retains its norm and produces a member of (5). Thus modulo the span of (5) all quadratic monomials reduce to products of the chosen coordinate variables, by reducing one factor at a time. With at most three variables there are at most six products. With four, the theorem on those four gives four independent relations among the ten. Uniformity follows since a contrary subsequence selects just four or five coordinates per index with the same bounds. No height bound on coefficients of the reductions in the rational quotient is needed.
