# The actual second and third digits at regular primes

Use the [notation and complete residue blocks](band.md). Let \(\mathcal U\) map \(\lambda=(u_0,\ldots,u_{s-1},j_0,\ldots,j_{s-1})\) to the indicated sum of free columns. The rational matrix in (5) is \(T(p)=L M_1\mathcal U\), where \(L\) has the rows (4). Suppose (1) has full row rank modulo \(p\). This condition is tested over \(\mathbb F_p\) and is equivalent to full row rank of \(T(p)\) there.

**Proposition 2.** A kernel vector of \(T(p)\bmod p^2\), normalized by setting a free coordinate to 1 at a unit maximal minor, gives the actual three scaled specialized values modulo \(p^2\) up to a common unit, by (7). Indeed the unit minor gives a free rank-one kernel over \(\mathbb Z/p^2\mathbb Z\). The actual triple gives a vector in it by (5), and it has some unit coordinate because \(A\) has a unit coefficient. Thus the scalar relating the two is a unit. If the first entry in (7) has valuation zero or one then this is exactly \(v_p(d_n)\), since \(B=p^2b,\ C=p^4c\).

There is also an exact third-digit test in the same \(2s\) free coordinates. Define a linear section \(R\) on row data \(y=(y_j)_{0\le j\le3n}\) as follows. Discard the rows \(r+p\) for \(h+s<r<h+3s\), set the \(2s\) free \(c\)-coordinates to zero, and solve \(M_0 v=y\) on all retained rows. The unit pivots in the [block table](band.md) give a unique \(v=Ry\) over \(\mathbb Z_{(p)}\). In particular \(R M_0\) is the identity on triples having zero free coordinates, and \(R M_0\mathcal U=0\).

Compute the following matrix modulo \(p^3\):
\[
 T_3=T(p)+p^2 L(M_2-M_1 R M_1)\mathcal U .                                 \tag{9}
\]
Choose its kernel vector \(\lambda\) at the same unit maximal minor, and form
\[
                   v=(I-p^2 R M_1)\mathcal U\lambda\pmod {p^3}.              \tag{10}
\]
The three evaluations of \(v\) at \(-1\) give the actual scaled specialization modulo \(p^3\) up to a common unit. In particular
\[
 p^3\mid d_n\quad\Longleftrightarrow\quad
    v_A(-1)=0\pmod {p^3}\quad\hbox{and}\quad v_b(-1)=0\pmod p.              \tag{11}
\]

To prove this, let \(q\) be the actual full scaled triple, \(\lambda_0\) its free coordinates and \(N=M_1+p^2M_2\). Then \(q-\mathcal U\lambda_0\) has zero free coordinates. Applying \(R\) to \(M_0q=-p^2Nq\) gives
\[
 q=\mathcal U\lambda_0-p^2RNq
       =(I-p^2RM_1)\mathcal U\lambda_0\bmod p^4.
\]
The independent row relations \(L M_0=0\) give \(L Nq=0\) exactly. Substituting the preceding congruence into \(L Nq\) modulo \(p^3\) gives \(T_3\lambda_0=0\). Its reduction is the same full-row-rank matrix, and \(\lambda_0\) has a unit coordinate. The kernel normalization again changes the actual vector only by a unit. The original \(C\) contains \(p^4\), which proves (11). At rank-deficient primes, Theorem 1 remains valid without this equivalence. The [standard-library replay](replay.py) implements \(R\) from the residue blocks and compares all three resulting entries with exact rational full contact systems.

## A positive characteristic failure of the coprimality inference

At \(s=30\), take the relatively prime integer coefficients \(w_j\) of the one-dimensional rational kernel of (1), up to common sign. Its even and odd evaluations give
\[
 \gcd\!\left(\sum_k(-1)^k w_{2k},\sum_k(-1)^k w_{2k+1}\right)
                  =315143225344=2^{29}\cdot587 .
\]
The integer gcd here concerns the primitive null polynomial. The definition of \(D_s\) in Theorem 1 works directly with all maximal minors and also handles reductions of nonmaximal rank. At \(p=587\), the \(59\)-row matrix (1) has rank 59, so this vector shows \(587\mid D_{30}\).

The corresponding index is \(n=(587-1)/2+30=323\). With \(j_{29}=1\), solving the actual matrix (5) modulo \(587^2\) gives
\[
 (A(-1),b(-1),c(-1))\ \sim\
 (8805,305240,65744)
       =587(15,520,112)\pmod {587^2},
\]
where \(\sim\) allows multiplication by one common unit. Thus all three leading evaluations vanish, and \(v_{587}(d_{323})=1\) exactly. In particular \(p\mid D_s\) can occur strictly inside the band while \(p^3\nmid d_n\). The real zeros used in Theorem 1 do not prevent the two modular evaluations from vanishing together. Only the ranks and these local valuations are computed for \(n=323\). [Exact replay](output.txt)
