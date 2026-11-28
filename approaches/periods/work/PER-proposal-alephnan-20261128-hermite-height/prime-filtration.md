# Divisibility of the full shifted Hermite–Padé triple

Let
\[
 F(z)=\sum_{k\ge0}\frac{(-1)^k z^k}{(2k+1)^2},\qquad F(1)=G=L(2,\chi_{-4}).
\]
For \(n\ge1\) take \(A,B,C\in\mathbb Z[z]\) of degree at most \(n\), jointly primitive with \(C(0)=0\), satisfying
\[
 A+BF+CF^2=O(z^{3n+1}).                                                     \tag{1}
\]
PR #38 proves that the rational solution space is a line and that its specialized value at \(G\) is nonzero. Fixing the global sign has no effect on the divisibilities. The arguments below apply to every integral triple satisfying (1). [PR #38, kernel theorem, §2](../PER-proposal-alephnan-20261124-hermite-normality/kernels.md)

**Theorem 1.** Put \(x_n=n/(\log(n+2))^{1/3}\), with natural logarithms. For all sufficiently large \(n\) and all odd primes \(x_n\le p\le2n+1\), coefficientwise
\[
                        B\in p^2\mathbb Z[z],\qquad C\in p^4\mathbb Z[z].      \tag{2}
\]
When \(n<p\le2n+1\), (2) already holds for every \(p>5\) with \(p^2>6n+1\). The conclusion applies **before** taking the gcd of the three values at one. The [specialization theorem](specialization.md) accounts for that gcd.

## The first two powers

Assume first that \(p^2>6n+1\). Work in truncated series through degree \(3n\) over \(\mathbb Z_{(p)}\) after each indicated clearing. Write \(h=(p-1)/2\), \(\epsilon=(-1)^h\), \(w=z^p\), and
\[
 F(z)=p^{-2}X(z)+V(z),\qquad X(z)=\epsilon z^h F(w).
 \tag{3}
\]
Indeed the singular summands have index \(h+ip\) and denominator \(p^2(2i+1)^2\). The remaining coefficients of \(V\) are integral at \(p\), with zero at the removed indices. The coefficients of \(F(w)\) needed here are also integral at \(p\).

Multiplying (1) by \(p^4\) and reducing modulo \(p^2\) yields \(CX^2=0\bmod z^{3n+1}\). Since \(F(w)\) has constant coefficient 1 and \(n+2h\le3n\), all coefficients of \(C\) are multiples of \(p^2\). Put \(C'=C/p^2\). Multiplying (1) by \(p^2\) now yields
\[
          B+\epsilon z^hF(w) C'=0\pmod {p^2,\ z^{3n-h+1}}.                 \tag{4}
\]
Here one cancels the unit \(F(w)\) and shifts the truncation by \(h\). A final assertion \(C'=B=0\bmod p^2\) proves (2).

## Primes at most the index

Suppose \(p\le n\). Decompose (4) into the residue classes of powers of \(z\) modulo \(p\). For \(s\in\{0,\ldots,p-1\}\) put \(r=(h+s)\bmod p\) and \(u=\lfloor(h+s)/p\rfloor\). The \(C'\) entries in this block have indices \(s+jp\), starting with \(j_0=\mathbf1_{s=0}\) and ending with \(j_1=\lfloor(n-s)/p\rfloor\). Their count is \(k=\max(0,1+j_1-j_0)\). The \(B\) entries have indices \(r+ip\) with \(0\le i<b=1+\lfloor(n-r)/p\rfloor\).

There are enough equations to use the \(k\) consecutive rows \(i=b,\ldots,b+k-1\) after the last \(B\) entry. To check the end of this range, \(r+bp\le n+p\). For \(n\ge p+h\) we have \((k-1)p\le n\), hence \(r+(b+k-1)p\le 3n-h\). Otherwise write \(n=p+d\) with \(0\le d<h\). If \(k\le1\), \(n+p\le3n-h\) suffices. If \(k=2\), then \(s\le d\) and \(s>0\), so \(r=h+s>d\) and \(b=1\). The last exponent \(r+2p\le h+d+2p\le3n-h\). These cases exhaust the possibilities.

After reversing the \(C'\) columns and removing row and column signs, these \(k\) equations have the Hankel matrix
\[
 \left(\frac1{(2(e+i+j)+1)^2}\right)_{0\le i,j<k},
 \qquad e=b-u-j_1\ge0.                                                    \tag{5}
\]
For the last inequality, the largest shifted exponent \(r+(u+j_1)p\) is at most \(n+h<n+p\). The first available exponent \(r+bp\) strictly exceeds \(n\), so the next one \(r+(b+1)p\) exceeds \(n+p\). The entries of (5) are moments of the positive measure \(x^e(-\log x)\,dx/(4\sqrt{x})\) on \((0,1)\). Its determinant is a strictly positive rational number, by integrating the square of any nonzero real polynomial.

Set \(t=1+n/p\). The size of (5) and all its moment indices are \(O(t)\), uniformly over the residue classes. Each entry has modulus at most 1. Clearing denominators in a row uses a factor at most \(\operatorname{lcm}(1,\ldots,\lceil c t\rceil)^2\) for an absolute constant \(c\). The determinant expansion and \(L!\ge\operatorname{lcm}(1,\ldots,L)\) therefore bound the numerator and denominator of every determinant (5) by \(\exp(O(t^2\log(t+2)))\). In our stated window \(t\le1+(\log(n+2))^{1/3}\), so this bound is \(n^{o(1)}<p\) eventually. Each matrix (5) is invertible modulo \(p^2\). Its equations give zero for all \(C'\) coefficients in that block, and the earlier rows give zero for \(B\). Empty \(C'\) blocks need only the earlier rows. This proves (2) in this range. At finite \(p\le n\) the same argument works whenever the indicated finite Hankel determinants are \(p\)-units.

## Larger primes and the second use of the contact equations

Suppose \(n<p\le2n+1\), so \(n=h+s\), with \(0\le s\le h\). Distinct monomials of \(C'\) occupy distinct residue classes modulo \(p\). In (4), the first occurrence of \(C'_j\) at \(z^{h+j}\) is inside the truncation. For \(j>s\) there is no \(B\) term, so \(C'_j=0\bmod p^2\). For \(1\le j\le s\) the next occurrence, with coefficient \(-\epsilon/9\), lies in the truncation if \(j\le 3s-h-1\). There \(B\) has ended, and the coefficient is a unit for \(p>5\). Hence for some \(K(z)\) supported in
\[
               J=\{\max(1,3s-h),\ldots,s\}
\]
we can write
\[
            C'=K+p^2 C_1,\qquad B=-\epsilon z^h K+p^2 B_1                 \tag{6}
\]
with \(B_1,C_1\in\mathbb Z[z]\) of degrees at most \(n\) and \(C_1(0)=0\). One can take \(K\) to be the terms of \(C'\) at these indices. If \(J\) is empty the proof is complete. Otherwise, the potentially negative-power contribution \(p^{-2}X(X-\epsilon z^h)K\) vanishes exactly through degree \(3n\), by the lower endpoint of \(J\). Substituting (6) in (1) and reducing gives
\[
 A+XB_1+X^2C_1+\epsilon z^h K(2F(w)-1)V
                 =0\pmod{p^2,\ z^{3n+1}}.                                \tag{7}
\]

Take \(n<r\le\min(p-1,3n-p)\), so both \(r,r+p\) are eligible rows. There is no \(A\) term. The \(X^2C_1\) entries are also absent, since the required \(C_1\) index is \(r+1\bmod p\), either greater than \(n\) or zero where \(C_1(0)=0\). The \(XB_1\) entries have a single coefficient at index \(r-h\), and their ratio is \(-1/9\). Adding the second row to \(1/9\) times the first thus gives
\[
 \sum_{j\in J} K_j\left(V_{r-h-j+p}-\frac19 V_{r-h-j}\right)=0\bmod p^2 .
                                                                            \tag{8}
\]
Here \(2F(w)-1=1-2w/9+O(w^2)\). All indicated \(V\) entries are regular, since \(r+1-j\not\equiv0\bmod p\). Also \(r-h-j\ge1\), and \(V_{r-h-j+p}\equiv -V_{r-h-j}\bmod p\). Dividing out fixed units, (8) modulo \(p\) says that
\[
                   \sum_{j\in J}\frac{(-1)^j K_j}{(r+1-j)^2}=0 .           \tag{9}
\]
The removed factor includes \(10/9\), which explains the hypothesis \(p>5\).

Write \(v=|J|=\min(s,h-2s+1)>0\). The number of these distinct residues \(r\) is \(\min(h-s,2s-1)\), at least \(2v-1\). If \(3s\le h+1\), both sides give \(2s-1\) for the smaller count. If \(3s>h+1\), the comparison is \(h-s\ge2(h-2s+1)-1\). After a common denominator is taken in (9), the numerator has degree at most \(2v-2\). Its \(2v-1\) zeros force it to vanish identically over \(\mathbb F_p\). Evaluating the cleared numerator at each distinct pole \(r=j-1\) gives \(K_j\equiv0\bmod p\). Return to the **linear** equations (8) modulo \(p^2\), substitute \(K=pK_1'\), divide by \(p\), and repeat the same root count. It gives \(p^2\mid K_j\) for every \(j\). Equation (6) finishes the proof.
