# Prime-index determinants at algebraic arguments

Write $G=L(2,\chi_{-4})$, where $\chi_{-4}$ has values $1,-1$ on the odd classes $1,3\bmod 4$ and vanishes on even integers. An integer polynomial is **primitive** if its coefficients have gcd one. We choose positive leading coefficients and index coefficients in ascending powers. All logarithms are natural.

## 1. The specific determinant inputs

Use Litsey v7's parameters $(n_0,b_0,q_0,g_0,h_0)=(58,9,3,5,3)$ throughout. At index $N=p$ prime put $n=58p$. Equations (2.3)–(2.4) define the rational pencil and (3.5) fixes the integer normalization

$$
\Delta_p(X)=\det(A_p^0+XL_p),\qquad
Q_p(X)=(53p)!\,D_p\Delta_p(X)\in\mathbb Z[X].
$$

Here $D_p>0$ is the denominator constructed in Proposition 3.4. The following are inputs from the paper.

* Lemma 2.1 gives $\deg Q_p\le53p$. In the proof of Proposition 3.6, both $M_p=p^2A_p^0$ and $L_p$ have entries in $\mathbb Z_{(p)}$, the rationals integral at $p$. The reduction of $M_p$ is invertible for every sufficiently large $p$. The reduction uses $p>4H_0=312$ and excludes the primes in the rational base data described in section 2 below. It is the **matrix** statement in that proof that we use.
* Lemma 3.5 gives $\ell^{2j}\mid[X^j]Q_p$ for primes $p<\ell\le2p$ and every $j$, for sufficiently large $p$.
* Theorem 5.1 with Proposition 3.4 and the normalization above gives the bound used in §8(d). With $\rho=278.376313578$ and $\eta=54.68745$, for all sufficiently large $p$,

$$
\sup_{\substack{x\in\mathbb R\\|x-G|\le e^{-\rho p}}}|Q_p(x)|\le e^{-\eta p^2}.
\tag{1}
$$

These statements concern the unshifted real $G$. The analytic estimate is an imported theorem. The finite replay here checks the base matrices. [Litsey v7, §§2, 3, 5 and 8](https://hexagonmath.org/pdf/2610.00187v7)

## 2. Which factors can occur

**Proposition.** For each index prime at which the matrix reduction above holds, each nonconstant primitive factor $F(X)=\sum_{j=0}^d f_j X^j\in\mathbb Z[X]$ of $\Delta_p$ over $\mathbb Q[X]$ satisfies

$$
p\nmid f_0,\qquad p^{2j}\mid f_j\quad(1\le j\le d).
\tag{2}
$$

In particular, the same conditions hold for the primitive representative of the whole determinant. Every root $\beta$ in $\overline{\mathbb Q}_p$ satisfies $v_p(\beta)\le-2$, using $v_p(p)=1$ also in ramified extensions.

**Proof.** Put $T(Y)=\det(M_p+Y L_p)$. This polynomial is integral at $p$ and $T(0)$ is a unit. The identity $p^{2n}\Delta_p(X)=T(p^2X)$ shows that the primitive representative $P(X)$ is a $p$-adic unit scalar times $T(p^2X)$. Indeed the minimum coefficient valuation on each side before applying the scalar is zero. Thus $P(0)$ is a unit and $P(Y/p^2)$ is integral at $p$. Gauss's lemma lets us write $P=FH$ with $H$ integral. Both constant coefficients are units. The minimum coefficient valuation is additive on products of nonzero rational polynomials. To see this, scale the two minima to zero and multiply their nonzero reductions in $\mathbb F_p[Y]$. Each of $F(Y/p^2)$ and $H(Y/p^2)$ has minimum valuation at most zero from its constant, and the sum is zero. Both minima are zero, which proves (2). Finally if $v_p(\beta)>-2$, all nonconstant terms of $T(p^2\beta)$ have positive valuation and its constant term is a unit. This proves the root bound. The boundary can occur for such pencils, for example $1-p^2X$.

**Explicit scope of the matrix check.** For rows $0\le r\le58$ and columns $0\le k<58$, take $B_{r,k}=A_1^0(r,k)$ with successor row 58 as in Proposition 3.6. For $\sigma=0,1,-1$ take the 58 rows $B_r+\sigma B_{r+1}$ and write $b_\sigma$ for their determinant. The exact rational values are in the certificate. The reduced numerator bit lengths of $b_0,b_{+1},b_{-1}$ are $9589,9640,9669$. Clearing all entries of $B$ by their common denominator $D$ gives $D<2^{258}$ and $\max|D B_{r,k}|<2^{326}$. Every denominator of a block determinant divides $D^{58}$. Hence every prime $p>2^{9669}$ meets the base requirements in the proof of Proposition 3.6. This explicit cutoff is for (2) alone. One can test much smaller index primes directly. At $p=997$ every nonzero base entry is a unit and the three block determinants are $32,235,637\bmod 997$. Thus (2) already holds for the determinant of size $57{,}826$ at that particular prime. [Exact data](certificate.json) · [Rational reconstruction](base_matrices.py)

**Corollary.** For each fixed $\alpha\in\overline{\mathbb Q}$ of degree $d\ge1$, let $a_d>0$ lead its primitive minimal polynomial. If $Q_p(\alpha)=0$ at any index covered by (2), then $p^{2d}\mid a_d$. Across all such exceptional indices the product of these $p^{2d}$ still divides $a_d$. In particular $Q_p(\alpha)\ne0$ for every sufficiently large prime, with the threshold allowed to depend on $\alpha$. For an algebraic integer, (2) excludes a root at every covered prime. The conclusion follows because the minimal polynomial divides any rational polynomial vanishing at $\alpha$.

For the actual $G$ this gives $Q_p(G)\ne0$ for every sufficiently large prime in either case. If $G$ is algebraic, apply the corollary. If $G$ is transcendental, the nonzero polynomial $Q_p$ cannot vanish there. The primitive normalization matters here. The integer scalar in (3.5) can add powers of $p$ to the constant coefficient of the published $Q_p$.

## 3. Consequences for the actual small polynomials

Let $B_p=(\prod_{p\le\ell\le2p,\ \ell\ {\rm prime}}\ell)^2$. Equation (2) applies to the primitive representative, so its coefficient divisibilities also hold for its integer multiple $Q_p$. Combining this with Lemma 3.5 at the other primes yields

$$
Q_p(X)=S_p(B_p X),\qquad S_p\in\mathbb Z[X].
\tag{3}
$$

Write $m_p=\deg Q_p$. Equations (1) and (2) imply $m_p\ge1$ eventually, since a nonzero integer constant has absolute value at least one.

**Degree growth.** For $m=m_p$, take the $m$th forward difference on the interval in (1), with step $2e^{-\rho p}/m$. It equals $m!(2e^{-\rho p}/m)^m$ times the leading coefficient, and its absolute value is at most $2^m e^{-\eta p^2}$ by the binomial formula. The leading coefficient has absolute value at least $B_p^m$ by (3). Using $\log(m!)\ge m\log m-m$ gives

$$
\eta p^2 \le m_p(\rho p-\log B_p+1),\qquad
\liminf_{p\to\infty}\frac{m_p}{p}\ge\frac{\eta}{\rho-2}
=0.19787314\ldots
\tag{4}
$$

The limit is over primes. Here $\log B_p=2p+o(p)$ follows from $\vartheta(x)=\sum_{\ell\le x}\log\ell=x+o(x)$, with the sum over primes. Only the limiting form uses the prime number theorem. Degree is unchanged on passing to the primitive representative. [Selberg, 1949, equations (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf)

**A small irreducible factor and a nearby root.** For every sufficiently large prime $p$ there is a primitive irreducible factor $F_p$ of $Q_p$, of degree $d_p\ge1$, with a complex root $\beta_p$ such that

$$
0<|F_p(G)|^{1/d_p}\le e^{-\eta p^2/m_p},\qquad
0<|\beta_p-G|\le B_p^{-1}e^{-\eta p^2/m_p}.
\tag{5}
$$

Factor $S_p$ in $\mathbb Z[Y]$ as an integer content times primitive irreducibles, counted with multiplicity. Its absolute value at $B_pG$ is in $(0,e^{-\eta p^2}]$. By multiplying the factor values, at least one factor $h$ of degree $d$ satisfies $|h(B_p G)|^{1/d}\le e^{-\eta p^2/m_p}$. The substitution $Y=B_pX$ preserves irreducibility over $\mathbb Q$. Dividing $h(B_pX)$ by its content can only decrease its absolute value at $G$. Before that division its absolute leading coefficient is at least $B_p^d$. The product of its $d$ root distances to $G$ is its absolute value at $G$ divided by that absolute leading coefficient. A smallest distance gives (5). Factoring before substitution keeps the gain $B_p^{-1}$ even when the substitution introduces content. Infinitely many distinct factors occur by (2). A degree exclusion still requires control of the value at the other conjugates.

## 4. The missing conjugate estimate

Suppose $G$ has exact degree $t\ge2$, with primitive minimal polynomial $A$ of leading coefficient $a>0$ and complex conjugates $G=\alpha_1,\alpha_2,\ldots,\alpha_t$. Write $C_p$ for the positive content of $Q_p$, and $P_p=\pm Q_p/C_p$ for its positive-leading primitive representative. Section 2 makes $\operatorname{Res}(A,P_p)$ a nonzero integer for every sufficiently large $p$. Hence $|\operatorname{Res}(A,Q_p)|\ge C_p^t$. Combining the product formula with (1) gives

$$
\prod_{j=2}^t |Q_p(\alpha_j)|
\ \ge\ C_p^t a^{-m_p}|Q_p(G)|^{-1}
\ \ge\ C_p^t a^{-53p}e^{\eta p^2}.
\tag{6}
$$

For $t=2$ the other conjugate is $r-G$, with $r\in\mathbb Q$ the trace. A sufficient next target for the actual moment determinants is

$$
\liminf_{p\to\infty}\frac{\log|Q_p(r-G)|-2\log C_p}{p^2}<\eta
$$

for every candidate trace, with the limit taken along primes. This contradicts (6). Even a bound $\liminf_p p^{-2}\log|P_p(r-G)|<\eta$ would suffice since $C_p\ge1$. The [quadratic construction](quadratic-control.md) shows why the four scalar hypotheses in Litsey's Proposition 2.2, even with (2) and irreducibility, leave room for the growth in (6). [DET-0001, integer resultant](../../README.md)
