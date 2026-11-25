# Three shifted gcds and the number of large cancellations in an interval

Use the moment state and residual divisor \(J_n\) of [the local calculation](local.md). All logarithms are natural unless marked otherwise. There is an absolute \(c>0\) such that for \(K=\lfloor c\log n\rfloor\) and \(n\to\infty\),
\[
 \sum_{j=0}^{K-1}\log J_{n+j}\le(16+o(1))n,\qquad
 \max_{0\le i<j<k<K}\log\gcd(J_{n+i},J_{n+j},J_{n+k})=O(n^{2/3}).       \tag{2}
\]
The triple estimate holds for every fixed choice of distinct offsets. For all integers \(1\le H\le N\) there is also a uniform bound
\[
 \sum_{N\le n<N+H}\log J_n=O(NH^{3/4}),\qquad
 \sum_{n\le X}\log J_n=O(X^{7/4}).                                    \tag{3}
\]
For every \(\epsilon>0\), an interval of length \(H\) anywhere in the positive integers contains \(O_\epsilon(H^{3/4})\) indices with \(\log J_n>\epsilon n\). The implied constants in (2) and (3) are absolute.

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

## Clearing the observation determinants

Let \(U_j(X)=T(X+j-1)\cdots T(X)\), with \(U_0=I\). Put \(S(X)=D(X+1)T(X)D(X)^{-1}\). Its rational entries tend to those of \(L\). Since \(eD(X+j)=e\), the row \(eU_j(X)D(X)^{-1}\) is the first row of \(S(X+j-1)\cdots S(X)\), and tends to \(eL^j\) for fixed \(j\). Thus each determinant for three distinct offsets is a nonzero rational function.

Choose a fixed integer polynomial \(d(X)\) clearing the denominators of \(T(X)\), for example \(2(X+1)^2(4X+1)^2(4X+3)^2\) from the [exact reduction](replay.py). Write \(d_*\) for its leading coefficient. For \(0\le i<j<k<K\), multiply each of \(eU_i,eU_j,eU_k\) by \(D_K(X)=\prod_{v=0}^{K-1}d(X+v)\). Denote the determinant of the resulting polynomial rows by \(P_{ijk}^{(K)}(X)\in\mathbb Z[X]\). Its degree is \(O(K)\), and the sum of the absolute values of its coefficients is \(\exp(O(K\log(K+2)))\). Each shifted polynomial entry has fixed degree and coefficient sum \(O((K+2)^{O(1)})\). Matrix multiplication introduces at most \(3^K\) summands per entry, and the determinant adds six products of three entries.

The leading coefficient has the sharper bound
\[
 0<|\operatorname{lc}P_{ijk}^{(K)}|
 =|d_*|^{3K}\,\big|\det(eL^i,eL^j,eL^k)\big|\le \exp(O(K)).            \tag{4}
\]
Indeed \(\det D(X)^{-1}=X^3\), so \(X^3\det(eU_i,eU_j,eU_k)\) tends to the nonzero limiting determinant. Multiplication by \(D_K(X)^3\) yields (4), and gives degree \(3K\deg d-3\). In the determinants the displayed vectors are rows.

For growing offsets, fix a submultiplicative matrix norm with \(\|S(v)\|,\|L\|\le M\) for all sufficiently large integers \(v\), where \(M\ge2\). Rationality and the finite limit give \(\|S(v)-L\|=O(1/v)\). Telescoping the products shows that the difference of the actual scaled row at offset \(j\) and \(eL^j\) is \(O(jM^{j-1}/n)\) at base \(n\). Multilinearity bounds the corresponding difference of the triple determinants by \(O(KM^{3K}/n)\). Since \(16L\) is integral, the nonzero limiting determinant has absolute value at least \(16^{-(i+j+k)}\ge16^{-3K}\). Choose \(c\) with \(3c\log(16M)<1\). Then every \(P_{ijk}^{(K)}(n)\ne0\) for all sufficiently large \(n\) and \(K=\lfloor c\log n\rfloor\). Its magnitude satisfies \(\log|P_{ijk}^{(K)}(n)|=O(K\log n)\) by the polynomial coefficient bound.

## Primes dividing a gcd at three positions

We first bound the primes where a local seed can vanish. On \([N,2N]\) take \(p_0=N^{2/3}\). For \(p>p_0\) all the size requirements for the two-digit computations in [the four seed formulas](local.md) hold for large \(N\), including at the ends of the residue component containing a given index. In fact \(a=\lfloor n/p\rfloor\le 2N^{1/3}\), \(p\gg a+1\), and \(p^2>6(2N+p)+12\). All possible seed denominators are units. For each such \(a\), include the positive rational multipliers for both parities of \((p-1)/2\) and all four interval seeds. Omit the zero seed at \(a=b=0\), whose entire component has \(p\nmid L_n\). Each remaining numerator has logarithm \(O(a+1)\), and there are a bounded number per \(a\). The primes dividing the product of these numerators have total logarithmic weight
\[
 \sum_{a\le 2N^{1/3}} O(a+1)=O(N^{2/3}).
\]
Here and below the logarithmic weight of a set of primes is \(\sum_p\log p\). For every other \(p>p_0\), each component containing a hit \(p\mid J_n\) has a nonzero state. This uses the explicit unit factors in the four formulas, including their alternating binomial sums.

At each index of \([N,2N]\), the primes \(p\le p_0\) also contribute only \(O(N^{2/3})\) to \(\log J_n\). The first powers cost at most \(2\vartheta(p_0)\), as \(J_n\mid L_n^2\). Higher prime powers cost \(O(\sqrt N(\log N)^2)\) by summing over primes up to \(\sqrt{8N}\). Every prime above \(p_0\) has valuation at most two.

For (2) set \(N=n\). Exclude also the prime divisors of the four singular linear factors of (1) at all \(K\) positions, of total logarithmic weight \(O(K\log n)\). The remaining transfer steps are invertible. A prime hitting three positions must annihilate the corresponding determinant, since the state at the beginning of the block is nonzero and all three first coordinates vanish. The log weight of these primes is \(O(K\log n)\) for a prescribed triple. For the union over all triples it is \(O(K^4\log n)\), by the bounds on the nonzero integer values \(P_{ijk}^{(K)}(n)\). This proves the triple gcd estimate. Across the block, all small, vanishing-seed, singular or triple-determinant primes cost at most \(O(KN^{2/3}+K^5\log n)=o(n)\). Every other prime occurs at most twice, with valuation at most two each time. The prime number theorem gives their combined contribution at most \(4\vartheta(4(n+K))=(16+o(1))n\). [Chebyshev prime sum and prime number theorem](https://dlmf.nist.gov/25.16#i)

## Counting first positions by polynomial roots modulo a prime

Fix \(1\le H\le N\). Only primes up to \(8N\) occur on \([N,N+H)\). The small primes and the primes with a vanishing seed contribute \(O(HN^{2/3})\) in total. This is \(O(NH^{3/4})\) for \(H\le N\). Work with the remaining primes \(p>N^{2/3}\).

For any integer \(3\le R\le H\), take the \(\binom{R-1}{2}\) polynomials \(P_{0jk}^{(R)}\) with \(0<j<k<R\). By (4), the primes dividing any one of their leading coefficients have combined log weight \(O(R^3)\), over the entire collection. For each other prime in the present range, write \(A_p\) for the number of indices in \([N,N+H)\) with \(p\mid J_n\). We claim
\[
 A_p=O\!\left(H/R+1+R^3(H/p+1)\right).                               \tag{5}
\]
Partition the interval into blocks of at most \(R\) consecutive integers. First set aside starting positions whose next \(R\) steps include a singular factor of (1). Each excluded linear factor has one zero modulo \(p\), so this affects \(O(R(H/p+1))\) positions. In each block retain, for separate counting, its last two remaining hits (or all if there are fewer). Every other remaining hit \(n\) has two later hits in the same block, at offsets \(0<j<k<R\). The three observations come from a nonzero state and force \(P_{0jk}^{(R)}(n)=0\bmod p\). Each of the \(O(R^2)\) polynomials has at most \(O(R)\) distinct roots modulo \(p\), since it retains a nonzero leading coefficient. Every residue occurs at most \(H/p+1\) times in the interval. Including the last two hits per block gives (5).

Suppose first \(p\ge H\). Use one \(R\asymp H^{1/4}\) for this entire range. Formula (5) gives \(A_p=O(H^{3/4})\) for each regular prime. Summing \(\log p\) up to \(8N\) costs \(O(N)\). The leading-coefficient primes that were excluded cost \(O(HR^3)=O(H^{7/4})\), including every possible index. For \(p<H\) group primes by \(P\le p<2P\) with \(P\) dyadic and use \(R\asymp P^{1/4}\) separately in each group. Formula (5) gives \(A_p=O(H/P^{1/4})\). As \(\vartheta(2P)=O(P)\), the group costs \(O(HP^{3/4})\), including its excluded leading-coefficient primes. The sum over dyadic \(P<H\) is \(O(H^{7/4})\). Valuations bounded by two change only the absolute constants. The finitely many small choices of \(H\) or \(P\) are absorbed by the trivial bounds \(\log J_n=O(N)\) and \(A_p\le H\), respectively. This proves the interval bound in (3). Summing on dyadic intervals proves the global bound.

Dividing by \(N\) and applying Markov's inequality now gives \(O_\epsilon(H^{3/4})\) exceptions \(\log J_n>\epsilon n\) on every interval of length \(H\) with \(H\le N\). If \(H>N\), apply the same count on the dyadic pieces of \([1,2H]\). This proves the claimed count for all intervals. In particular the exceptional sets have upper Banach density zero. More quantitatively, \(\log J_n\le n^{3/4+\delta}\) for a set of natural density one for every fixed \(\delta>0\), by (3) and Markov's inequality on dyadic intervals. For every sequence with \(N,H\to\infty\), the mean of \(\log J_n/n\) on \([N,N+H)\) tends to zero. For \(H\le N\) the mean is \(O(H^{-1/4})\). For \(H>N\) split \([1,2H]\) into dyadic intervals and sum their normalized contributions, obtaining the same order.

## Consequences for reduced heights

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
