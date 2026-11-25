# The exact lattice at the large odd moment primes

Use the three shapes and the raw rows \((B,A_1,A_2)\) in [Theorem 1](determinant.md). Let \(\ell\) be a prime with \(m<\ell<2m\), where \(m=a+b\) and \(a\ge b\ge2\). Write \(\mathbb Z_\ell\) for the \(\ell\)-adic integers. The claims below concern the actual rows, uniformly in the shape and index.

**Theorem 2.** The rows
\[
            (B,\ \ell A_1,\ \ell A_2-A_1)                               \tag{5}
\]
belong to \(\mathbb Z_\ell^3\). The sublattice they generate has index
\[
 \begin{cases}
 1,& 2a<\ell,\\
 \ell,& m<\ell\le2a .
 \end{cases}                                                           \tag{6}
\]
In the second case its Smith invariant exponents are \(0,0,1\). In the first case the projection onto \((B,\ell^2 A_2)\) is surjective modulo **every** power of \(\ell\). This applies throughout the entire prime window \(2n<\ell<4n\) at the balanced starting shape \((n,n)\), for each integer \(n\ge2\). It also holds for every starting shape with \(m/3\le b\le m/2\) at every prime \(4m/3<\ell<2m\).

**Proof.** The binomial \(\binom{k+u-1/2}{u}\) belongs to \(\mathbb Z_\ell\) for odd \(\ell\). For example, approximate its upper argument by nonnegative integers in \(\mathbb Z_\ell\) and use continuity of this fixed polynomial over \(\mathbb Q_\ell\). Hence \(Q(x)\) and \((B-Q(x))/(1+x)\) have entries in \(\mathbb Z_\ell\). Write the latter as \(\sum_{j=0}^{m-1}d_jx^j\). Its specialization gives
\[
              A_s=\sum_{j=0}^{m-1}\frac{d_j}{(2j+1)^s}.
\]
Exactly one of these odd denominators is a multiple of \(\ell\), and it is precisely \(\ell\). Thus \(B,\ell A_1\) are integral. The offending term cancels identically in \(\ell A_2-A_1\). At every other index the two summands are integral, proving (5).

The column change in (5) multiplies the determinant by \(\ell^2\). In (1), all factors in the second fraction, and the factor 2, are \(\ell\)-units: \(a+2\le m\), \(a-b+3<m\), and \(b\ge2\). The binomial \(\binom{2m}{m}\) has valuation one, and \(\binom{2b-4}{b-2}\) has valuation zero. The remaining \(\binom{2a}a\) has valuation one if \(\ell\le2a\) and zero otherwise. This gives (6) by the determinant index formula over a discrete valuation ring. For index \(\ell\), the nonnegative elementary-divisor exponents must sum to one. For index one the three rows give an invertible matrix over \(\mathbb Z_\ell\). Since \(\ell^2 A_2=\ell A_1+\ell(\ell A_2-A_1)\), the pair projection is surjective. ∎

## The exceptional prime window

Suppose \(m<\ell\le 2a\). With \(h=(\ell-1)/2\), the lattice of (5) equals
\[
 \{(x,y,z)\in\mathbb Z_\ell^3:\ y\equiv(-1)^h x\pmod\ell\}.
\]
Indeed, in each of the three shapes its larger part \(u\) satisfies \(u\ge a\ge h+1\). For \(0\le k\le h\), the numerator of \(\binom{k+u-1/2}{u}=\prod_{j=1}^u(k+j-1/2)/u!\) contains \(\ell/2\) at \(j=h+1-k\), while \(u!\) is an \(\ell\)-unit. Thus \(c_k\equiv0\pmod\ell\) for every \(k\le h\). The coefficient of \(x^h\) in \((B-Q(x))/(1+x)\) is
\[
 d_h=(-1)^h\sum_{k>h}(-1)^k c_k\equiv(-1)^h B\pmod\ell.
\]
Only this coefficient survives in \(\ell A_1\bmod\ell\). The lattice lies in the displayed congruence sublattice, and both have index \(\ell\) by (6). The projected pairs \((B,\ell^2 A_2)\) attainable modulo every \(\ell^e\) are consequently exactly the pairs satisfying this same single congruence modulo \(\ell\). Indeed the projection sends \((x,y,z)\) to \((x,y+\ell z)\), and every admissible pair can be lifted with \(z=0\). For a combination with \(B\) an \(\ell\)-unit, its weight-two quotient \(A_2/B\) has valuation \(-2\).

At \((a,b,\ell)=(4,2,7)\) the raw determinant is \(-1024/(7\cdot1089)\), and the three transformed rows reduce to \((6,1,5),(3,4,2),(1,6,1)\) modulo seven. Their second coordinate is the negative of the first. The first two rows have minor \(-3\bmod7\) on columns one and three, giving rank two.

**An actual integral cancellation.** Put \(m=2n\) and choose arbitrary positive powers \(\ell^{e_\ell}\) over the balanced window. Set \(U=\prod_{2n<\ell<4n}\ell^{e_\ell}\). In the three actual shapes one can prescribe independently any pair of residues of
\[
       \left(\sum_{j=0}^2 h_j B_j,\quad \ell^2\sum_{j=0}^2h_j A_{2,j}\right)
                \pmod{\ell^{e_\ell}}
\]
at each prime. The same integer coefficients \(h_0,h_1,h_2\) solve all the prescriptions. Indeed over each prime choose a solution using (5), and combine the three coordinates by the Chinese remainder theorem. Representatives may be taken with \(|h_j|\le U/2\). Row rescaling by rational numbers that are units at all these primes preserves the conclusion. In particular the power-of-two normalizations and the separate odd coefficient contents used to reduce weights may be used here. In the balanced triple ordinary coefficient content is prime to every \(2n<\ell<4n\): otherwise all \(c_k\) for a row would be divisible there, so every entry of (5) for that row would be divisible there, contrary to the unit determinant.

Taking \(e_\ell=2\) and target pair \((1,0)\) leaves the combined numerator \(\sum_jh_jA_{2,j}\) integral and its denominator \(\sum_jh_jB_j\) a local unit at each prime. The denominator is nonzero as soon as the window contains a prime, as it does by Bertrand's postulate. The resulting rational thus has no prime from this window in its reduced denominator. A prescribed parity on the three coefficients can be added by CRT since \(U\) is odd, with centered bounds \(|h_j|\le U\) modulo \(2U\). Here \(\log U=4n+o(n)\) when every \(e_\ell=2\), by the prime number theorem. These conclusions are local solvability and a bound for the global CRT representatives. The coefficients of such a combination can grow exponentially, and its real error also depends on its combined normalizer. Neither a short vector achieving all odd-prime constraints nor a Roth-quality approximation follows from the unit determinant. [Prime number theorem, Chebyshev normalization](https://dlmf.nist.gov/27.2)

**Global odd index before primitive row reduction.** With \(L=\operatorname{lcm}(1,3,\ldots,4n-1)\), the raw balanced rows \((B,L A_1,L^2 A_2)\) lie in \(\mathbb Z[1/2]^3\). Their exact index there is the odd part of the positive rational \(L^3|D_{n,n}|\), where the odd part is \(r\,2^{-v_2(r)}\). This is an odd positive integer since the determinant is integral at all odd primes. Its logarithm is
\[
                  (12-4\log2)n+o(n).                                  \tag{7}
\]
The rational factor preceding the squared binomial in (2) has logarithm and dyadic valuation \(O(\log n)\). Central binomial estimates show that the binomial expression inside the square has logarithm \(O(\log n)\); its dyadic valuation is \(2n+O(\log n)\) by the binary factorial formula. Thus \(\log|D_{n,n}|=O(\log n)\) and, since \(v_2\binom{2n}{n}=v_2\binom{4n}{2n}\) and the other two factors \(2n-3,2n-1\) are odd, (2) gives \(v_2(D_{n,n})=4n-v_2(n-1)-2v_2(n+1)-v_2(n+2)\). Combine these with \(\log L=4n+o(n)\). In the top prime window the unmodified matrix with columns \(B,L A_1,L^2 A_2\) has local index \(\ell\). Indeed its determinant has valuation \(3-2=1\). The column shear (5) identifies precisely the one condition and shows it places no restriction on the weight-two pair alone.

## The odd index after removing coefficient content

For \(i=0,1,2\) let \(C_{n,i}\) be the odd part of the gcd of all the integer coefficients of \(4^{2n}Q_{n+i,n-i}\), with \(n\ge2\). The scaling is integral since \(4^t\binom{k+t-1/2}{t}\) is integral at every odd prime and has dyadic valuation \(t-v_2(t!)\ge0\). Divide row \(i\) of \((B,L A_1,L^2 A_2)\) by \(C_{n,i}\). Its entries remain integral over \(\mathbb Z[1/2]\), since both \(Q\) and \((B-Q)/(1+x)\) have coefficients divisible there by \(C_{n,i}\). The exact index of these coefficient-normalized rows is
\[
 \frac{\operatorname{oddpart}(L^3|D_{n,n}|)}{C_{n,0}C_{n,1}C_{n,2}},
 \qquad
 \log\!\left(\frac{\operatorname{oddpart}(L^3|D_{n,n}|)}{C_{n,0}C_{n,1}C_{n,2}}\right)
 =\left(12-\log2-\frac{3\pi}{2}\right)n+o(n).                         \tag{8}
\]
Additional gcds of the three specialized entries of an individual row would reduce its index further.

Here is the exact large-prime calculation for the shifted rows. Let \(p\) be an odd prime with \(p^2>6n+12\) and \(p>4i+5\). Write \(n=qp+r\) with \(0\le r<p\), and put \(h=(p-1)/2\), \(s=h+1\). Then
\[
 v_p(C_{n,i})=
 \begin{cases}
 1,&r<i\ \text{or}\ p/2<r<3p/4,\\
 0,&\text{otherwise}.
 \end{cases}                                                          \tag{9}
\]
For \(p>4n\), the constant scaled coefficient is \(\binom{2(n+i)}{n+i}\binom{2(n-i)}{n-i}\), a unit as \(2(n+i)\le4n<p\); neither condition in (9) holds. Suppose \(p<4n\). All positive odd numerator factors \(2k+2j-1\) under consideration are below \(p^2\) because \(k\le2n\), \(j\le n+2\). For a half-binomial of length \(t\), the first \(\lfloor t/p\rfloor\) complete blocks of \(p\) consecutive numerator factors account exactly for \(v_p(t!)\). Thus it is a unit unless the remaining indices \(1\le j\le t\bmod p\) include the class \(j\equiv s-k\pmod p\); if they do, its valuation is one. Also \(\binom{2n}{k}\) is a unit exactly when \(k\bmod p\le R\), where \(R=2r\bmod p\), and otherwise has valuation one since \(2n<p^2\).

If \(R\ge s\), take \(k=s\le R\le2n\). Both half-binomials are units since their residual indices avoid the zero class. If \(R<s\) and \(r\le h\), then \(2r=R<s\), hence \(r+i\le h\) by the bound on \(p\). For \(r\ge i\), both residual lengths \(r\pm i\) are at most \(h\); the coefficient at \(k=0\) is a unit. For \(r<i\), the shorter length wraps to \(p+r-i\ge s\). Any ordinary binomial unit has \(k\bmod p\le R<s\), so the shorter residual block contains \(s-(k\bmod p)\). Every coefficient is divisible by \(p\), and \(k=0\) gives valuation exactly one because the longer half-binomial is a unit.

In the remaining case \(r>h\) and \(R<s\) are equivalent together to \(p/2<r<3p/4\). The longer residual length \(r+i\) is between \(s\) and \(p-1\). Wherever the ordinary binomial is a unit, the class \(s-(k\bmod p)\) occurs in this longer residual block. Again all coefficients are divisible. At \(k=s\le2n\) both half-binomials are units and the ordinary binomial has valuation one. This exhausts all residues, including those within \(i\) of a multiple of \(p\), and proves (9).

For the small primes, the constant coefficient bounds \(v_p(C_{n,i})\le2\lfloor\log_p(2n+4)\rfloor\) by the factorial valuation formula. Primes \(p\le\sqrt{6n+12}\), together with the fixed bound \(p\le4i+5\), therefore contribute \(O(\sqrt n\log n)\). The wraparound condition \(r<i\) in (9) contributes only \(O(\log n)\), since every such prime divides one of \(n,n-1,\ldots,n-i+1\). By the prime number theorem, the remaining band's logarithmic mass divided by \(n\) tends to
\[
 \sum_{j\ge0}\left(\frac1{j+1/2}-\frac1{j+3/4}\right)
 =4\int_0^1\frac{t\,dt}{(1+t)(1+t^2)}=\frac\pi2-\log2.
\]
Indeed the \(j\)-th prime interval is \((n/(j+3/4),n/(j+1/2))\), and all omitted intervals at \(j\ge J\) have combined logarithmic mass \(O(n/J)\). This recovers the balanced content rate and proves it for both shifted rows. Subtracting all three rates from (7) proves (8). [Balanced content calculation, PR 69, equation (6)](https://github.com/alephnan/CatalanTranscendence/blob/1c3007e9ce5975022e3c4ac2dcfd5a04c68c6bed/approaches/periods/work/PER-proposal-alephnan-20261125-primitive-height/content.md) · [Prime number theorem in Chebyshev's form](https://dlmf.nist.gov/25.16#i)

The target of these constructions is the real \(G=L(2,\chi_{-4})\). The exact determinant and local lattice advance an arithmetic test using several actual Padé approximants. Whether all moment denominators can be canceled with sufficiently short integer coefficients remains open.
