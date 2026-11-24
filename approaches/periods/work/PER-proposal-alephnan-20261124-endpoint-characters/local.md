# A fixed-prime endpoint lift at unbounded matching orders

Use $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$, $f(u)=F(u/(2-u))$, $y=u-1$ and $s=65$. Write $\mathcal J_M(P)$ for the pair $P(u-1,f(u)),P_X(u-1,f(u))$ modulo $u^M$. PR #50 asks for bidegree at most $(n,s)$, $M=\lfloor19n/12\rfloor$, and **maximum coefficient in the $y^iX^a$ basis** at most $\exp(7n/10)$. At unbounded indices a nonzero squarefree endpoint $P(0,X)$ at this height would exclude exact degree two for $G=f(1)$. Its proof uses the norm of the value and first derivative at a hypothetical quadratic conjugate. [PR #50, Proposition 2](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md)

## The local construction

**Theorem.** Fix any prime $p\ge5$ and $k\ge1$, and set
$$
 \ell=(p^k-1)/2,\qquad n=2\ell,\quad M=\lfloor19n/12\rfloor,\quad d=p^{2k}=(n+1)^2,\quad g=d f.
$$
Let $A$ be the jet matrix on integer polynomials $Q(y,Z)$ of bidegree $(n,65)$ with the two outputs $Q(y,g)$ and $Q_Z(y,g)$ modulo $u^M$. Write $\Lambda_Q=\ker_{\mathbb Q} A\cap\mathbb Z^{(n+1)66}$. The reduction map
$$
 \Lambda_Q\longrightarrow\mathbb F_p[Z]_{\le65},\qquad Q\longmapsto Q(0,Z)\pmod p
$$
is surjective. For each representative polynomial $W\in\mathbb Z[Z]_{\le65}$ there are in fact $Q\in\Lambda_Q$ and an integer $D\ne0$ with $p\nmid D$, $Q(0,Z)=DW(Z)$; one can insist $D\equiv1\pmod p$. The corresponding *integer* polynomial $P(y,X)=Q(y,dX)$ matches both jets for the original $f$. Its centered height satisfies $H(Q)\le H(P)\le(n+1)^{130}H(Q)$.

**Proof.** In the first $M$ coefficients of the series in $z=u/(2-u)$, every odd denominator base $2j+1$ is less than $p^{k+1}$ since $2M-1<(19/6)p^k<p^{k+1}$. Hence $g$ is $p$-integral through this order. The first coefficient surviving reduction modulo $p$ comes from $j=\ell$, and $z$ has $p$-unit linear coefficient $1/2$. Thus $g\bmod p$ starts with $\alpha u^\ell$, $\alpha=(-1)^\ell2^{-\ell}\ne0$.

We claim the columns with $y$-degree **at most $n-1$** already span the truncated target over $\mathbb Z_{(p)}$. Use the equivalent $u^i Z^a$ input basis (integral unimodular translation) and label each row by $(r,j)$ for $0\le r<M$, $j=0,1$. The entry in column $(i,a)$ is $\binom a j[u^{r-i}]g^{a-j}$ when $a\ge j$ and zero otherwise. Modulo $p$ it vanishes if the row weight $w=r+j\ell$ is less than the column weight $i+a\ell$. At equal weights the entry for $a\ge j$ is $\binom a j\alpha^{a-j}$.

At a row weight $w$ put $q=\lfloor w/\ell\rfloor$. If both rows occur, choose $a=q-1,q$ and $i=w-a\ell$; then $q\ge1$. The two $i$ are between 0 and $2\ell-1$. The two binomial rows $(1,1)$ and $(q-1,q)$ have determinant 1, and their powers of $\alpha$ are row and column units. If only row $j=0$ occurs, it has $w<\ell$ (since $M>\ell$) and we choose $a=q=0$. If only row $j=1$ occurs, choose $a=q$ when $q\le3$, and $a=3$ when $q=4$. In the latter case $\ell\le i<2\ell$. The binomial factor $a$ is a unit in each case. In all cases $q\le4$ since $w\le M-1+\ell< (19/6+1)\ell$. The bound $p\ge5$ covers even the final one-row block. These selected columns are distinct across weights and have $a\le3$. The block triangular minor is a $p$-unit, proving the claim on the original degree-truncated domain. This adapts the pivot idea in PR #50 to a fixed characteristic and arbitrarily deep first surviving pole.

Multiplication by $y=u-1$ on both truncated output polynomials is an integral automorphism (its constant coefficient is a unit). Therefore the jets of $y$ times the selected columns also surject over $\mathbb Z_{(p)}$. To cancel the jets of any integral $W(Z)$ choose such a combination and add it to $W$. The correction has degree at most $n$ in $y$, vanishes at $y=0$, and has $Z$-degree at most three. All coefficients have denominators prime to $p$. Clear them by an integer $D\equiv1\pmod p$, obtainable by multiplying their least common multiple by a modular inverse. This produces $Q$ as stated. The derivative of $Q(y,dX)$ in $X$ supplies only the scalar $d$ in the second jet. The height estimate follows entry by entry in the centered basis.

The proof also gives intervals of indices. With $C_p=\min(65,p-1)$ it suffices that $n\ge2\ell$ and $M=\lfloor19n/12\rfloor\le C_p\ell$. For singleton row 1 with $q>4$ take $a=q$. Then $q\le C_p<p$, no pole of the next $p$-power occurs, and $d\le(n+1)^2$. The disjoint intervals $p^k-1\le n\le(6C_p/19)(p^k-1)$ therefore give a lower logarithmic density $\log(6C_p/19)/\log p>0$ among the positive integers: each contributes $\log(6C_p/19)+o(1)$ to the harmonic sum. On these larger intervals the correction degree is at most $C_p$. Alternatively, at every sufficiently large $n$ take by Bertrand's postulate a prime $n/2<p\le n$ and $k=1$; the two sufficient inequalities then hold. These moving primes tend to infinity. The fixed-prime sequence $n=p^k-1$ is the one used for the quantitative tests below.

For example take $W(Z)=Z^{65}-Z$. Its nonzero roots in characteristic $p$ satisfy $Z^{64}=1$ and have derivative $64\ne0$ for odd $p$. Its zero root is simple as well. Every integral lift of this **residue** has degree 65 and is squarefree over $\mathbb Q$, since the leading coefficient is a unit and the reduced polynomial is separable. Substitution $Z=dX$ preserves squarefreeness in characteristic zero. The reduction certifies the *descaled* endpoint; reducing $P(0,X)$ directly gives only its constant term. This is an unconditional unbounded-index local construction with unrestricted archimedean height.

There is also a smaller quotient for the degree-two question. If $Q(0,0)$ is a unit modulo $p$, then $P(0,X)$ reduces to a nonzero constant. If the square of a primitive quadratic $B$ divides $P(0,X)$ over $\mathbb Q$, Gauss's lemma and reduction force $B\bmod p$ to be a nonzero constant. Thus a short lift of **any nonzero constant coordinate** at unbounded indices rules out every hypothetical quadratic minimal polynomial nonconstant modulo this $p$. An infinite set of such fixed primes would cover every primitive quadratic. A single prime may miss quadratics whose leading and linear coefficients both vanish modulo that prime. A unit constant coordinate alone does not certify squarefreeness in characteristic zero.

## What the index measures

For a fixed $M$, let $B_j$ be the integral image lattice of these rational jet equations on forms of $y$-degree at most $j$ (here $g$ and the variable are fixed as $j$ varies). Let $E_j\subseteq\mathbb Z^{66}$ be the integer endpoint image of the exact kernel at that degree. Splitting a form uniquely as $W(Z)+yS(y,Z)$ gives
$$
 \mathbb Z^{66}/E_j\simeq B_j/(yB_{j-1}).
$$
If both image lattices have full row rank, multiplication by $y$ has determinant $\pm1$ on the rational target, so
$$
 [\mathbb Z^{66}:E_j]=[B_j:B_{j-1}].
$$
In particular, these indices telescope over consecutive full-rank degrees at a fixed matching order. The local unit minor makes the index at $j=n$ a $p$-unit. This identity describes the unrestricted lattice and supplies no coefficient-height bound.

## Why solving for a fixed exact endpoint is insufficient

The displayed lift can impose $Q(0,Z)=D$ exactly using only $Z$-degrees at most three. For these forms $P(0,G)=D$ is a nonzero integer, forcing a large archimedean height. In fact the conformal disk estimate of PR #50, with the coefficient maximum carried as a factor, gives
$$
 1\le |D|\le H(P)\exp(-Ln+o(n)),\qquad L=\tfrac{19}{12}\log(3+\sqrt8)-\log4>1.4047 .
$$
The bound applies with $s$ fixed on the chosen subsequence (take each fixed disk and then its radius tending to one). Thus these exact constant lifts exceed the requested $0.7$ exponent, independently of how one computes them. A residue lift can have a variable endpoint, and the conformal argument gives no such lower bound for its individual value at $G$. The [dual criterion](height.md) treats precisely the shortest residue lifts with the true centered coefficient norm. [PR #50, conformal endpoint estimate](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md)

## A raw reduction at almost all primes in a polynomial interval

For each sufficiently large $n$ the two-row matrix restricted to inputs with $y$-degree at most $n-1$ has full rational rank. This follows from the moving-prime unit minor above, since the scale change and the two output multipliers are invertible over $\mathbb Q$. Set $M=\lfloor19n/12\rfloor$ and use the **unscaled** matrix here. A common integral clearing is
$$
 D_n=2^M\operatorname{lcm}(1,\ldots,2M+1)^{2s},\qquad s=65.
$$
Indeed every original $z$-series monomial uses at most $s$ odd-square denominators from this range, and conversion to $u$ in a term of order $r<M$ costs at most $2^r$. The binomial expansions in $y$ are integral. The prime number theorem gives $\log D_n=O_s(n)$. The original entries have absolute value $\le\exp(O_s(n))$ by expanding the same powers and $(u-1)^i$; even a bound $2^{O_s(n)}(M+1)^{O_s(1)}$ suffices. Choose a nonzero $2M$-row determinant $J_n$ of the cleared restricted matrix. Hadamard gives $\log |J_n|=O_s(n^2)$.

For every prime $q>2M+1$ avoiding $J_n$, this minor makes the raw map onto over $\mathbb Z_{(q)}$. As before multiply by $y$ to obtain corrections with zero endpoint. The *entire* unscaled endpoint space $\mathbb F_q[X]_{\le65}$ is now attainable. Among primes in $[n^3,2n^3]$ the exceptions number at most $O_s(n^2/\log n)$, a relative proportion $O_s(1/n)$ by the prime number theorem. A monic squarefree degree-65 residue can be prescribed on the original full lattice at each such $n$. Cramer's rule also gives $H(P)\le\exp(O_s(n^2))$ for a lift: represent a target with coefficients less than $q$, clear both the matrix and its right hand side by $D_n$, and use the minor solution with denominator $J_n$. The corrected centered columns can be multiplied by $y$ without coefficient growth. After clearing the solution by $|J_n|$, multiply by a positive integer less than $q$ to restore the specified residue. All replacement determinants have the same $O_s(n^2)$ log-height bound. The argument with the fixed-prime rescaled matrix yields the same rough upper bound on that sequence, since $d\le (2n+1)^2$ and the degree remains fixed. This quantitative bound permits much taller lifts than the desired $e^{0.7n}$.
