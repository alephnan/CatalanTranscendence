# Which finite combinations of shifts can remove the odd denominators?

Fix $d\ge1$, an integer $J\ge0$, and $H_0,\ldots,H_J\in\mathbb Q(x)$. For every integer polynomial $P$ of exact degree $d$ put
$$
 T_n(P)=\sum_{i=0}^J H_i(n)s_{n-i}(P),\qquad
 s_n(P)=u_n^dP(v_n/u_n).
$$
Use the formula whenever $n\ge J$ and all coefficients are defined. Finitely many missing initial or exceptional terms can be set to zero. The choice of any fixed rational values there has no bearing on the theorem.

**Theorem.** Exactly one of the following alternatives holds.

1. The combination annihilates all products $u_n^{d-\ell}v_n^\ell$ for $0\le\ell\le d$ at all sufficiently large $n$.
2. There is an integer $j\ge J$, depending only on $d$ and the $H_i$, such that for every fixed $P\in\mathbb Z[X]$ of exact degree $d$, every sufficiently large odd prime $p$, and **every** $k\ge1$,
   $$
   \nu_p\!\left(T_{(p^k+1)/2+j}(P)\right)=-2dk .
   \tag{7}
   $$

The exceptions among primes may depend on $P,d,H_i,j$ and are independent of $k$. In alternative 2 the common odd denominator $M_N$ through index $N$ has $\liminf N^{-1}\log M_N\ge4d$. For $H_i\in\mathbb Q[x]$ the limit exists and equals $4d$. Thus no fixed linear combination of finitely many shifts with rational functions of the index can suppress the exhibited prime powers while retaining a nonzero tail. This includes polynomial-coefficient differential operators in the generating variable after clearing a finite shift in the index.

## 1. The rational sequence at the half-integers

Use $\alpha,\beta$ from the [original recurrence](asymptotics.md). Define
$$
 t_{-1}=0,\quad t_0=1,\qquad
 t_{j+1}=\alpha(j+1/2)t_j+\beta(j+1/2)t_{j-1}\quad(j\ge0).
$$
We have $t_1=4$, $t_2=109/4$ and $t_3=218$. Every $t_j$, $j\ge0$, is positive. The denominator $D(j+1/2)>0$, $\beta(j+1/2)\ge0$, and the coefficients of $q(j+1/2)$ in increasing powers of $j$ are $288,3024,12704,26624,29344,16192,3520$.

Let $a=(p^k+1)/2$. By (6), $\gamma_{p,k}=p^{2k}v_a\bmod p$ is nonzero, while $p^{2k}v_{a-1}\equiv0$. For each fixed $j\ge0$, at all sufficiently large odd primes, simultaneously for every $k\ge1$,
$$
 p^{2k}v_{a+i}\equiv\gamma_{p,k}t_i\pmod p\qquad(0\le i\le j).
\tag{8}
$$
Indeed, $a+i\equiv i+1/2\bmod p$ and the finitely many rational recurrence coefficients at those half-integers have good reductions after excluding the primes dividing their displayed denominators $D(i+1/2)$ or the powers of two used to clear them. Induction in the unscaled recurrence first gives $p$-integrality after scaling and then the congruence. The pole-free denominators can be chosen for the whole finite window independently of $k$.

The $u_n$ are odd-prime integral. Multiplying $s_{a+i}(P)$ by $p^{2kd}$ kills every term of degree less than $d$ in $v$ modulo $p$. For any fixed $j\ge J$ at which the $H_i(j+1/2)$ are regular, (8) gives
$$
 p^{2kd}T_{a+j}(P)\equiv
 c_d\,\gamma_{p,k}^{\,d}\,E_j\pmod p,\qquad
 E_j=\sum_{i=0}^J H_i(j+1/2)t_{j-i}^{\,d}.
\tag{9}
$$
Thus one fixed nonzero rational $E_j$ proves (7) for all sufficiently large $p$ and all $k$.

## 2. The ratios satisfy no polynomial relation in the index

We show that if $F(x,Y)\in\mathbb Q[x,Y]$ is nonzero, then
$$
 F(j,t_j/t_{j-1})\ne0\quad\text{for arbitrarily large integers }j.
\tag{10}
$$
This is the reason the finite-shift conclusion holds at every degree. An irrational limit alone would not give the argument below.

Set $R_j=t_j/t_{j-1}$ for $j\ge1$. Positivity and the recurrence give $R_{j+1}=\alpha(j+1/2)+\beta(j+1/2)/R_j$. The ratio argument of §1 in the [analytic proof](asymptotics.md) applies verbatim at $j+1/2$, so $R_j\to\lambda=(11+5\sqrt5)/2$.

For each fixed $M\ge0$ there are real constants $b_1,\ldots,b_M$ such that
$$
 R_j=\lambda+b_1j^{-1}+\cdots+b_Mj^{-M}+O(j^{-M-1}).
\tag{11}
$$
To prove this, substitute $A_M(j)=\lambda+\sum_{\ell=1}^M b_\ell j^{-\ell}$ into the ratio recurrence. Both rational coefficient functions are regular at infinity. The constant residual vanishes by $\lambda=11+1/\lambda$. If the residual $A(j+1)-\alpha(j+1/2)-\beta(j+1/2)/A(j)$ has first possible term at $j^{-h}$, adding $b_h j^{-h}$ changes that coefficient by $(1+\lambda^{-2})b_h$. Successively choose $b_h$ to make the residual $O(j^{-M-1})$. Eventually $|\beta(j+1/2)/(A_M(j)R_j)|\le q_0<1$. The exact difference then satisfies
$$
 |R_{j+1}-A_M(j+1)|\le q_0|R_j-A_M(j)|+Cj^{-M-1}.
$$
Iteration proves (11). In the resulting convolution the errors from indices below $j/2$ decay geometrically, and the rest are bounded by $O(j^{-M-1})$ times a convergent geometric sum.

Suppose $F(j,R_j)=0$ eventually. Clear rational coefficients in $F$ and let $b(x)\in\mathbb Z[x]$ be its nonzero leading coefficient in $Y$. A polynomial of $Y$-degree zero cannot vanish at all large integers. In positive $Y$-degree the rational root theorem gives $b(j)R_j\in\mathbb Z$ for every sufficiently large $j$. Write $M=\deg b$. By (11) with this $M$,
$$
 b(j)R_j=B(j)+O(1/j)
$$
for a real polynomial $B$ of degree $M$ with leading coefficient $\lambda\,\mathrm{lc}(b)$. Apply the forward difference $M$ times, interpreting order zero as the identity. The integer sequence on the left tends after differencing to $M!\lambda\,\mathrm{lc}(b)$, an irrational number. A convergent sequence of integers has integer limit. This proves (10) without a specialization theorem.

## 3. A finite symbolic test and a witness for every other combination

With $U,V$ indeterminates write $L_0=U$, $L_1=V$ and construct backwards in $\mathbb Q(x)[U,V]$ by
$$
 L_{i+2}=\frac{L_i-\alpha(x-i-1)L_{i+1}}{\beta(x-i-1)}
 \qquad(0\le i\le J-2).
$$
Thus for a solution $w$ and every sufficiently large index $n$ one has $w_{n-i}=L_i(n;w_n,w_{n-1})$. Form the homogeneous binary polynomial
$$
 B_d(x;U,V)=\sum_{i=0}^J H_i(x)L_i(x;U,V)^d .
$$
If it vanishes identically, substitute $w=u+T v$ for arbitrary $T$. Comparing the coefficients of $T^\ell$ gives alternative 1.

Otherwise $B_d(x;Y,1)$ is nonzero by homogeneity. Replace $x$ by $j+1/2$ and clear the rational-function denominators. Equation (10) shows that $B_d(j+1/2;R_j,1)\ne0$ for arbitrarily large $j$. Avoid the finitely many poles of the backwards transfer at those offsets. Multiplication by $t_{j-1}^d$ gives $E_j\ne0$. Equation (9) gives alternative 2 after also excluding primes dividing the leading coefficient of $P$ and the numerator or denominator of $E_j$. In this case the output cannot vanish eventually, so the alternatives are disjoint. The proof is effective as a decision procedure. Test $B_d=0$ by rational polynomial arithmetic. If the test fails, enumerating regular $j$ until $E_j\ne0$ terminates.

**Corollary on minimal order.** Every $s_n(P)$ for $\deg P=d\ge1$ over $\mathbb Q$ has minimal homogeneous linear recurrence order exactly $d+1$ over $\mathbb Q(n)$. A recurrence of order $J$ uses indices $n$ through $n-J$ and holds eventually. To see this, note that the $L_i$ are pairwise nonproportional over $\mathbb Q(x)$. For indices $n-j<n-i$ at sufficiently large $n$, take a solution equal to $0,1$ at $n-j,n-j+1$. All subsequent values through $n-i$ are positive by the recurrence. The earlier evaluation is a nonzero functional, so the two cannot be proportional. Any $d+1$ of the powers $L_i^d$ are independent by the binary Vandermonde determinant. Explicitly its factors are the pairwise determinants of the linear forms and the nonzero binomial coefficients of order $d$. Therefore an identity $B_d=0$ needs at least $d+2$ distinct shifts, and $d+2$ consecutive powers are dependent in the $(d+1)$-dimensional space of homogeneous binary forms. The dichotomy shows that an eventual annihilator for even one such $P$ is universal. Clearing the fixed coefficient denominators of $P$ gives the rational-coefficient case.

To deduce the common-denominator bound, fix a witnessing $j$. Every good odd prime power $p^k\le 2(N-j)-1$ supplies $p^{2dk}$ in the denominator of some term through $N$. Discarding a fixed finite set of primes changes the logarithm of $D_{2N-1}$ by $O(\log N)$. Shifting its upper limit by $2j$ also changes it by $O_j(\log N)$, since each deleted integer is at most $2N$. Hence
$$
 \log M_N\ge 2d\log (D_{2N-1})_{\rm odd}-O_{P,H}(\log N).
$$
If the $H_i$ are rational polynomials, a single nonzero integer clears their coefficients. Zudilin's bounds then give $M_N\mid C(D_{2N-1})_{\rm odd}^{2d}$ for a fixed integer $C$, allowing for the finitely many initial choices. The two rates follow by the prime number theorem.

## 4. Consequence for arithmetic holonomy

Calegari–Dimitrov–Tang, Theorem 2.8.4, requires $D_nD_{\lfloor n/2\rfloor}a_n\in\mathbb Z$ for every coefficient of the rational power series under study. It also assumes holomorphy on the indicated slit plane and meromorphic continuation along the specified paths. At $n=(p+1)/2+j<p$ for large $p$, their multiplier is a $p$-unit. Equation (7) forces denominator $p^{2d}$ in the reduced $T_n(P)$. The arithmetic hypothesis already fails, including after multiplying all coefficients by one fixed nonzero rational, or replacing $z$ by a fixed nonzero rational multiple of $z$. In the other alternative the resulting series has only finitely many nonzero coefficients. These facts obstruct this application for the entire stated class, independently of the value of $P(G)$. [CDT, arXiv:2408.15403v2, Theorem 2.8.4 and Remark 11.1.17](https://arxiv.org/pdf/2408.15403)

For example, take $d=2$ and $T_n=(2n-1)^4s_n-256s_{n-1}$. At the first two offsets the highest-order residues vanish. The normalized residues with the common factor $c_d\gamma_{p,k}^2$ removed are $0,0,186000$ at offsets $0,1,2$. At offset zero the earlier term vanishes after scaling by (6). Thus even a cancellation lasting two indices leaves a fixed witness at the third.

A rational weight can introduce a pole of its own. For a monic cubic, $T_n=s_n/(2n-1)$ has valuation $-7k$ at $n=(p^k+1)/2$ and $-6k$ one index later for all sufficiently large odd primes. Equation (6) gives the former, and (8) with $t_1=4$ gives the latter. The theorem supplies a regular offset even in this case. Combinations that use an increasing number of shifts or independent approximation sequences are outside its scope.
