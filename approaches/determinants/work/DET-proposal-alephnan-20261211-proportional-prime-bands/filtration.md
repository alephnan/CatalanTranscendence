# Coefficientwise filtration on every fixed band

For any fixed \(K\), all sufficiently large \(n\) and all primes \(p\le2n+1\) with \(n/p<K+1\), the original contact equations force \(p^2\mid B\) and \(p^4\mid C\) coefficientwise. This is the fixed-ratio part of #102, Theorem 1. We give the argument used in the [local lift](proof.md) so the new result can be checked without assuming the unreviewed moving-cutoff theorem. Use the unsigned variable \(x=-z\). [#102, pinned arithmetic filtration](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/prime-filtration.md)

Put \(p=2h+1,\ w=x^p,\ X=x^hf(w)\). Since \(p^2>6n+1\) eventually, the truncated series for \(f\) is \(p^{-2}X+V\), with \(X,V\) integral at \(p\) through degree \(3n\). The coefficients of \(V\) vanish precisely on the removed indices \(h\bmod p\). Multiply contact by \(p^4\) and reduce modulo \(p^2\). This gives \(CX^2=0\) through degree \(3n\), hence \(C=p^2 C'\) since \(2h+n\le3n\) and \(f(w)\) is a unit. Multiplication of the original contact by \(p^2\) now gives
\[
                  B+X C'=0\bmod (p^2,x^{3n-h+1}).                 \tag{6}
\]

**\(p\le n\).** Fix the residue \(s\) of a \(C'\) index. Its exponents are \(s+jp\), where \(j_0=\mathbf1_{s=0}\le j\le j_1=\lfloor(n-s)/p\rfloor\). For a nonempty block write \(k=j_1-j_0+1\). Put \(h+s=r+vp,\ 0\le r<p\) and \(b=1+\lfloor(n-r)/p\rfloor\). The \(k\) rows of (6) at \(r+(b+i)p,\ 0\le i<k\), come after the last \(B\) coefficient in that residue. They exist: if \(n\ge p+h\), the last exponent is at most \(2n+p\le3n-h\) since \(r+bp\le n+p,\ (k-1)p\le n\). Otherwise \(n=p+e,\ 0\le e<h\), and \(k\le2\). For one row \(n+p\le3n-h\) suffices. Two rows require \(0<s\le e,\ r=h+s>e,\ b=1\), and \(r+2p\le h+e+2p\le3n-h\).

Reverse the \(C'\) columns. The matrix is \((u_{a+i+j})_{i,j<k}\), where \(u_\ell=(2\ell+1)^{-2}\) and \(a=b-v-j_1\ge0\). Indeed \(r+(v+j_1)p\le n+h<n+p<r+(b+1)p\). All these rational matrices are positive definite, by integration of a polynomial square against \(t^a(-\log t)\,dt/(4\sqrt t)\) on \((0,1)\). There are only finitely many sizes and offsets for fixed \(K\). For all sufficiently large \(p\) their determinants are units. Equation (6) kills \(C'\) modulo \(p^2\) in every block, and then \(B\).

**\(n<p\le2n+1\).** Write \(n=h+s,\ 0\le s\le h\). In (6) each \(C'_j\) has its own shifted residue. Its first occurrence forces its vanishing modulo \(p^2\) for \(j>s\), as \(B\) has ended. For \(j\le s\), the second occurrence at \(h+j+p\) with coefficient \(1/9\) also does so if \(j\le3s-h-1\). The remaining terms are a polynomial \(T\) supported on \(J=[\max(1,3s-h),s]\). Consequently \(C'=T+p^2C_1,\ B=-x^hT+p^2 B_1\). An empty \(J\) completes the proof. Otherwise \(X(X-x^h)T\) starts after degree \(3n\). Substitution into the original contact leaves
\[
    A+XB_1+X^2C_1+x^hT(2f(w)-1)V=0\pmod{p^2}
\]
through degree \(3n\). Choose \(n<r\le\min(p-1,3n-p)\) and subtract \(1/9\) times row \(r\) from row \(r+p\). The \(A,B_1,C_1\) terms disappear; the potential \(C_1\) index is either \(r+1>n\) or zero, and \(C_1(0)=0\). The entry on \(T_j\) becomes \(V_{r-h-j+p}+V_{r-h-j}/9\). Both terms are regular, and modulo \(p\) this is \((10/36)(r+1-j)^{-2}\).

There are \(\min(h-s,2s-1)\) row nodes and \(v=|J|=\min(s,h-2s+1)\) poles. At least \(2v-1\) nodes are available: use \(3s\le h+1\) and its complement to check the two minima. The nodes are distinct modulo \(p\) and disjoint from the poles after shifting \(r\) to \(r+1\). The double-pole sum has numerator degree at most \(2v-2\), hence its numerator is zero over \(\mathbb F_p\). Evaluating at each pole gives \(T_j=0\bmod p\). In the same *linear* equations modulo \(p^2\), substitute \(T=pT'\) and repeat the argument after division by \(p\). This proves \(C'=B=0\bmod p^2\). Only \(p>5\) and \(p^2>6n+1\) were used in this branch.
