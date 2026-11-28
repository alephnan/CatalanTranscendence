# Can several endpoints remove the dyadic target from the proof?

If both $G$ and $\eta$ were algebraic, sufficiently accurate simultaneous approximations would contradict the Subspace Theorem. The approach considered here seeks a conclusion about $G$ alone by combining several rational endpoints whose differences are small at 2. The following comparison applies to this method with any fixed number of endpoints. It also applies to other sequences with the same type of common local limits.

## 1. A comparison with the best single real approximation

Let $r\ge2$, let $\xi\in\mathbb R$, and let $S_f$ be a fixed finite set of rational primes. Consider a sequence of $r$-tuples of rationals $R_1,\ldots,R_r$ converging to $\xi$ in each coordinate over the reals, with $e_i=|R_i-\xi|>0$. At each $p\in S_f$ suppose all entries converge to a common $\eta_p\in\mathbb Q_p$. Let $D$ be the least positive common denominator and $x=(D,DR_1,\ldots,DR_r)$. It is primitive: if a prime divided every coordinate, $D$ could be divided by that prime. Its usual maximum-coordinate height is comparable to $D$. Each $v_p(D)$ is eventually bounded because the coordinates converge to a finite $p$-adic value.

Use $X_0,X_i-\xi X_0$ ($1\le i\le r$) over the reals. At each $p$ use any fixed basis of $r+1$ linear forms with algebraic coefficients in $\overline{\mathbb Q}_p$. Assume that any form vanishing at $(1,\eta_p,\ldots,\eta_p)$ has coefficient zero at $X_0$ and coefficients summing to zero on $X_1,\ldots,X_r$. Equivalently it vanishes on the entire plane $(w,z,\ldots,z)$. This hypothesis holds for every algebraic-coefficient basis when $\eta_p$ is transcendental, and for every rational-coefficient basis when $\eta_p$ is irrational. It also holds whenever the actual chosen basis has this property, independently of the arithmetic classification of the target.

Let $P(x)$ be the product of absolute values of all the specified forms, one basis at each place, with $|p|_p=p^{-1}$. For every $\delta>0$, outside a finite union of proper rational hyperplanes of the form $\sum c_iR_i=0,\ \sum c_i=0$, all sufficiently late tuples satisfy
$$
                P(x)\gg_\delta D^{\,2-\delta}\min_i e_i.              \tag{1}
$$
No algebraicity of $\xi$ is a hypothesis of (1). Thus for a fixed $\epsilon>0$, a sequence outside those exceptional hyperplanes with $P(x)<D^{-\epsilon}$ already contains individual reduced fractions $a_i/q_i$ satisfying $q_i^{\,2+\epsilon/3}|R_i-\xi|<1$ at all sufficiently late indices with $D\to\infty$. Take $\delta=\epsilon/3$ and use $q_i\le D$. When $\xi$ is irrational these fractions have unbounded individual denominators because they converge to $\xi$. Roth then gives the desired scalar transcendence conclusion directly.

**Proof.** Pass to a fixed ordering with $e_1=\min e_i$, among finitely many orderings. Put $u_i=D(R_i-R_1)\in\mathbb Z$, $2\le i\le r$. The diagonal-vanishing forms at $p$ are independent algebraic forms on these $r-1$ difference coordinates. Complete them to a basis there. The supplementary evaluations are bounded above over $\mathbb Q_p$, since the $u_i$ are integers. Each original form that does not vanish at the limit is bounded below at $x$, uniformly for late indices, since $v_p(D)$ is bounded. Thus the finite-place part of $P(x)$ bounds below, up to a fixed positive factor, the product of the completed bases on $u$.

At infinity use the $r-1$ coordinate forms on $u$. They satisfy $|u_i|\le2D e_i$. In dimension $r-1\ge2$, the $S$-adic Subspace Theorem at these places implies, outside finitely many proper rational linear subspaces,
$$
 \prod_{i=2}^r |u_i|\
 \prod_{p\in S_f}\prod_{j=1}^{r-1}|M_{j,p}(u)|_p
 \gg_\delta \max(1,\|u\|_\infty)^{-\delta}\gg_\delta D^{-\delta}.
$$
One can apply the theorem to $u/\gcd(u_i)$: multiplying back by the content scales the left by $(g\prod_{p\in S_f}|g|_p)^{r-1}\ge1$. Here $\|u\|_\infty=O(D)$, since all $R_i$ are bounded. For dimension one the same inequality holds with exponent zero by the elementary product formula for a nonzero integer. Pull each exceptional subspace back by the surjective rational difference map and enlarge it to a rational hyperplane in the difference coordinates. The zero vector is included among the exceptions. The finitely many possible first indices give a finite union. Divide by $\prod_{i=2}^r 2De_i$ and multiply by the original archimedean product $D^{r+1}\prod_i e_i$. This proves (1). [Schlickewei's $p$-adic Subspace Theorem in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

The exception records a rational dependence among the differences. A sequence confined to such a hyperplane already meets the exceptional-subspace conclusion of the higher-dimensional theorem on that hyperplane. A lower-dimensional strategy must specify its new forms and verify its own hypotheses. The argument above concerns the displayed real coordinate forms, and gives no bound for general real forms chosen to exploit algebraic relations between different powers of a target.

## 2. One prime with rational forms

At a single finite place with rational local forms there is an effective linear-algebra refinement of the exceptional set, and no loss $D^{-\delta}$. Under the same diagonal-vanishing hypothesis, there exist a finite explicitly constructible list of rational hyperplanes in the difference coordinates and a constant $c>0$ such that, outside the list and for all sufficiently late tuples,
$$
                          P(x)\ge cD^2\min_i e_i .                     \tag{2}
$$
Here “explicitly constructible” refers to the hyperplanes for the fixed local basis. The lower bound for forms with nonzero limiting values can depend on the local limit. For two distinct endpoints and the forms $X_0,X_1,X_2-X_1$, no exceptional difference vector remains, when the common local limit is nonzero. This case is the elementary inequality for the nonzero integer $D(R_2-R_1)$.

For the proof, reorder real errors $e_1\le\cdots\le e_r$. As before complete the vanishing forms on the difference coordinates to a **rational** basis. Order these rows by increasing $p$-adic absolute value of their evaluations, with an arbitrary deterministic rule for ties. Apply ordinary elimination in this row order, each time pivoting at the largest indexed nonzero column left in the current row and eliminating that coordinate from later rows. Rational independence gives every index $2,\ldots,r$ as pivot exactly once. Each resulting row is a rational combination of original rows up to its position. There are finitely many possible matrices from the two orderings. Consequently its value on $u$ has $p$-adic absolute value at most a fixed multiple of the absolute value of the original row in that position. If its pivot is $j$, its real absolute value is at most $C D e_j$ because all its columns have index at most $j$.

Put every resulting row kernel, for every ordering, in the exceptional list. Off the list, clearing the fixed rational row denominator gives a nonzero integer $z$, so $|z|\,|z|_p\ge1$. It follows that the original local absolute value at that position is at least $c_j/(D e_j)$. Multiplication over $j=2,\ldots,r$ proves (2). This proof can be checked in low dimension without invoking the Subspace Theorem.

## 3. Lifting one fraction to all its powers

One can also try actual powers of the **same** rational endpoint, with unrestricted fixed linear forms. Fix $d\ge1$. For $R=a/q$ in lowest terms the homogeneous point
$$
                y=(q^d,q^{d-1}a,\ldots,a^d)
$$
is primitive and has ordinary height $\max(|a|,q)^d$. At each place $v$ a basis of linear forms on $y$ is equivalent to a basis of polynomials of degree at most $d$, evaluated as $q^dP(R)$. Let $K_v$ be the coefficient field at this place and let $e_v=[K_v(\theta_v):K_v]$, taking $e_v=\infty$ for a transcendental target. Suppose $R\to\theta_v$, with distinct values and finite $\theta_v$. For a nonzero fixed polynomial, the absolute value of its leading nonvanishing Taylor coefficient at $\theta_v$ gives
$$
 |P(R)|_v\asymp |R-\theta_v|_v^{\operatorname{ord}_{\theta_v}P}.
$$
The largest possible sum of these orders over a $K_v$-basis is exactly
$$
        M(d,e_v)=\sum_{j\ge1}\max\{d-e_vj+1,0\},\qquad M(d,\infty)=0. \tag{3}
$$
Indeed for finite $e_v$ the subspace of polynomials vanishing to order $j$ consists of the multiples of the $j$-th power of the minimal polynomial $m$, by separability. Its dimension is the summand in (3). At most that many independent basis elements lie in it. Equality is attained by the basis $m(T)^jT^l$ with $0\le l<e_v,\ e_vj+l\le d$. Its elements have distinct degrees and exact orders $j$. If $\theta_v=0$, its degree is one and $l=0$ throughout. For a transcendental target every order is zero.

In particular $M(d,e_v)\le C_d=d(d+1)/2$. For arbitrary fixed bases at infinity and at finitely many primes, and all sufficiently late endpoints,
$$
 \prod_v\prod_{i=0}^{d}|L_{i,v}(y)|_v\gg
 \left(\prod_v |q|_v^2 |R-\theta_v|_v\right)^{C_d}.                   \tag{4}
$$
Thus taking powers of one rational never yields an exponent saving beyond the scalar product, even if every local target is available as an algebraic coefficient. With targets present in the coefficient fields, the bases $1,(T-\theta_v),\ldots,(T-\theta_v)^d$ attain equality in (4). When the finite-place evaluations of all chosen polynomials at the local targets are nonzero, their limiting factors are constants, and the strongest product is bounded below by a constant times $(q^2|R-G|)^{C_d}$ here because the finite-prime parts of $q$ are bounded. This includes every rational-coefficient basis if $\eta$ is transcendental. Using a rational-coefficient polynomial that vanishes at $\eta$ would itself supply an algebraic relation of degree at most $d$ there. Genuinely different rational approximants to $1,G,\ldots,G^d$ need not arise from one fraction and are outside this comparison.

## 4. Implication for this route

For the Wilf–Zeilberger endpoints with all selected rows tending to infinity, the real limit is $G$, the other limit is $\eta$, and $v_2(D)=1$. Calegari's dyadic irrationality theorem and the Euler normalization in PR #62 ensure the diagonal-vanishing hypothesis for rational local forms. For algebraic forms one can check that hypothesis directly on any proposed basis. A new form vanishing at the common local target but nonzero on the diagonal plane would have $a+b\eta=0$ for algebraic $a,b$ with $b\ne0$ and would already identify $\eta$ as algebraic. [Calegari, Theorem 4.2](https://arxiv.org/pdf/math/0408214#page=10) · [Project normalization, PR #62](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/dyadic.md)

**Proposed retirement.** Remove stacking copies of the same scalar approximant with local difference forms from active work as an independent way to prove transcendence of the real $G$. Apply the retirement only to the stated real coordinate forms and diagonal-vanishing finite-place forms, with rational-subspace exceptions treated as above. Primitive scalar Roth savings remain an open option. A proved algebraic local target, different weights with additional relations, and real forms accessing independent powers of $G$ are outside its scope. Historical approximants and source calculations retain their existing evidence status.
