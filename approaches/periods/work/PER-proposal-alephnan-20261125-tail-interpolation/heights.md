# Algebraic arguments approaching zero

The arithmetic of the interpolation argument matters even when the integer cutoff varies independently of that argument. Write $\mathcal H$ for absolute multiplicative Weil height, so $\mathcal H(a/q)=\max(a,q)$ for reduced positive rationals. All series below are ordinary power or Puiseux series with the indicated uniformizer.

**Theorem 1.** Let $V(u)$, defined for positive $u$ tending to zero (possibly just on a subset), admit a full Poincaré expansion

$$
V(u)\sim v_0+A(u),\qquad
A(u)\in uK[[u]],\quad \operatorname{ord}A=s\ge1,
$$

where $K$ is a number field, $v_0\in K$, and the radius of $A$ is zero. Let $H(t)$ be a nonconstant power series convergent near zero with all coefficients in a fixed number field. Suppose $t_i,u_i$ are positive real algebraic numbers tending to zero with $H(t_i)=V(u_i)$, and that $[\mathbb Q(t_i,u_i):\mathbb Q]\le D$ for a fixed $D$. Then

$$
\lim_{i\to\infty}
\frac{\log(\mathcal H(t_i)\mathcal H(u_i))}{\log(1/t_i)}
=+\infty.
\tag{1}
$$

No growth bound on the coefficients of the divergent expansion is assumed.

*Proof.* Continuity gives $H(0)=v_0$. Subtract $v_0$ and write $A(u)=a_su^s+\cdots$, $H(t)-v_0=h_rt^r+\cdots$ with $a_s h_r\ne0$. Along the alleged equalities, $u_i^s/t_i^r\to h_r/a_s$, a positive real. Put $w=t^{1/s}$ on the positive ray. There is a formal expansion

$$
u_i\sim\psi(w_i),\qquad A(\psi(w))=H(w^s)-v_0,
\qquad \psi(w)=c w^r+\cdots,\quad c=(h_r/a_s)^{1/s}>0.
\tag{2}
$$

For the construction, take the formal unit root with constant $1$ in
$B(u)=u(A(u)/(a_su^s))^{1/s}$. Apply its compositional inverse to the convergent root of $(H(w^s)-v_0)/a_s$ with leading term $cw^r$. All coefficients lie in one fixed number field $K'$ obtained by adjoining the original fields and $c$. For asymptotic justification, at each finite order first take the root of $(V(u)-v_0)/(a_su^s)$ near $1$, whose Taylor expansion with remainder composes with the given asymptotic expansion. Then truncate the inverse of $B$, whose tangent is one, and use $u_i\asymp w_i^r$. This gives (2) to every order.

The series $\psi$ has radius zero. Otherwise, use the analytic coordinate $w\mapsto\psi(w)^{1/r}$, chosen with a nonzero derivative at zero, in (2). This would make $A$ itself convergent. Moreover $\psi$ is transcendental over $\mathbb C(w)$. To see the convergence of any algebraic formal power series here, let $P(w,Y)$ be its irreducible polynomial and $k=\operatorname{ord}_w P_Y(w,\psi)$, finite in characteristic zero. Take $N>k$, let $p$ be the truncation of $\psi$ below degree $N$, and put $Y=p+w^N Z$. Taylor expansion around $p$ shows that $P(w,p)$ is divisible by $w^{N+k}$, that $P_Y(w,p)$ has order $k$, and that all terms of degree at least two in $Z$ are divisible by $w^{2N}$. After dividing by $w^{N+k}$ the derivative in $Z$ at zero is nonzero. The analytic implicit function theorem at the constant term of $(\psi-p)/w^N$ now gives convergence of that formal solution.

Let $e=[K':\mathbb Q]$. For an integer $m\ge1$ choose a nonzero $F\in\mathbb Z[X,Y]$ of degree at most $m$ in each variable for which $F(w^s,\psi(w))$ vanishes to order at least $N=\lfloor((m+1)^2-1)/e\rfloor$. Indeed the first $N$ coefficients impose at most $eN<(m+1)^2$ rational linear equations on its coefficients; clear denominators. Transcendence of $\psi$ makes the substituted series nonzero, since $X\mapsto w^s$ is injective on $\mathbb C[X]$. Its first surviving term and (2) imply, for all sufficiently large $i$,

$$
0<|F(t_i,u_i)|\le C_F t_i^{N/s}.
\tag{3}
$$

For $\xi=F(t_i,u_i)\ne0$ the product formula gives $|\xi|\ge \mathcal H(\xi)^{-D}$. The ordinary triangle inequality at archimedean places and the ultrametric inequality at finite places give
$\mathcal H(\xi)\le \|F\|_1\mathcal H(t_i)^m\mathcal H(u_i)^m$, where $\|F\|_1$ is the sum of the absolute integer coefficients. If the quotient in (1) were bounded by $C$ on an infinite subsequence, the resulting lower bound would be
$\|F\|_1^{-D}t_i^{CDm}$. Choosing $m$ large enough that $N/s>CDm$ contradicts (3). $\square$

**Application to an arbitrary integer cutoff.** In Theorem 1 put $u_i=1/b_i$ with arbitrary positive integers $b_i\to\infty$. Then $\mathcal H(u_i)=b_i\asymp t_i^{-r/s}$ by (2). Therefore (1) holds already with $\log \mathcal H(t_i)$ alone in its numerator. For reduced positive rational $t_i=a_i/q_i\to0$, every infinite matching sequence must have $a_i\to\infty$ and

$$
\frac{\log(q_i/a_i)}{\log a_i}\longrightarrow0 .
\tag{4}
$$

Indeed otherwise $\log q_i/\log(q_i/a_i)$ would stay bounded on a subsequence. Equivalently, for every $\epsilon>0$ only finitely many matches can have $q_i\ge a_i^{1+\epsilon}$. This contains the reciprocal-integer case, including for power series with coefficients in any fixed number field. Bounded cutoffs supply at most finitely many samples of a nonconstant germ near zero, by the analytic identity theorem.

Apply this result to the actual Catalan $T(b)$, setting $u=1/(b-1)$ for $b>1$ and $V(u)=T(1+1/u)$. Its full divergent series and exact relation to $G$ at positive odd $b$ are in [the elementary proof](arithmetic.md). The argument applies equally to a rational expression in any one-index family in the [periodic-tail theorem](profiles.md) or [different growth scales](scales.md), provided the pole offsets, steps, periodic entries and Laurent coefficients of the expression lie in a common number field, and the reduced expression depends on a tail. Its expansion is divergent by those theorems and all coefficients lie in that field by the explicit formulas. If the expansion has a pole, it cannot match bounded $H(t)$ near zero. For a bounded divergent expansion, subtract its constant term and use Theorem 1. Different tails may share the same underlying cutoff with the specified shifts or scales. Independent arbitrary cutoffs for several summands would require a different argument.

**Separation at bounded algebraic height.** Fix $D,C>0$. There exist $M>0$ and $\delta>0$, depending on the two functions and these bounds, such that for $0<t,u<\delta$, $[\mathbb Q(t,u):\mathbb Q]\le D$ and $\mathcal H(t)\mathcal H(u)\le t^{-C}$,

$$
|H(t)-V(u)|\ge t^M .
\tag{5}
$$

It suffices to consider $H(0)=v_0$. Otherwise continuity bounds the difference away from zero. If (5) failed for every $M,\delta$, one could choose points $t_i,u_i<1/i$ with error $<t_i^i$. This error is smaller than every fixed power of $t_i$. Leading terms again give $u_i\asymp t_i^{r/s}$ and the asymptotic inversion in (2) is unchanged at every finite order. Equations (2) and (3) in the proof therefore force the same contradiction with the height bound. The exponent asserted here is existential. Formula (3) in [the elementary argument](arithmetic.md) gives a computable exponent from the rational Taylor and Euler coefficients in the reciprocal-integer Catalan case.

Chudnovsky's extension to rational arguments permits sufficient conditions of the form $q>c_1|a|^{c_2}$ for constants depending on the functions. Formula (4) rules out every matching family satisfying a fixed exponent $c_2>1$ in this condition and all bounded-numerator families. A larger published specialization regime remains available. Calegari–Dimitrov–Tang, Remark 15.1.5, records the range $0<a/q<c_1\exp(-c_2\sqrt{\log q\,\log\log q})$ from the quantitative theory. The bound (4) allows arguments in this stretched-exponential range. For instance magnitudes $\log(q/a)\asymp(\log q)^{2/3}$ meet every fixed power obstruction here and asymptotically meet the quoted smallness condition for any fixed constants. They are candidate magnitudes only; this package supplies no exact match there. A proof using auxiliary degrees growing with $q$ would need uniform control of the first nonzero substituted coefficient or a way to ensure nonzero evaluations by a resultant. The fixed-degree linear algebra in (3) supplies neither estimate. [Calegari–Dimitrov–Tang, §15.1, p. 191](https://math.uchicago.edu/~fcale/papers/L2chi.pdf#page=191)
