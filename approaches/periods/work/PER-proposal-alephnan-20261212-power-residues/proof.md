# A prescribed cutoff for all powers of Catalan's constant

## 1. Rate check

For $G=L(2,\chi_{-4})$ with the primitive odd character modulo
four, the target is to rule out every fixed primitive integer
polynomial $F(X)$ with $F(G)=0$. For a degree parameter $d$,
let $e_d=(0,\ldots,0,1)$ in $d+1$ coordinates indexed from zero.
The [rational diagonal recurrence](endpoints.md) supplies $R_j$
and $F_j$ independently of any hypothetical polynomial.
The [row construction](lattice.md) supplies the size $T$ and
accuracy $\epsilon$, and the [residue tests](parity.md) use
integer output after all corrections.

The forward obstruction has threshold
$8192\epsilon\|F\|_1<1$, with $q$ larger than the leading
coefficient in absolute value. At this threshold $e_d$ is
impossible for every $d\ge\deg F$. In the converse direction
a missing residue produces an integer polynomial of degree at
most $d$. Its coefficient norm and value must pay for all
other roots in an elimination argument. Both directions use
the same explicit finite cutoffs below.

Put $\lambda=\log(729/4)=5.205\ldots$. Uniformly for $N\ge h$,
$$
 \begin{aligned}
   F_h&\asymp (h+1)^{-1/2} e^{-\lambda h},\\
   \epsilon&\asymp (h+1)^{5/2} e^{-\lambda h},\\
   T&\asymp e^{\lambda(N-h)}
                   ((h+1)/(N+1))^{7/2}.
 \end{aligned}                                                       \tag{20}
$$
Indeed the ratio of $F_{j+1}/F_j$ to $4/729$ equals
$(1-1/(2j+2))(1-1/(36(j+1)^2))^{-2}$. Take logarithms and sum
$-1/(2j+2)+O((j+1)^{-2})$. The last two estimates follow from
(8), including the factor between $1/2$ and one from dyadic
rounding. The lattice index is exactly $B_N^{d(d+1)/2}$
with $\log B_N=(66/5+o(1))N$. Equation (12) absorbs the
corrections with constants independent of the degree. Thus
we can work with integral output at the rates (20).

* **Growing degree.** Set $h=d=n$, $q=n+1$, $N=2n^2$.
  By (19) absence produces a primitive $P_n$ with
  $$
    \log\|P_n\|_2\le\lambda n-\tfrac12\log n+O(1),\qquad
    \log|P_n(G)|\le-2\lambda n^2+\lambda n+O(\log n).                 \tag{21}
  $$
  The leading cost in §3 is $2\lambda n^2$. At equality the
  saving $\tfrac12\log n$ in the norm leaves enough room to
  compare an irreducible factor with an earlier index.
* **Degree two.** Set $d=2$, $q=h+1$, $N=\lceil(1+\gamma^2)h\rceil$,
  $\gamma=(1+\sqrt5)/2$. Under absence the upper bounds for
  height and value in (19) have product, with the height
  bound raised to $\gamma^2$, of order
  $h^{1-3\gamma^2/2}=o(1)$. This reaches the constant required
  by the Arbour–Roy criterion at its endpoint exponent.

[Finite controls](controls.md) give three or more sizes for
both scales. These are rates of a test and its converse.
Attaining the required residues at unbounded indices remains
**open**.

## 2. The tests

**Theorem 1 (proved here, attained rung none).** $G$ is
transcendental if and only if for unbounded integers $n\ge2$
the following rational test succeeds. Compute (2) through
$N=2n^2$, and (8) with $h=n$. For some integer $b$ one must have
$$
 \boxed{\begin{gathered}
    |b|\le T,\qquad b\equiv0\pmod{n+1},\\
    \operatorname{dist}(b R_{2n^2}^{\,i},(n+1)\mathbb Z)
                                 \le\epsilon/2\quad(1\le i<n),\\
    \operatorname{dist}(b R_{2n^2}^{\,n}-1,(n+1)\mathbb Z)
                                 \le\epsilon/2 .
 \end{gathered}}                                                     \tag{22}
$$
Equivalently the row test
$e_n\in\mathcal P(n,n,2n^2,n+1)$ from (13) succeeds for
unbounded $n$. At each fixed size, (18) shows that success of
the scalar test implies success of the row test. The converse
below concerns success at unbounded indices.

**Theorem 2 (proved here, attained rung none).** $G$ has
no nonzero rational polynomial of degree at most two vanishing
at it if and only if for unbounded integers $h\ge2$ one has
$$
 \boxed{\quad e_2\in
     \mathcal C(2,h,\lceil(1+\gamma^2)h\rceil,h+1).\quad}            \tag{23}
$$
This is (18) on just $1,G,G^2$. Here too one may use
$\mathcal P$ in place of $\mathcal C$. The conclusion being
tested combines irrationality and exclusion of degree two.

For both statements consider first the consequence of any
fixed primitive minimal polynomial $F$ of degree $t$ with
positive leading coefficient $f_t$. At any tested degree
$d\ge t$, take $P=X^{d-t}F$ in (14). Its coefficient pairing
with $e_d$ is $f_t$, nonzero modulo every $q>f_t$. The left
side of (14) is at most $8192\epsilon\|F\|_1$, eventually
less than one. Thus success at unbounded indices excludes
every such $F$ within the claimed degree range. This works for
both tests since $\mathcal C\subseteq\mathcal P$.

## 3. The converse with growing degree

We give the elimination argument, including its borderline
constants. Compare [Waldschmidt, Recent advances in Diophantine
approximation, Theorem 11](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/miwLangMemorialVolume.pdf#page=13)
for a classical Gel'fond criterion with a different budget.
We do not use that theorem.

Suppose $G$ is transcendental and (22) fails at every sufficiently
large integer $n$. By (19) and (20) there is then a nonzero
primitive integer $P_n$ of degree at most $n$ satisfying (21)
for each such $n$. Its value is nonzero, and it is nonconstant
for large $n$.

For a nonzero polynomial $P=a\prod_{i=1}^k(X-\alpha_i)$ put
$$
    M(P)=|a|\prod_i\max(1,|\alpha_i|),\qquad
    S(P)=\log M(P)+\lambda\deg P.
$$
The size $S$ is additive under multiplication and nonnegative
for integer polynomials. Also $M(P)\le\|P\|_2$. Indeed replace
each factor with $|\alpha_i|>1$ by
$|\alpha_i|(X-1/\overline{\alpha_i})$. This keeps the modulus on
the unit circle and gives leading coefficient of modulus $M(P)$.
Averaging the squared modulus there gives the sum of squared
coefficient moduli by orthogonality.

Factor $P_n$ into primitive irreducible integer polynomials,
with multiplicity. This is possible by rational factorization
and primitivity, since a product of primitive integer polynomials
is primitive by reduction modulo each prime. The total size is
$$
               S(P_n)\le 2\lambda n-\tfrac12\log n+O(1).
$$
By taking a weighted average of the ratios
$-\log |A(G)|/S(A)$ of its factors, choose one factor $A=A_n$
with
$$
             -\log |A(G)|\ \ge\ (n+c\log n)S(A)                     \tag{24}
$$
for all large $n$, where one can take $c=1/(8\lambda)$.
Indeed divide the lower bound
$2\lambda n^2-\lambda n-O(\log n)$ by the upper bound for
$S(P_n)$. The sizes $S(A_n)$ tend to infinity. Bounded size
would give bounded degree and bounded integer coefficients by
$\|A\|_1\le 2^{\deg A}M(A)$. No fixed member of a finite list
can satisfy (24) indefinitely at a transcendental $G$.

**Choose the comparison index from the factor.** Put $s=S(A)$,
$k=\deg A$, and take
$$
             m=\left\lceil s/(2\lambda)+\sqrt{\log s}\right\rceil .
$$
Then $m\to\infty$ and $m<n$ for all sufficiently large $n$
by $s\le S(P_n)$. More importantly,
$$
       S(P_m)\le2\lambda m-\tfrac12\log m+O(1)<s                     \tag{25}
$$
since $2\lambda m-s=O(\sqrt{\log s})$ and
$\log m=\log s+O(1)$. Thus $A$ cannot divide $P_m$ in
$\mathbb Q[X]$. A primitive integer divisor over $\mathbb Q$
would be an integer divisor by the denominator argument in
[the count proof](parity.md). Irreducibility gives
$|\operatorname{Res}(A,P_m)|\ge1$.

**Charge every root.** Let $L=\|P_m\|_1/(1-G)$ and
$v=|P_m(G)|/L$. We have $\log L\le\lambda m+O(1)$ by (21)
and Cauchy–Schwarz. Also $L\ge1$ and $0<v<1$ eventually.
For a root $\alpha$ of $A$ write $R=\max(1,|\alpha|)$,
$x=|\alpha-G|/R\le2$. The difference of powers formula gives
$$
           |P_m(\alpha)|\le L R^m (v+x).
$$
Indeed for $1\le i\le m$ the quotient of
$\alpha^i-G^i$ by $\alpha-G$ has modulus at most
$R^{m-1}/(1-G)$. The resultant of two integer polynomials
is the integer determinant of their Sylvester matrix, with
absolute value $|a|^{\deg P_m}\prod_{A(\alpha)=0}|P_m(\alpha)|$
for $a$ the leading coefficient of $A$. For instance this
product follows by reducing multiplication by $P_m$ modulo
the monic $A/a$ in the Sylvester determinant, then evaluating
at the distinct roots and restoring the leading factors.
Using $\prod x=|A(G)|/M(A)$ and bounding the other terms
in the expansion of $\prod(v+x)$ by $3^k v$ in total, we get
$$
   1\le|\operatorname{Res}(A,P_m)|
     \le M(A)^m L^k
        \left(\frac{|A(G)|}{M(A)}+3^k v\right).                     \tag{26}
$$
The log of the first contribution on the right is at most
$(m-n-c\log n)s+O(k)$ by (24), tending to $-\infty$
since $k\le s/\lambda$. The log of the second is at most
$$
      m s-2\lambda m^2+O(m+k+\log m)
          \le -2\lambda m\sqrt{\log s}+O(m)
          \longrightarrow -\infty
$$
by (21) at $m$ and $k\le2m$. This contradicts (26). Thus (22)
must hold at unbounded $n$ if $G$ is transcendental. The
inclusion in §2 supplies the row statement as well.

## 4. The converse in degree two

If (23) fails for all large $h$, (19) supplies a nonzero
integer polynomial of degree at most two, of height at most
$X_h=480(h+1)/\epsilon$, with absolute value at $G$ at most
$3(h+1)/T$. By (20) the $X_h$ increase eventually to infinity
with successive ratios bounded, and
$$
             \frac{3(h+1)}{T}X_{h+1}^{\gamma^2}
                       =O(h^{1-3\gamma^2/2})\longrightarrow0 .
$$
Here eventual increase follows also from (8) and the exact
ratio in (2). For each sufficiently large **real** $X$ take
$X_h\le X<X_{h+1}$. The polynomial for $h$ has height at most
$X$ and absolute value at $G$ at most $X^{-\gamma^2}/4$.
The [theorem of Arbour and Roy, pp. 97–98, (1)](https://mysite.science.uottawa.ca/droy/papers/arbour-roy_aa_2004.pdf#page=1)
then gives algebraicity of degree at most two. Its source
statement was checked, including the largest-coefficient
height convention, the constant and the all-large-$X$ quantifier.
This proves the remaining direction of Theorem 2.

Both tests have a prescribed finite range at each size.
Neither proof gives unbounded success for the actual recurrence.
The [cutoff exponents](exponents.md) describe a quantitative
version at fixed degree.
