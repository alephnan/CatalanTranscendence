# Periodic tails at infinity

## 1. The tails and their expansions

Fix a finite list of data $(s_j,q_j,\alpha_j,w_j)$. Each $s_j$ is a positive integer, $q_j>0$, $\alpha_j\in\mathbb C$, and $w_j=(w_{j,0},\ldots,w_{j,m_j-1})$ is a complex vector extended periodically. For $s_j=1$ require $\sum_{k=0}^{m_j-1}w_{j,k}=0$. Suppose the numbers $m_jq_j$ have a positive common integer multiple $h$. For real $z$ large enough, set

$$
T_j(z)=\sum_{k\ge0}\frac{w_{j,k}}{(z+\alpha_j+kq_j)^{s_j}},
\qquad
a_j(z)=T_j(z+h)-T_j(z)
=-\sum_{0\le k<h/q_j}\frac{w_{j,k}}{(z+\alpha_j+kq_j)^{s_j}}.
\tag{1}
$$

At weight one, each full period contributes $O((z+kq_j)^{-2})$ for large $k$ by the zero sum. This gives ordinary convergence and justifies deleting a finite initial block in (1). With $\Re(z+\alpha_j)>0$ the gamma integral gives

$$
T_j(z)=\int_0^\infty e^{-zt}B_j(t)\,dt,\qquad
B_j(t)=
\frac{t^{s_j-1} e^{-\alpha_j t}}{(s_j-1)!}
\frac{\sum_{k=0}^{m_j-1} w_{j,k} e^{-kq_jt}}{1-e^{-m_jq_jt}}.
\tag{2}
$$

For $s_j=1$, first sum finitely many complete periods in the integral. Their integrand is the right side multiplied by $1-e^{-Nm_jq_jt}$, bounded by one for positive $t$. The zero sum cancels the apparent pole at zero and the exponential gives integrable decay at infinity. Dominated convergence proves (2). For higher weights, absolute convergence suffices.

In every allowed case $B_j$ is holomorphic at zero. Writing $b_{j,n}=[t^n]B_j(t)$, the full Poincaré expansion on the positive real axis is

$$
\widehat T_j(z)=\sum_{n\ge0} n!\, b_{j,n}\,z^{-n-1}.
\tag{3}
$$

Indeed, integrate the first $N$ Taylor terms up to any fixed small $\epsilon>0$. The Taylor remainder contributes $O(z^{-N-1})$, since $\int_0^\infty e^{-zt}t^Ndt=N!z^{-N-1}$. Extending those finitely many term integrals to infinity and truncating (2) at $\epsilon$ each incur exponentially small errors for positive real $z\to\infty$. In particular every $T_j$ tends to zero. All orders and derivatives below concern the variable $z$.

## 2. Which sums of rational forcings have smaller Gevrey order?

Write $t_0=1/z$ and $F=\mathbb C((t_0))$. For $\theta\ge0$ let $K_{\le\theta}$ consist of Laurent series with a finite principal part and coefficients satisfying $|c_n|\le C A^n(n!)^\theta$ for $n\ge0$, for some $C,A>0$. Thus $K_{\le0}$ is the field of convergent Laurent germs. Put $K_{<b}=\bigcup_{0\le\theta<b}K_{\le\theta}$ for $b>0$. Formula (3) gives $\widehat T_j\in K_{\le1}$.

Each $K_{\le\theta}$ is a field. Shifting the starting exponent costs at most a new exponential bound. For power series the coefficients divided by $(n!)^\theta$ have a convergent absolute majorant, and the product of two such majorants bounds the normalized coefficients of the product by $i!j!\le(i+j)!$. If a unit is written $c(1-u)$ with $u(0)=0$, the geometric sum of the majorant for $u$ bounds the reciprocal in a sufficiently small disk. These fields are stable under any convergent coordinate $t_0\mapsto t_0 U(t_0)$ with $U(0)\ne0$. On a small circle of radius $\rho$, the coefficient of $t_0^{N-n}$ in $U^n$ is bounded by $M^n\rho^{-(N-n)}$. Summing $n\le N$ costs at most another exponential times $(N!)^\theta$. The inverse coordinate is also convergent. In particular the shift $\sigma f(z)=f(z+h)$ acts invertibly on each field. Its constants in $F$ are exactly $\mathbb C$. After subtracting a constant if necessary, the term of highest $z$-power $c z^k$ of a nonconstant series has $k\ne0$, giving the nonzero leading term $hkc z^{k-1}$ in the difference.

For each proper rational function $a(z)=\sum_{\alpha,s}c_{\alpha,s}(z+\alpha)^{-s}$, define the *discrete residues* of step $h$ by

$$
\rho_{O,s}(a)=\sum_{\alpha\in O} c_{\alpha,s},
\qquad O\in\mathbb C/h\mathbb Z,\quad s\ge1.
\tag{4}
$$

There are finitely many nonzero entries. The use of $+\alpha$ labels an offset, so its actual pole is $-\alpha$.

**Lemma 1.** For such $a$ the following are equivalent.

1. $a=\sigma f-f$ for some $f\in K_{<1}$.
2. All the numbers in (4) are zero.
3. $a=\sigma R-R$ for a proper rational $R\in\mathbb C(z)$.

*Proof.* The polynomial part of any $f$ in the first condition must be constant because its difference is the polynomial part of $a$. Discard it. On the remaining proper series use the formal Borel transform

$$
\mathcal B\!\left(\sum_{n\ge1}c_nz^{-n}\right)(t)
=\sum_{n\ge1} \frac{c_n}{(n-1)!}t^{n-1}.
$$

This is entire if $f\in K_{<1}$, by the coefficient bound for some fixed $\theta<1$. Termwise binomial expansion gives $\mathcal B(\sigma f)=e^{-ht}\mathcal Bf$ and $\mathcal B((z+\alpha)^{-s})=e^{-\alpha t}t^{s-1}/(s-1)!$. Thus the entire function $\mathcal Ba=(e^{-ht}-1)\mathcal Bf$ vanishes at every $2\pi i k/h$ with $k\ge1$. At those points the expression for $\mathcal Ba$ reads

$$
0=\sum_O \lambda_O^k
  \sum_{s\ge1}\rho_{O,s}(a)\frac{(2\pi i k/h)^{s-1}}{(s-1)!},
\qquad \lambda_O=e^{-2\pi i\alpha_O/h},\quad\alpha_O\in O.
\tag{5}
$$

The nonzero bases $\lambda_O$ are distinct. For polynomials $P_O$ of degree at most $D$, the sequences $\lambda_O^kP_O(k)$ cannot sum to zero unless all $P_O=0$. To isolate one summand, apply $\prod_{O'\ne O}(E-\lambda_{O'})^{D+1}$, where $E$ shifts $k$ by one. It annihilates the other summands and preserves the degree and nonvanishing leading coefficient of a nonzero surviving polynomial. Equation (5) therefore forces (4) to vanish at each order.

Conversely, within one orbit and order write $r_\ell=(z+\alpha_O+\ell h)^{-s}$ and $a=\sum_\ell c_\ell r_\ell$ with finite support and $\sum c_\ell=0$. The finitely supported sequence $d_\ell=-\sum_{j\le\ell}c_j$ satisfies $d_{\ell-1}-d_\ell=c_\ell$. Hence $(\sigma-1)\sum d_\ell r_\ell=a$. Add the proper rational primitives for the finitely many orbit/order pairs. The third condition implies the first directly. $\square$

## 3. Algebraic independence and all rational exceptions

**Lemma 2.** Let $K\subset F$ be a shift-invariant field containing $\mathbb C$. Suppose $\sigma Y_j=Y_j+a_j$ in $F$, with $a_j\in K$. If no nonzero constant linear combination of the $a_j$ belongs to $(\sigma-1)K$, then the $Y_j$ are algebraically independent over $K$.

*Proof.* If there is a relation, choose a monic relation $P\in K[X_1,\ldots,X_r]$ with smallest leading monomial in a graded monomial order. Its degree $D$ is positive. The relation $\sigma(P)(X+a)$, where $\sigma$ acts on coefficients, has the same leading monomial and coefficient. Subtraction gives zero as a polynomial by minimality. Write $P_d$ for its homogeneous part of degree $d$. Degree $D$ shows $P_D=\sigma(P_D)$, so $P_D$ has constant coefficients. Degree $D-1$ then gives

$$
P_{D-1}-\sigma(P_{D-1})=\sum_j a_j\,\partial_{X_j}P_D.
$$

In characteristic zero some partial derivative of $P_D$ is nonzero. A coefficient of one of its nonzero monomials gives a forbidden nonzero constant linear combination of the $a_j$ in $(\sigma-1)K$. $\square$

**Theorem 3.** Form the matrix with column $j$ equal to the vector $(\rho_{O,s}(a_j))_{O,s}$ in (4). If its rank is $r$, then
$\operatorname{trdeg}_{K_{<1}} K_{<1}(\widehat T_1,\ldots,\widehat T_J)=r$. Any $r$ independent columns give independent generators. For every null vector $(c_j)$, the actual combination $\sum_j c_jT_j(z)$ agrees identically on the positive tail with a proper rational function, computable by Lemma 1.

*Proof.* Actual identity (1) passes to formal expansions by (3) and uniqueness. Lemmas 1 and 2 with $K=K_{<1}$ prove independence of any basis of columns. A null vector gives $\sum c_ja_j=(\sigma-1)R$ with $R$ proper rational. The difference $\sum c_jT_j-R$ is $h$-periodic on every sufficiently large positive real $z$ and tends to zero. Taking $z+nh\to\infty$ gives exact equality there. Thus the remaining generators are constant linear combinations of the basis plus proper rational functions. $\square$

**Consequences.** Reduce a rational expression with convergent Laurent coefficients using these exact linear identities. An identically zero denominator makes the expression undefined. Otherwise a reduced expression that depends on a basis variable has formal series in $K_{\le1}\setminus K_{<1}$. Indeed independence over $K_{<1}$ prevents its value from being any element of $K_{<1}$, while field closure gives the upper bound. Every finite-order derivative is included through

$$
\frac{d^\ell}{dz^\ell}T_{s,q,\alpha,w}(z)
=(-1)^\ell(s)_\ell T_{s+\ell,q,\alpha,w}(z).
$$

Derivatives of positive order have locally uniformly absolutely convergent defining series. For a single nonzero periodic vector the orders $s+\ell$ occupy distinct rows in (4); at least one residue at each such order is nonzero since the offsets in one $h$-block are distinct modulo $h$. The tail and all its derivatives are therefore differentially transcendental as a single function in the sense that the formal tail satisfies no algebraic differential equation over $K_{<1}$ for $d/dz$.

A nonzero formal Laurent expansion has a first term $c z^{-k}$ with $c\ne0$. Full real asymptotics and field operations give the same first term in the actual expression. In particular every surviving denominator is nonzero for all sufficiently large positive $z$. If the reduced expression depends on a tail, its values cannot equal a function admitting an integer-power expansion in $K_{<1}$ on **any** unbounded sequence of positive real arguments. A nonzero first coefficient in their difference precludes all sufficiently large equalities. The same exclusion holds for a convergent Puiseux germ on a chosen positive-real branch. Adjoining a root $z^{-1/m}$ is algebraic over the convergent Laurent field and also over $K_{<1}$; algebraic independence survives algebraic extension. A convergent Puiseux series belongs to this extension by separating exponent classes modulo $m$. The first-term argument then uses the common uniformizer. The argument also allows convergent Puiseux coefficients, with the same reduction to independent tail variables.
