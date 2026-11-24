# The arithmetic cost of matching several derivatives

Use the notation of [the direct matching theorem](matched.md). Set $b=k+1$, $c=s-k$ and assume $s>k\ge0$. In this note $r$ labels a Taylor coefficient, $j=0,\ldots,k$ labels a divided derivative, and $i,a$ label the degree of a column monomial $u^iX^a$. The matching map takes the first $M$ Taylor coefficients in each of the $b$ series $P^{[j]}(u-1,f(u))$. Its image is unchanged over the integers if the input basis $u^iX^a$ is replaced by $(u-1)^iX^a$, a unimodular change.

**Proposition 1.** Enlarge the coefficient degree to $i<M$. Let $D$ be the least common multiple of the reduced denominators of all maximal $bM$-minors of this enlarged rational matrix. For fixed $s,k$ and $M\to\infty$,
$$
 \log D=2M^2 S_{b,c}+o_s(M^2),\qquad
 S_{b,c}=\sum_{\mu=1}^b\sum_{\nu=1}^c{1\over\mu+\nu-1}.                 \tag{6}
$$
For an actual input degree $n<M$ this is an upper bound for the common denominator of its full $bM$-minors. If $n\ge M-1$ the extra $u^i$ have zero truncated columns. The archimedean kernel estimates below keep the original centered basis and the original $n$.

### Local normal form

Take an odd prime $p>\max(s,\sqrt{2M+1})$ and put $\ell=(p-1)/2$. Work modulo $u^M$ over $\mathbb Q_p$ with its lattice $R=\mathbb Z_p[u]/(u^M)$. In $F(z)$ the $p$-valuation of each coefficient of order $<M$ is at least $-2$ and the first coefficient of valuation $-2$ is at $z^\ell$ whenever $\ell<M$. The change $z=u/(2-u)$ is integral with unit linear coefficient. Therefore $f=g+p^{-2}u^\ell v$ with $g\in R$, $v\in R^\times$ when $\ell<M$. To construct $g$, take the integral coefficients before order $\ell$; all higher coefficients can go into $v$. When $\ell\ge M$ the complete prefix is integral.

The enlarged input is $R[X]_{\le s}$ and its output is the first $b$ coefficients of $P(f+x)$ in $x$, as an element of $R[x]/x^b$ tensored with $\mathbb Q_p$. Both the input substitution $X=g+vZ$ and the output substitution $x=vw$ are integral automorphisms of their lattices. Thus full-minor denominators can be computed with $f=p^{-2}u^\ell$. The use of the enlarged domain in this change matters, since multiplication by $v(u)$ can increase a coefficient degree beyond the original $n$.

The entry in row $(r,j)$ and column $(i,a)$ in the model is $\binom aj p^{-2(a-j)}$ if $a\ge j$ and $r=i+(a-j)\ell$, zero otherwise. The weight $r+j\ell=i+a\ell$ splits the matrix into disjoint blocks. Fix a residue $t$ modulo $\ell$ and put $N=\#\{0\le i<M:i\equiv t\bmod\ell\}$. At weight $t+w\ell$ the nonempty row indices run consecutively from $\max(0,w-N+1)$ through $\min(k,w)$, and the column indices run from the same lower bound through $\min(s,w)$. With $z$ rows in this block, the greatest possible denominator grade comes from the largest $z$ column indices. Its binomial determinant is a $p$-unit. Indeed, for consecutive rows $j_0,\ldots,j_0+z-1$, divide column $a$ by $\binom a{j_0}$, and multiply row $j_0+v$ by $\binom{j_0+v}{j_0}$. The entries become $\binom{a-j_0}{v}$. Their determinant for consecutive $a$ has absolute value one by finite differences. All scaling factors are $p$-units because $a,s<p$ and the selected $a$ are at least $j_0$.

A full minor uses exactly $z$ columns from each nonempty row block, or it vanishes. Thus the maximum grade adds. It is zero for $w\le k$. For $w=k+q$, $1\le q<N$, it is $2\min(b,N-q)\min(c,q)$. Summing over $q$ gives
$$
 2\sum_{q=1}^{N-1}\min(b,N-q)\min(c,q)
 =2\sum_{\mu=1}^b\sum_{\nu=1}^c (N-\mu-\nu+1)_+ .
$$
Each $(N-d)_+$ counts the indices in one residue class after deleting its first $d$ indices. Summing over the residues gives the exact local denominator exponent
$$
 v_p(D)=2\sum_{\mu=1}^b\sum_{\nu=1}^c
           \big(M-(\mu+\nu-1)\ell\big)_+.                                \tag{7}
$$
For $\ell\ge M$ both sides vanish.

For $p\le\max(s,\sqrt{2M+1})$ odd, every entry has denominator valuation $\le2s\log_p(2M+1)$ in absolute denominator exponent, from the product expansion for $F^a$ and the odd-integral change to $u$. Each $bM$-minor therefore contributes $O_s(M\log M)$ to $v_p(D)\log p$. Summing even over all integers up to $O_s(\sqrt M)$ costs $o_s(M^2)$. At 2, the precursor's dyadic estimate $v_2([u^r]f^a)\ge r-O_s(\log(r+2))$ gives bounded entry denominators and an $O_s(M)$ contribution. For a fixed $d=\mu+\nu-1$ the prime number theorem and partial summation give
$$
 2\sum_{p}\big(M-d(p-1)/2\big)_+\log p
      ={2M^2\over d}+o_d(M^2).
$$
The range of small primes omitted from (7) changes this expression by $o_s(M^2)$. Sum over the fixed rectangle to obtain (6). At $k=0$ the double harmonic sum is $H_s$. When $b/(s+1)\to1/2$, it is asymptotic to $s\log2$. Indeed its limit after division by $s$ is the integral of $(x+y)^{-1}$ on $[0,1/2]^2$, with the integrable corner contributing $O(\epsilon)$ on $x+y\le\epsilon$. [Prime number theorem](https://dlmf.nist.gov/27.2) · [Predecessor's dyadic coefficient bound](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/dyadic.md)

### Rank and a squarefree test of degree at most 65

**Proposition 2.** Fix $\lambda>0$ with $b\lambda<s+1$ and $b\lambda<c+1$. Define
$$
 E(x)=
 \begin{cases}
 -x\log x-(1-x)\log(1-x),&0\le x\le2/3,\\
 \log3-x\log2,&x\ge2/3,
 \end{cases}\qquad C(\lambda)=\int_0^\lambda E(x)\,dx
$$
with $0\log0=0$. For $M=\lfloor\lambda n\rfloor$, the direct matching existence result holds for every
$$
 h>\frac{2\lambda^2 S_{b,c}+bC(\lambda)}{s+1-b\lambda},\qquad h>0.      \tag{8}
$$
At $s=65$, $k=1$, $\lambda=19/12$, $h=7/10$ this gives an explicit family at every sufficiently large index. Its endpoints $W\ne0$ would all be divisible by a squared minimal polynomial if $G$ were quadratic.

For rank, choose an odd prime with $M/(c+1)<\ell=(p-1)/2<(n+1)/b$, with $p>\max(s,\sqrt{2M+1})$ and $\ell<M$. The prime number theorem ensures such a prime for large $n$ if $c+1>1$ and $b\lambda<c+1$. Scale column $(i,a)$ by $p^{2a}$ and row $(r,j)$ by $p^{-2j}$. The integral matrix modulo $p$ now involves the powers of $p^2f$, whose first nonzero coefficient has index $\ell$. Entries above the weight diagonal, $r+j\ell<i+a\ell$, vanish. At each row weight $W_0=r+j\ell$ put $q=\lfloor W_0/\ell\rfloor$. To ensure $q\le s$, it suffices that $M\le(c+1)\ell$; this follows from the choice of prime. With $z$ consecutive row indices, choose the $z$ columns $a=q-z+1,\ldots,q$ and $i=W_0-a\ell$. These $i$ satisfy $0\le i\le b\ell-1\le n$, since $z\le b$. The top available $q$ is at least the largest row index, and $q-z+1\ge0$. The diagonal block is the binomial matrix in the preceding proof times row and column units from the leading coefficient of $p^2f$. It has nonzero determinant. The resulting block triangular $bM$-minor has full rank over $\mathbb Q$. If $n\ge M-1$, full rank also follows directly from the derivative columns $a=0,\ldots,k$ on the enlarged domain.

For the real entries in the centered basis use $|[u^r]f^j|\le 2^s2^{-r}$ for $j\le s$, from the positive moment integral in the precursor's Theorem 1. Expanding $(u-1)^i$ bounds the entries in row $r$ by
$$
 O_s(n+1)\max_{0\le l\le\min(r,n)}{n\choose l}2^{l-r}
 \le O_s(n+1)e^{n E(r/n)} .
$$
The last maximum follows by maximizing $-z\log z-(1-z)\log(1-z)+z\log2$ on $0\le z\le\min(r/n,1)$, whose unconstrained maximizer is $2/3$. For $\lambda\ge2/3$, direct integration gives $C(\lambda)=1/3+(\lambda-1/2)\log3-(\lambda^2/2)\log2$. Taking the product of all $bM$ Euclidean row norms gives at most $\exp((bC(\lambda)+o(1))n^2)$ by Riemann summation. [Predecessor's real coefficient estimate](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md)

For any rank-$r$ rational matrix $A$ with $U$ columns, its integer kernel has covolume equal to the Euclidean norm of the primitive integer vector in the direction of its $r$-minors. Indeed an integral basis of the saturated row lattice extends to a unimodular basis of $\mathbb Z^U$. In the dual basis its last $U-r$ vectors form a basis of the integral kernel. Their exterior product agrees up to sign with the Hodge dual of the primitive row exterior product, and the Hodge dual preserves Euclidean norm. Consequently
$$
 \det(\ker A\cap\mathbb Z^U)\le D\,\sqrt{\det(AA^{\mathsf T})}
 \le D\prod_{\rm rows}\|\mathop{\rm row}\|_2
$$
when $D$ clears every full-minor denominator. Here $r=bM$, $U=(n+1)(s+1)$ and the surplus rank is $m=U-bM$. The $m$-ball of radius $R$ contains a cube of volume $(2R/\sqrt m)^m$ in orthonormal intrinsic coordinates. Minkowski's convex body theorem therefore yields a nonzero integer kernel vector of maximum coefficient $\le 2\sqrt m\,(\det\ker_\mathbb Z A)^{1/m}$. Equivalently compare the translates of half that ball in a fundamental domain. By (6), the row norm estimate and (8), this height is at most $e^{hn}$ for all sufficiently large $n$. Dividing by the largest common power of $y$ shifts coefficient rows and retains all matching orders because $y$ is a unit at $u=0$. The resulting endpoint is nonzero and the height bound persists.

For the stated parameters the right side of (8) lies strictly between $0.699361$ and $0.699362$. The conformal estimate in [the direct matching proof](matched.md) gives $L/2=(\lambda\log(3+\sqrt8)-\log4)/2>0.702360$. Thus $h$ lies strictly between the cost and $L/2$. The number-field norm proof there applies to $W$ and $W'$. A nonzero squarefree endpoint at arbitrarily large indices, or a sequence lacking any squared quadratic factor, would exclude exact degree two. Neither existence assertion follows from the kernel rank or the determinant bounds.

### A finite squarefree endpoint at these parameters

At $n=3$ take $W_j(X)=1+X^j(X^{18}-1)$, $Q_j(y,X)=y+W_j(X)$ for $j=1,2,3$ and $P=Q_1Q_2Q_3$. Then $Q_j(-1,1)=0$, $W_j'(1)=18$ and $f'(0)=-1/18$, so the linear Taylor term of every substituted $Q_j$ also vanishes. In fact $[u^2]Q_j(u-1,f(u))=(137+50j)/900>0$. The product and its $X$-derivative have exact Taylor orders $6,4$ and meet the required $M=4$. The bidegree is $(3,60)$ and the largest absolute coefficient is $3<e^{(7/10)3}$.

A multiple zero $z$ of $W_j$ would be nonzero and would satisfy $z^{18}=j/(18+j)$ by differentiation. Substitution in $W_j(z)=0$ gives $z^j=(18+j)/18$, contradicting the first equality in absolute value. A common zero of $W_j,W_l$ for $j\ne l$ would have $z^{|j-l|}=1$ because $z\ne0$ and $z^{18}\ne1$. Both possible differences $1,2$ divide 18, again impossible. Consequently the endpoint $W=W_1W_2W_3$ is squarefree, primitive and monic. It has degree 60, height 3, coefficient length 23 and
$$
 {3548589\over10^8}<W(G)<{3548590\over10^8}.
$$
The [exact replay](confluent_check.py) gives all nonzero coefficients in ascending degree and checks the interval using ENC-0001 at submission base 76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e with 32 terms. This index establishes finite nonvacuity of the squarefree test. The degree-exclusion implication needs unbounded indices. [Saved output](confluent-output.txt)

### Terminal multiplicity

For $d=2$ and $k=\lfloor s/2\rfloor$ we have $4S_{b,c}\ge 4bc/s>s+1$ for $s\ge2$, since each denominator in (6) is at most $s=b+c-1$. Thus even the arithmetic term $4\lambda^2 S_{b,c}/(s+1-b\lambda)$ exceeds $\lambda^2$ when $b\lambda<s+1$. In this range $\lambda<2$ and $C(\lambda)\ge0$. To see the latter, $E$ is nonnegative through $x=\log3/\log2>3/2$. On the remaining part use $E(x)+E(3-x)=2\log3-3\log2>0$ for $1\le x\le 2$. Integration with the nonnegative interval $[0,1]$ proves $C(2)>0$. Since $E$ is decreasing on $[1,2]$, the minimum of $C$ on that interval is at an endpoint. As the direct matching proof gives $L<\lambda^2$ for all $\lambda>0$, these particular bounds do not reach $L>2h$ at terminal order. The [scalar extremal calculation](scalar.md) further bounds what changing the analytic domain alone could achieve for $0<\lambda\le1$. These are limitations of sufficient estimates. Individual short vectors or smaller covolumes for a restricted domain may behave differently.
