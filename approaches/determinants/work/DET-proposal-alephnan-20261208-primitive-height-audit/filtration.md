# Filtration needed outside the audited band

**Proved here to the scope used in the budget.** Fix \(0<\delta<1\). For all sufficiently large \(n\) and every odd prime \(\delta n\le p\le2n+1\), every integral shifted contact triple satisfies \(p^2\mid B,\ p^4\mid C\) coefficientwise. The proportional cutoff is sufficient for the limiting prime mass. The earlier #102 proves a stronger moving window. The following argument uses its residue grouping and includes the needed proof. [#102, original filtration](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/prime-filtration.md)

Retain \(x=-z,\ p=2h+1,\ X=x^hf(x^p)\) and the notation of the [band proof](band.md). For fixed \(\delta\), \(p^2>6n+1\) and \(p>5\) eventually. As \(h\le n\), the first two clearings there apply throughout the range. They give \(C=p^2C'\) and
\[
                     B+C'X=0\bmod p^2
                 \quad\text{through degree }3n-h.                       \tag{8}
\]
The remaining assertion is \(C'=B=0\bmod p^2\).

**Below the index.** Suppose \(p\le n\). In one residue \(0\le u<p\), the possible \(C'\) coefficients are at \(u+jp\) for \(j_0=\mathbf1_{u=0}\le j\le j_1=\lfloor(n-u)/p\rfloor\). Let \(k=j_1-j_0+1\) and omit empty blocks. Put \(h+u=r+vp,\ 0\le r<p\). The \(B\) block at \(r\) ends before \(r+bp\), where \(b=1+\lfloor(n-r)/p\rfloor\). Use rows \(r+ip\) with \(i=b,\ldots,b+k-1\), after \(B\) has ended.

These rows fit. One has \(r+bp\le n+p\) and \((k-1)p\le n\). For \(n\ge p+h\) this gives \(r+(b+k-1)p\le2n+p\le3n-h\). Otherwise \(n=p+a,\ 0\le a<h\), so \(k\le2\). For \(k=1\), \(n+p\le3n-h\) suffices. For \(k=2\), \(0<u\le a,\ r=h+u>a,\ b=1\), and the last exponent is at most \(h+a+2p\le3n-h\).

After reversing the \(C'\) columns the selected square matrix is
\[
       \left((2(e+i+j)+1)^{-2}\right)_{i,j=0}^{k-1},\qquad e=b-v-j_1 .
\]
Here \(e\ge0\) because \(r+(v+j_1)p=h+u+j_1p\le h+n<n+p<r+(b+1)p\). Each matrix is positive definite over \(\mathbb R\). Its quadratic form integrates the square of a nonzero polynomial against \(y^e(-\log y)\,dy/(4\sqrt y)\) on \((0,1)\). In fact \(e=1+\lfloor(n-u-h)/p\rfloor-\lfloor(n-u)/p\rfloor\in\{0,1\}\), and \(k\le1+1/\delta\). There are finitely many rational matrices for this fixed \(\delta\). Their entries and nonzero determinants are \(p\)-integral, with unit determinants, for all sufficiently large \(p\). Hence the selected equations force all coefficients of \(C'\) to vanish modulo \(p^2\). Equation (8) then gives the same conclusion for \(B\).

**Above the audited band.** Suppose \(3n/2<p\le2n+1\). Write \(n=h+s\). For \(s=0\) the first hit \(h+j>n\) eliminates every \(C'_j,\ j\ge1\). Otherwise \(1\le s\) and \(3s\le h+1\). In (8) the first hits restrict \(C'\bmod p^2\) to \(T\) supported on \(1,\ldots,s\) and give \(B\equiv-x^hT\). The term \(X(X-x^h)T\) starts at degree \(2h+p+1=2p>3n\). The same substitution and row subtraction as in the [band proof](band.md) give a double-pole sum in \(r+1\) with distinct poles \(1,\ldots,s\). Take \(r=n+1,\ldots,3n-p\). These \(2s-1\) rows satisfy \(r\le2h\), have a second occurrence at \(r+p\), and avoid every pole. Their common nonzero scalar modulo \(p\) is \(10/36\). The cleared numerator has degree at most \(2s-2\), hence all \(T_j\) vanish modulo \(p\). The same linear equations modulo \(p^2\) give the second power. For \(n<p\le3n/2\) the required filtration is already proved in the [local argument](band.md).

**Order of limits.** For \(k=4\) at a nonzero quadratic coefficient, or \(k=2\) at a nonzero linear coefficient, take logs of the guaranteed surviving factors at primes \(\delta n\le p\le2n+1\), using the two-power improvement on \(L_n\). In the notation of the [criteria](criteria.md),
\[
 \frac{\log H_n+E'_{k,n}}{n}
    \ \ge\ k\,\frac{\vartheta(2n+1)-\vartheta(\delta n)}{n}+o(1).
\]
For each fixed \(\delta\), the lower limit along the specified indices is at least \(k(2-\delta)\). Letting \(\delta\downarrow0\) gives \(2k\). This proves the arithmetic height floor used in (6) without requiring a uniform determinant bound as \(\delta\) varies. [Prime number theorem](https://dlmf.nist.gov/25.16.E3)
