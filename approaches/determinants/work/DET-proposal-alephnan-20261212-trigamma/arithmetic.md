# Primitive arithmetic of the two-pole minors

We use the notation of [the rate check](proof.md). All valuations are normalized by $v_p(p)=1$ and extended to a polynomial by taking the minimum over its coefficients. This valuation is additive on products by reduction modulo $p$ after removing powers of $p$, so it also extends to rational functions. Our goal is
$$
 \log|\lambda_n|=-\sum_p v_p(P_n)\log p
  =(\Lambda(a,b)+o(1))n^2.
 \tag{A1}
$$
The first equality implements primitive normalization, including any content of a nonprincipal minor.

## 1. Initial bounds

Write $e=n-m$, $d=|I\cap J|$ and $k=m-d\le e$. All entry denominators divide $\operatorname{lcm}(1,\ldots,Cn)^2$ for an integer $C$ depending only on the two poles, for all large $n$. Indeed the denominators from either progression before squaring are at most $Cn$, as are the index differences. Choose $C$ also larger than the common denominator $q$. Each entry has coefficient length $O(\log(2n))$. The leading coefficient of $P_n$ is up to sign the determinant $L$ of the constant block with row indices $I\setminus J$ and column indices $J\setminus I$, with empty determinant one. Section 2 of [the proof](proof.md) gives $L\ne0$.

By the prime number theorem the log of this least common multiple is $O(n)$. Thus the reduced numerator and denominator of $L$ each have log absolute size $O(kn)$ by determinant expansion. We get
$$
 \sum_p\max(v_p(P_n),0)\log p\le
 \sum_p\max(v_p(L),0)\log p=O(kn)=o(n^2).
 \tag{A2}
$$
In the other direction $v_p(P_n)\ge-2m\lfloor\log(Cn)/\log p\rfloor$. Primes below $\epsilon n$ therefore cost $O(\epsilon n^2)+o(n^2)$ for each fixed $0<\epsilon<1$. This follows by bounding each prime's contribution by $2n\log(Cn)$ and using the prime number theorem. There is no negative valuation above $Cn$.

## 2. Large prime blocks

Take $\epsilon n\le p\le Cn$ and $n$ sufficiently large depending on $\epsilon$. In particular $p^2>Cn$ and $p\nmid q$. Write $\langle t\rangle$ for the representative in $(0,1]$ modulo one. Put $\theta=\langle ra\rangle$, $\eta=\langle rb\rangle$ for $rp\equiv1\bmod q$. When necessary interchange $(a,s_n)$ with $(b,t_n)$ and negate $X$ so $\theta<\eta$. This only changes signs of coefficients. We abbreviate $s_n,t_n$ by $s,t$ in this local argument.

The first hits of $p$ in the progressions $a+s+i,b+t+i$ occur at
$$
 h_a=p\theta-a-s,\qquad h_b=p\eta-b-t.
$$
They are integers with $0\le h_a<h_b<p$. The ordering holds uniformly since $s,t=o(n)$ and there are finitely many pairs $\theta,\eta$. Neither of the initial prefixes $a,\ldots,a+s-1$ and $b,\ldots,b+t-1$ has a hit.

Group the indices by $i=h+jp$ with $0\le h<p$ and $j\ge0$. Define $e_a=1_{h>h_a}$ and $e_b=1_{h>h_b}$. Up to but excluding this index there are $j+e_a$ hits at the first pole and $j+e_b$ at the second. Each hit value is $p(\theta+\ell)$ or $p(\eta+\ell)$ starting at $\ell=0$. Define
$$
 V_j^{(d')}=H_{j+e_a}^{(d')}(\theta)-H_{j+e_b}^{(d')}(\eta).
$$
The full constant matrix $p^2M(0)$ is integral at $p$. Its reduction splits by $h$. Different residues give zero because the divided difference loses at most one factor $p$ there. Within a residue the reduction is that of the rational symmetric matrix
$$
 B_{jj}=-V_j^{(2)},\qquad
 B_{j\ell}=\frac{V_j^{(1)}-V_\ell^{(1)}}{j-\ell}\quad(j\ne\ell).
 \tag{A3}
$$
Indeed the extra $p$ in the denominator is $i-i'=p(j-\ell)$ with $0<|j-\ell|<p$. The possible states are $00,10,11$ in the order $(e_a,e_b)$.

**Block lemma.** For a full residue, $j=0,\ldots,l-1$ with $l>0$, the only singular case in (A3) over $\mathbb Q$ is a singleton in state $00$.

For the proof set $\delta=\eta-\theta$, $c=T(\theta)-T(\eta)$ and use the matrices $L_A$ in §3 of [the proof](proof.md). The matrix (A3) equals
$$
 L_{\theta+e_a}-L_{\eta+e_b}-c\,\mathrm{Id}.
$$
By the integral in §2, for state $11$ the first difference has kernel
$$
 \frac{(uv)^\theta-(uv)^\eta}{1-uv}\le
 \delta(uv)^{\theta-1/2}.
$$
Here $-\sqrt x\log x\le1-x$ for $0<x\le1$, by $2\sinh(t/2)\ge t$ for $t=-\log x$. For $\theta\ge 1/2$ the operator norm of the matrix is at most $\delta\sum_{j\ge0}(j+1)^{-2}$. Indeed take absolute values in its quadratic form, bound the kernel by $\delta$, integrate the monomials and use Cauchy–Schwarz. For $\theta<1/2$ use the kernel bound $\delta(uv)^{-1/2}$ instead, giving $\delta\sum_{j\ge0}(j+1/2)^{-2}$. The two sums are strictly below $2$ and $6$ respectively by comparison with their tails' integrals. On the other hand
$$
 \frac c\delta\ \ge\ \frac{\theta+\eta}{\theta^2\eta^2}
$$
is at least $2$ in the first range and $6$ in the second. Thus state $11$ is negative definite. State $10$ subtracts from it the positive semidefinite matrix $(1/((\eta+j)(\eta+\ell)))_{j,\ell}$, so it too is negative definite. In state $00$ the principal block $j\ge1$ is state $11$ after reindexing, the top diagonal entry is zero and every other entry of the first row is nonzero, since $V_\ell^{(1)}>0$ for $\ell\ge1$. Its Schur complement is strictly positive when this principal block is nonempty. This proves the lemma.

Only finitely many rational matrices (A3) occur for fixed $\epsilon$ since $l\le 1+1/\epsilon$. All nonzero determinants thus remain nonzero modulo $p$ once $n$ is large enough.

## 3. Exact cost and the effect of omissions

Let $z$ be the number of singular singleton residues in the full matrix. These are precisely the indices
$$
 0\le h<n,\quad h<p,\quad h\ge n-p,\quad h\le h_a.
$$
In particular, uniformly for our primes,
$$
 z=n Z_\theta(p/n)+o(n),\qquad
 Z_\theta(t)=\big[\min(1,\theta t)-(1-t)_+\big]_+,
 \quad x_+=\max(0,x).
 \tag{A4}
$$

Each of these $z$ rows and columns of $p^2M(X)$ allows extraction of a factor $p$. Their intersections are divisible by $p^2$ since the prefixes have no hits there, and any different such indices are distinct modulo $p$. This gives for all the minors
$$
 v_p(P_n)\ \ge\ -2m+2\max(z-e,0)\ \ge\ -2(n-z).
 \tag{A5}
$$
For the full principal determinant equality holds. After these extractions the coefficient of $X^z$ modulo $p$ is the product of the remaining block determinants, nonzero by the lemma. Only the extracted singleton diagonals can supply $X$ modulo $p$.

We prove the converse up to a summable error, allowing independent row and column omissions. Scale the minor to
$$
 W(T)=p^{2m}P_n(T/p^2).
$$
Order the common indices first, simultaneously in the two lists. Up to an overall sign this is
$$
 W(T)=\det
 \begin{pmatrix} B(T)&U\\ V&D\end{pmatrix},
 \qquad B(T)=T\,\mathrm{Id}+B_0,\qquad
 \det D=p^{2k}L.
$$
All blocks are integral at $p$ and $U,V,D$ are constant. Put $\tau=v_p(W)$, so
$$
 0\le\tau\le v_p(\det D)
 \tag{A6}
$$
by the leading coefficient. A bar denotes reduction modulo $p$. The order of $\det\overline{B}(T)$ at zero is at most $z+O_\epsilon(e)$. In fact at most $2e$ residues have changed from their full blocks, each of bounded size. Each remaining nonsingular constant block contributes zero order.

There is a monic polynomial $Q(T)$ of degree bounded in terms of $\epsilon,a,b$ only, integral at $p$, such that $Q(-B_0)$ vanishes modulo $p$. Take the product of characteristic polynomials of the negatives of the finitely many rational block types in (A3), including all their principal restrictions. As before, the primes are large enough to preserve integrality. Polynomial division supplies a matrix polynomial $R$ and an integral constant matrix $E$ with
$$
 B(T)R(T)=Q(T)\,\mathrm{Id}-pE.
$$
Since $\det B(T)$ and $Q(T)$ are monic, $B(T)^{-1}$ and $1/Q(T)$ have integral entries in the valuation ring for rational functions. The geometric expansion gives
$$
 B(T)^{-1}\equiv
 \sum_{j=0}^{\tau}\frac{p^j R(T) E^j}{Q(T)^{j+1}}
 \pmod {p^{\tau+1}}.
$$
Expand the $k$-row Schur complement determinant $\det(D-VB(T)^{-1}U)$ by multilinearity. Every surviving term has sum of its $j$ indices at most $\tau$ and uses at most $k$ denominators $Q^{j+1}$. Hence for an integral polynomial $H$,
$$
 Q^{k+\tau} W\equiv \det B(T)\,H\pmod {p^{\tau+1}}.
 \tag{A7}
$$
This polynomial congruence is coefficientwise by the definition of the valuation. Include any overall sign in $H$. The right side has valuation exactly $\tau$, so $H$ does also. Divide by $p^\tau$ and reduce. Comparing degrees in the resulting nonzero identity, using $\deg W=d$ and $\deg\det\overline B=d$, gives
$$
 \deg\overline{p^{-\tau}H}\le(k+\tau)\deg Q.
$$
Taking orders at zero in the same identity bounds the first nonzero index of $\overline{p^{-\tau}W}$ by $z+O_\epsilon(e+k+\tau)$. If this index is $j$, the corresponding coefficient of $P_n(X)$ has valuation $-2m+2j+\tau$. Together with (A5),
$$
 v_p(P_n)=-2(n-z)+O_\epsilon(e+k+\tau).
 \tag{A8}
$$

This argument charges the accumulated loss from an unmatched minor only once. Indeed (A2) and (A6) give
$$
 \sum_{\epsilon n\le p\le Cn}\tau\log p
 \le 2k\sum_{p\le Cn}\log p
      +\sum_p\max(v_p(L),0)\log p=O(kn)=o(n^2).
$$
The other errors in (A4) and (A8) are uniform $o_\epsilon(n)$ per prime for fixed $\epsilon$, with the $\tau$ term now accounted for.

## 4. Integration over the residue classes

We use the classical prime number theorem in fixed arithmetic progressions, in the normalization $\sum_{p\le x,\ p\equiv c\bmod q}\log p\sim x/\varphi(q)$ for $(c,q)=1$. The [statement in §9, theorem on arithmetic progressions](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33) was checked. Thus with the weights $\log p/n$ the values $p/n$ on each reduced class converge on compact intervals to Lebesgue measure divided by $\varphi(q)$, by subdivision. Inversion permutes the classes. Apply this to (A4), (A8), then let $\epsilon\downarrow0$ using §1. The contribution for one class before averaging is
$$
 2\int_0^\infty(1-Z_\theta(t))\,dt
   =\frac1\theta+\frac{\theta}{1+\theta}.
$$
Indeed $1-Z_\theta$ equals $1$ until $1/(1+\theta)$, then $2-(1+\theta)t$ up to $1$, then $1-\theta t$ up to $1/\theta$ and zero thereafter. Here $\theta$ is the smaller of the two representatives after any interchange. This proves (A1).
