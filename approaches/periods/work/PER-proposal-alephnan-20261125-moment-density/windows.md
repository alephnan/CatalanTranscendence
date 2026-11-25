# Three arbitrary shifts and a uniform bound in short windows

All logarithms are natural unless marked otherwise. Use the actual moment state and residual \(J_n\) of [the local calculation](local.md). There are absolute constants \(c,C>0\) such that for \(K=\lfloor c\log n/\log\log n\rfloor\) and \(n\to\infty\),
\[
 \sum_{j=0}^{K-1}\log J_{n+j}\le(16+o(1))n,\qquad
 \max_{0\le i<j<k<K}\log\gcd(J_{n+i},J_{n+j},J_{n+k})
 \le C n/\log n.                                                    \tag{2}
\]
In particular, every fixed triple of distinct offsets satisfies the second estimate. For large \(n\), a prime of size \(\gg n/\log n\) can enter at most two of the \(J_{n+j}\) in this window, apart from an exceptional prime set of total logarithmic weight \(O(K^4\log n)\). Individual \(J_n\) can still be large.

## All distinct triples are observable in the limiting system

Write \(e=(1,0,0)\). For the transfer \(T(n)\) in (1), scale the state by \(D(n)=\operatorname{diag}(1,n^{-1},n^{-2})\) for \(n>0\). Direct reduction gives
\[
 L=\lim_{n\to\infty}D(n+1)T(n)D(n)^{-1}
 =\begin{pmatrix}193/16&105/4&141/8\\141/8&77/2&105/4\\105/4&57&77/2\end{pmatrix}.
\]
The displayed matrix has characteristic polynomial \(\lambda^3-(1425/16)\lambda^2-(21/2)\lambda-1\) and the matrix of rows \(e,eL,eL^2\) has determinant \(3051/8\). In the coordinates consisting of those three observations the limiting state evolves by
\[
 C=\begin{pmatrix}0&1&0\\0&0&1\\1&21/2&1425/16\end{pmatrix}.
\]

**Claim.** For any nonzero \(x\in\mathbb Q^3\) the sequence \(eC^n x\), \(n\ge0\), has at most two zeros. Consequently for every three distinct indices \(i,j,k\) the three rational rows \(eL^i,eL^j,eL^k\) are independent.

Here is a direct \(3\)-adic proof that works for arbitrarily separated indices. Normalize \(x\) to be integral and primitive over \(\mathbb Z_3\). Modulo three, \(C\) cyclically shifts the three coordinates. Write \(C^3=I+3B\). Direct computation gives
\[
 B\bmod3=\begin{pmatrix}0&2&1\\1&0&2\\2&1&0\end{pmatrix},\qquad
 B^3=0\bmod3,\qquad \det\begin{pmatrix}e\\eB\\eB^2\end{pmatrix}=1\bmod3.
\]
On the progression \(n=d+3t\), \(d=0,1,2\), put \(y=C^d x\). The values are interpolated on \(\mathbb Z_3\) by
\[
 f_y(t)=\sum_{m\ge0}3^m(eB^my)\binom tm .
\]
The monomial coefficients of the \(m\)-th term have valuations at least \(m-v_3(m!)\), which tend to infinity. Every term of index \(m\ge3\) has all coefficients divisible by \(27\). At \(m=3\) use the further factor from \(B^3=0\bmod3\); for \(m\ge4\) the assertion follows from \(m-v_3(m!)\ge3\). Thus this is a convergent restricted power series on the closed disc. If \(ey\) is a unit, the series has no zero there. If \(ey=0\bmod3\) and \(eBy\) is a unit, the linear coefficient has valuation one and all higher coefficients have valuation at least two, so there is at most one zero. In every case where \(ey\) and \(eBy\) are divisible by three, \(eB^2y\) is a unit by the displayed determinant. Then the quadratic coefficient has valuation two and all higher ones have valuation at least three. There are at most two zeros. The root counts follow from Strassmann's theorem, which bounds the number by the largest degree attaining the maximum coefficient absolute value. Equivalently division by \(t-z\) at a root \(z\in\mathbb Z_3\) decreases that degree by one. [Evertse, *p-adic numbers*, Theorem 5.1 and proof](https://kconrad.math.uconn.edu/math5020f11/evertsepadicnotes.pdf)

The three values of \(ey\bmod3\) as \(d\) varies are the coordinates of the original \(x\bmod3\). At least one is nonzero. If exactly one is zero there can be at most two zeros in total. If two are zero, primitivity leaves a single nonzero coordinate. For either zero position, the off-diagonal entries in the displayed first row of \(B\), together with cyclic permutation, make \(eBy\) a unit. Each of these two residue classes then has at most one zero. The remaining case has no zeros. This proves the claim. The bound two is attained by a nonzero state with first two coordinates zero.

## Clearing the three observation rows

Let \(U_j(X)=T(X+j-1)\cdots T(X)\), with \(U_0=I\). For any three distinct nonnegative offsets the rational determinant of the three rows \(eU_i(X),eU_j(X),eU_k(X)\) is nonzero as a function of \(X\). Indeed after right multiplication by \(D(X)^{-1}\) the three rows converge, as \(X\) tends to positive infinity, to \(eL^i,eL^j,eL^k\), since \(eD(X+j)=e\). Their determinant has nonzero limit by the claim.

Choose one fixed polynomial \(d(X)\in\mathbb Z[X]\) so \(d(X)T(X)\) has polynomial integer entries. It can be taken to have only the factors from the four excluded congruences in (1) and a fixed scalar, using the reduction definition and \(\det A\). Multiply every observation row in a length-\(K\) block by \(D_K(X)=\prod_{j=0}^{K-1}d(X+j)\). The resulting triple determinants are nonzero integer polynomials \(P_{ijk}(X)\). There is an absolute \(C_0\) such that all these polynomials have degree at most \(C_0K\) and coefficient \(\ell^1\)-norm at most \(\exp(C_0K\log(K+2))\). Indeed each shifted factor or polynomial entry has fixed degree and coefficient norm \(O((K+2)^{O(1)})\); matrix products introduce at most a geometric factor \(3^K\). A three-by-three determinant adds six signed products of three entries. The same bounds hold for the product of the four excluded linear factors at all \(K\) positions. The ordinary archimedean root bound for a nonzero integer polynomial with a nonzero leading coefficient gives \(|z|\le 1+\|P\|_1\) at any root. Choose \(c>0\) sufficiently small. Then every \(P_{ijk}(n)\ne0\) simultaneously for the stated \(K\) and all large \(n\), and \(\log|P_{ijk}(n)|=O(K\log n)\).

## The exceptional mass and the height consequences

Take \(p_0=n/(c_1\log n)\) for a sufficiently small fixed \(c_1>0\). At \(p>p_0\) and \(n\le n'<n+K\) we have \(p^2>6n'+12\) for all large \(n\). Also \(a=\lfloor n'/p\rfloor\le2c_1\log n\), so \(p>\exp(D(a+1))\) in the seed bound of (1), on reducing \(c_1\) if necessary. If \(p\mid J_{n+j}\) anywhere in the block and divides none of its excluded linear factors, the entire block is in one invertible component of (1), with a nonzero state. Thus a simultaneous vanishing at three positions modulo \(p\) makes their determinant singular. Every such prime divides the product of the nonzero \(P_{ijk}(n)\) over the triples, or the product of the excluded factors. These products have logarithm \(O(K^4\log n)\), including the \(O(K^3)\) choices of triples. For a single specified triple the exceptional logarithmic mass is \(O(K\log n)\). The fixed scalar prime factors of \(d(X)\) are below \(p_0\) eventually.

For \(p\le p_0\), \(v_p(J_{n+j})\le2\lfloor\log_p(4(n+K))\rfloor\). Their total contribution at one index is \(O(n/\log n)\): the terms for first prime powers sum to \(2\vartheta(p_0)=O(n/\log n)\), and higher powers contribute \(O(\sqrt n(\log n)^2)\). For \(p>p_0\), each valuation is at most two. In a specified triple the common large primes therefore cost \(O(K\log n)\), proving the gcd bound. Across all \(K\) positions the exceptional large primes cost \(O(K^5\log n)=o(n)\) and the small primes cost \(O(Kn/\log n)=o(n)\). All other primes occur at most twice and at exponent at most two. The prime number theorem in Chebyshev's notation now gives a combined bound \(4\vartheta(4(n+K))=(16+o(1))n\), proving (2). [Chebyshev prime sum and prime number theorem](https://dlmf.nist.gov/25.16#i)

It follows, by dividing each dyadic interval in \([1,X]\) into these logarithmically growing blocks (including a final partial block), that
\[
 \sum_{n\le X}\log J_n = O\!\left(X^2\frac{\log\log X}{\log X}\right).       \tag{3}
\]
There is also uniform moving-window control. For every sequence of intervals \([N,N+H)\) with \(N,H\to\infty\), the mean of \(\log J_n/n\) tends to zero. Split into consecutive blocks of the specified size at each starting index and one last partial block. For large \(N\), each full block has length at least a constant times \(\log N/\log\log N\) and costs \(O(1)\) after dividing the individual terms by their indices. The last partial block costs \(O(1)\) as well. In particular \(\{n:\log J_n>\epsilon n\}\) has upper Banach density zero for every \(\epsilon>0\), and \(\log J_n=o(n)\) along a set of natural density one. For the latter statement one can choose successive cutoffs at which the exceptional proportions for thresholds \(1/j\) are at most \(1/j\) and diagonalize; it also follows from (3) and Markov's inequality, for example with the moving threshold \((\log X)^{-1/3}\) on dyadic intervals.

Retain the proved constants \(\Lambda=18.75403444\ldots\) and \(A=15.71798129\ldots\) of PR 69. Its identities and all-index bounds state
\[
 (\log_2 h_n+\log_2 F_n+\log_2 J_n)/n\to\Lambda,\qquad
 \limsup_n \frac{\log_2(F_nF_{n+1})}{n}\le 2\Lambda-A-\frac8{\log2}.
\]
Hence on a density-one set, \(\liminf(\log_2 h_n)/n\ge A+8/\log2-\Lambda=8.5055\ldots\). On every sequence of intervals with \(N,H\to\infty\),
\[
 \liminf \frac1H\sum_{n=N}^{N+H-1}\frac{\log_2 h_n}{n}
 \ \ge\ \frac{A+8/\log2}{2}=13.6297\ldots .
\]
For the last assertion use consecutive disjoint pairs to bound the mean of \(\log_2 F_n/n\); the possible unpaired endpoint costs \(O(1/H)\), since the individual values are uniformly bounded after division by \(n\). At fixed density the arithmetic now obstructs the two-place height threshold \(A/2=7.85899064\ldots\) itself and isolates the contribution of the odd moment denominators. The predecessor's \(O_\epsilon(\log X)\) bound already applied to indices where the **full** height beat that threshold by a fixed margin. It gave no such transfer, gcd or local-average bounds for \(J_n\). A geometrically separated, unbounded exceptional sequence is compatible with (2)–(3), as is an individual index carrying many distinct primes. An all-index \(o(n)\) bound on \(\log J_n\), or exhibiting sufficient exceptional cancellation, is still open.
