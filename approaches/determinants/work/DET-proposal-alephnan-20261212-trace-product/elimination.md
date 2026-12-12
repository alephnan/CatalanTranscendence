# Three independent quadrics through the conjugate pair

Use [the proof](proof.md) through (8), with $K=\mathbb Q(\alpha)$. We work over $k=\overline{\mathbb Q}$ inside $\mathbb C$, using algebraic points throughout. We have independent integral quadrics $q_1,q_2,q_3$ through $x,y$, with sum $l$ of log coefficient norms satisfying
$$
     l\le 33.104N+o(N),\qquad
     H_x\ge H_1-O(1)\ge 301.06N-o(N).
$$
In particular $h(x)=H_x/2$ by conjugation. A rational hyperplane of height at most $143N$ through $x$, or four independent rational quadrics of height at most $143N$ through $x$, are excluded. We show that the common zeros of the three quadrics form a twisted cubic, a projective change of coordinates of $(s^3,s^2t,st^2,t^3)$.

We use finite decompositions of algebraic sets into irreducible closed sets. To recall the elementary reason, ascending chains of polynomial ideals stabilize. With a graded monomial order the leading monomial ideals are finitely generated, since in fixed dimension every infinite sequence of exponent vectors has an infinite coordinatewise nondecreasing subsequence by successive extraction. Taking finitely many polynomials for generators of the leading ideal and cancelling leading terms gives finite generation of the ideal, and applying this to a union proves stabilization. Thus descending chains of closed sets stabilize, by their vanishing ideals. Splitting a reducible closed set into two proper closed subsets now gives a finite decomposition, since an infinite binary splitting tree would have an infinite branch. We use only that an irreducible set contained in a finite union of closed sets is contained in one member, and that its homogeneous coordinate ring has no zero divisors.

## 1. Two coprime equations and the line test

If the three equations have a common factor, it must be a linear form. Its uniqueness up to scalars makes it rational up to scaling, as is seen by normalizing a nonzero coefficient to one and using conjugation over $\mathbb Q$. Factoring one equation then gives a rational linear form of height $\le l+O(1)$ through $x$, by the product estimate of proof §2. Exclude this case.

Take
$$
       f_1=q_1,\qquad f_2=q_2+c q_3,\qquad f_3=q_3
$$
with $c$ one of $0,1,2$ making the first two coprime. Each distinct irreducible factor of $q_1$ excludes at most one $c$. Thus the sum of the first two log norms is at most $l+O(1)$.

For two variable columns $A,B$ put
$$
      R(A,B)=\operatorname{Res}_{s,t}
                (f_1(sA+tB),f_2(sA+tB)).
$$
Use the determinant of the four binary cubics obtained by multiplying each binary quadratic by $s,t$. It vanishes exactly for a common projective zero, by the elementary syzygy criterion for two binary quadratics, including a zero equation. It is nonzero as a polynomial. Indeed $f_i(A+tB)$ are coprime in $k[A,B,t]$ by a polynomial change of variables and hence over $k(A,B)[t]$ by clearing primitive factors. The leading terms $f_i(B)$ are nonzero. By expansion,
$$
                             h(R)\le 2l+O(1).                          \tag{E1}
$$

Any line in the intersection of $f_1,f_2$, defined by independent linear forms $u,v$, gives a factor
$$
                          u(A)v(B)-u(B)v(A)
$$
of $R$. For instance change coordinates so $u,v$ are the first two, set the two projected columns proportional and use the common zero at their cancelling combination. Division over the fraction field of the other coordinates and primitivity then give the claimed factor, the two-by-two determinant being irreducible. Hence there are finitely many such lines and each has Plücker height $\le 2l+O(1)$ by (E1) and the product estimate.

If $x$ lies on two distinct such lines, then $h(x)\le4l+O(1)$, impossible. Indeed contracting the first line's Plücker vector by a hyperplane through the other line that misses some point of the first recovers the intersection. One may take that hyperplane from the rows of the second line's dual Plücker matrix, so the bound follows by bilinearity. Here the primal and dual Plücker coordinates differ by complementary indices and signs. If exactly one line through $x$ occurs, its uniqueness gives a line defined over $K$ by the conjugation argument. If rational, again a row gives a forbidden hyperplane. Otherwise take the two independent defining forms from the dual Plücker matrix with common normalization of that matrix, and the conjugates of the two forms. The four products using one form and one conjugated form are independent. For disjoint two-dimensional spaces of forms this follows by choosing a basis from both, and if their intersection is one-dimensional the products in suitable bases are $a^2,ab,ac,bc$. They vanish on both lines.

For the height after descent, normalize one nonzero Plücker coordinate to one. At each place bound all product coefficients by the product of the norms of the two normalized Plücker tuples, up to a fixed constant at infinity. The bound also works for the conjugated products. Take the traces to $\mathbb Q$ of the products and of their multiples by $\alpha$. This costs a bounded additive height, as the normalized tuples have norms at least one. These rational quadrics span the four products after scalar extension, by the invertible two-by-two trace calculation. Four independent ones have heights $\le4l+O(1)<143N$ eventually, impossible. Thus $x$ lies on no such line.

## 2. Infinite components

Write $Z$ for the common zero set of the three equations. An infinite component through $x$ contained in a line would force the full line into $Z$ by restriction of the polynomials to that line, excluded by §1. Suppose an infinite irreducible component containing $x$ lies in a plane $H$ but in no line. The restrictions of the quadrics to that plane are proportional to a single irreducible conic. Indeed nonzero restrictions must be irreducible since a pair of lines cannot contain that component. Two coprime ternary homogeneous polynomials have only finitely many common projective zeros. One can see this on each affine chart by eliminating each of the two variables in turn by the univariate Euclidean algorithm over the other variable's fraction field, then clearing denominators to get nonzero univariate equations. All restrictions cannot vanish since that gives a common factor.

There is only one such plane, even accounting for components away from $x$. Two planes each give a two-dimensional subspace of the three equations divisible by their respective linear forms. If the planes differ, a quadric of the first subspace is a product of two linear forms and can only restrict to zero on the second plane, since that plane has only irreducible nonzero restrictions. But the two-dimensional subspace cannot all be multiples of the product of the two plane equations. Thus $H$ is rational by uniqueness.

To bound its height, take the symmetric matrix of $\sum u_i q_i$. Some three-row minor is a nonzero polynomial in $u$, since an irreducible conic has rank three. This polynomial has height at most $3l+O(1)$. It vanishes on the two-dimensional subspace just described, since a product of linear forms has rank at most two. The linear equation of that subspace is a rational factor of height at most $3l+O(1)$. Using two coordinates of that equation to choose a nonzero rational vector in the subspace gives a quadric of height $\le4l+O(1)$ divisible by the plane equation. Hence this equation has height $\le4l+O(1)$, again impossible.

If instead an irreducible component $C$ spans projective three-space, let $V_1$ be the four-dimensional space of restricted linear forms. The span $V_1^2$ of products has dimension at most seven by the three quadrics. Let $w_1,w_2$ be a basis of the two-dimensional subspace of forms vanishing at two distinct points of $C$. Evaluation at those two points gives two independent conditions on $V_1^2$ by squaring separating forms. Thus
$$
             \dim(w_1 V_1+w_2 V_1)\le5 .
$$
In the fraction field of the homogeneous coordinate ring, put $t=w_2/w_1$. It is nonconstant, hence transcendental over $k$, and $\dim(V_1+tV_1)\le5$. Imposing $v,tv,\ldots,t^jv\in V_1$ on $v\in V_1$ loses at most one dimension at each step. Indeed on the previous subspace $t^jv$ lies in $t V_1$, whose image modulo $V_1$ has dimension at most one. A nonzero $v$ therefore gives a basis $v,tv,t^2v,t^3v$ of $V_1$. Their products span seven dimensions. In these coordinates the three equations are precisely the span of the three model quadrics in [the secant proof](secant.md), as is seen by substituting these powers. This proves the desired conclusion whenever $x$ lies on an infinite component.

## 3. Isolated points and a projection of high height

Suppose now $x$ lies only on a singleton component. No sequence of other points of $Z$ can converge to $x$ in the complex topology, because all the other finitely many components are closed there relative to the algebraic points. We will obtain a nonzero integer polynomial of coefficient height at most $9l+o(N)$ vanishing at a quadratic number whose minimum polynomial has height $\ge H_x-o(N)$.

Take a primitive integral multiple $M$ of the rational quadratic form
$$
                        a\longmapsto (a x)(a y)
$$
on row vectors. Then $h(M)=H_x+O(1)$ by the product estimate. Choose an integral row $a$ of bounded size with $|M(a)|\gg\exp(H_x)$ by evaluating on the axes and their pair sums. We will take an integral row $b_0$ of size $\exp(o(N))$, put $t_0=(b_0 x)/(a x)$ and use the planes
$$
                           (b_0-ta)z=0 .                               \tag{E2}
$$
We can arrange all three conditions below.
* The ratio $t_0$ has degree two.
* Its primitive minimum polynomial has height at least $H_x-o(N)$.
* In the plane for $t_0$ there is a line missing the intersection of $f_1,f_2$.

For the first condition exclude a proper linear equation on $b_0$ by independence of $x,y$. For the last, the plane for $t_0$ ranges over all planes through $x$ as $b_0$ varies over $k^4$ since $a x\ne0$. A generic line misses the intersection by (E1), and spanning it with $x$ gives a suitable plane. The condition includes a nonempty polynomial open set of bounded degree in $b_0$. Explicitly, choose a chart with one nonzero coefficient of $b_0-t_0a$ and solve for that coordinate with denominators cleared, parameterizing this plane by three variables. Restrict $R$ on two variable columns of that parameterization. A nonzero coefficient at a suitable plane stays nonzero on a polynomial open set, with the chart condition included.

For the height take $b_0$ uniform in a four-dimensional integer box with side $\lfloor\exp(\sqrt N)\rfloor=L_0$. The exceptional polynomial conditions have probability $O(1/L_0)$ by the univariate root bound applied successively. The minimum polynomial is proportional to $M(b_0-ta)$, with leading coefficient $M(a)$. Its content divides $\gcd(M(a),M(b_0))$, whose expected log is $o(N)$. Here are details. For each prime $p\mid M(a)$, some axis or pair sum $d_0$ has $M(d_0)$ a unit at $p$, by primitivity. Partition the box into at most $O(L_0^3)$ lines of lattice points parallel to $d_0$. Along each, $M$ is a univariate quadratic with unit leading coefficient. If divisible by $p^j$ at an integer, that integer is at $p$-adic distance at most $p^{-j/2}$ from one of the two roots. Thus at most two residue classes modulo $p^{\lceil j/2\rceil}$ occur. The probability is $O(p^{-\lceil j/2\rceil}+1/L_0)$. Summing over prime powers dividing $M(a)$ bounds the expected log by
$$
        O\left(\sum_{p\mid M(a)}\frac{\log p}{p-1}
                   +\frac{\log |M(a)|}{L_0}\right)=o(N),
$$
by splitting at an arbitrarily large fixed prime bound and using $\log |M(a)|=O(N)$. The same expectation bound holds conditioned on the two polynomial open conditions, which proves simultaneous existence.

## 4. A small eliminant allowing other components

In the chart chosen above parameterize (E2) by $z=C(t)(X,Y,Z_0)^{\mathsf T}$ with a four-by-three integer matrix, linear in $t$ with coefficients $\exp(o(N))$, of rank three near $t_0$. Choose the chart so $Z_0=0$ is a line missing the first two equations' simultaneous zeros at $t_0$. This last change can use a bounded integral change of the three variables since $R$ restricted to two columns is a nonzero polynomial of bounded degree, so a bounded integral choice makes it nonzero and can be completed to a basis over $\mathbb Q$. Write $g_i$ for the substituted ternary quadrics. The leading binary parts $g_1(X,Y,0),g_2(X,Y,0)$ are coprime near $t_0$.

The affine algebra obtained at $Z_0=1$ by quotienting by $g_1,g_2$ has dimension four with basis $1,X,Y,m$, where $m$ is one quadratic monomial independent of the two leading binary parts. Use the same $m$ near $t_0$. Indeed the leading ideal is generated by these two parts. Any cancellation of leading terms in a combination is a multiple of the elementary syzygy of the two coprime parts, so subtracting the corresponding syzygy of the actual equations lowers the maximum degree until cancellation stops. The binary quadratics span two dimensions at degree two, and their four linear multiples span all cubics by coprimality. This gives the asserted basis. The calculation also shows that the multiplication matrices in that basis depend continuously on complex $t$ near $t_0$, using only fixed nonsingular linear systems.

Use the following determinant in degree four of the three homogeneous variables, of dimension fifteen. Take the six monomial multiples of $g_1$ and five of the six monomial multiples of $g_2$ by quadratics, choosing eleven independent columns at $t_0$. This is possible since their only dependence comes from $(g_2,-g_1)$ by coprimality. For the last four columns take
$$
           (g_3+\epsilon Z_0^2)\,(Z_0^2,\ X Z_0,\ Y Z_0,\ m).
$$
The determinant $D(t,\epsilon)$ is a polynomial over $\mathbb Z$. Near $t_0$ it equals a continuous nonvanishing factor independent of $\epsilon$ times the determinant of multiplication by $g_3+\epsilon$ in the affine algebra. Indeed dehomogenization followed by passage to that algebra maps the homogeneous quartics onto the four basis elements, and the eleven columns span its kernel by dimension. Using the four lifted basis elements multiplied by $Z_0^2$ gives the nonzero leading coefficient of $\epsilon^4$.

For clarity, the affine multiplication determinant is the product of $\epsilon+g_3$ at the four simultaneous roots of $g_1,g_2$, counted with positive multiplicities. Commuting multiplication matrices over $\mathbb C$ are simultaneously triangularizable, by passing to a common eigenvector and inducting on the quotient. Each joint diagonal defines a point satisfying the equations. Conversely every root gives a joint eigenvector in the dual by evaluation, and occurs among the diagonals, as one sees by taking a linear combination separating the finitely many points. There are finitely many since each coordinate is an eigenvalue.

Let $\epsilon^j$ be the lowest power with a coefficient polynomial $D_j(t)$ not identically zero. We claim $D_j(t_0)=0$. Take algebraic $t\ne t_0$ tending to $t_0$ and avoiding the roots of $D_j$. At such $t$ exactly $j$ diagonal points counted with multiplicities have $g_3=0$. None of those points can approach the point corresponding to $x$, since then (E2) would give other algebraic points of $Z$ tending to $x$. Here $x$ itself lies in no other plane (E2) because $a x\ne0$. At least one diagonal point does approach that point along a subsequence. Indeed all coordinates are bounded by continuity of the multiplication matrices, so pass to a subsequence on which all four points converge. The limits satisfy the first two equations at $t_0$. The characteristic polynomial of a linear combination separating the points at $t_0$ converges coefficientwise, so its limiting roots include the value at $x$. All diagonal points for algebraic $t$ are algebraic by the matrix formulas. Thus one of the remaining $4-j$ factors has $g_3$ tending to zero, and the others stay bounded. The product description proves the claim.

Finally $D_j$ has bounded degree and
$$
            h(D_j)\le 9l+o(N).
$$
In the determinant expansion the six columns for $f_1$ cost six times its log norm, the five for $f_2$ cost at most five times the greater log norm of $q_2,q_3$ plus $O(1)$, and the four for $f_3$ cost at most four times the log norm of $q_3$. All substitutions together cost $o(N)$. The primitive minimum polynomial of $t_0$ divides $D_j$, hence has height at most $9l+o(N)$ by the product estimate. This contradicts §3 since $9\cdot33.104<301.06$. The isolated case is impossible, completing the proof.
