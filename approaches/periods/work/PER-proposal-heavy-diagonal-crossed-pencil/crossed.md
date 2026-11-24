# Residual pencil in the original crossed band at slope eight

Set $h=k=8n$. This answers the concrete finite-field question left in [#30, §6](https://github.com/alephnan/CatalanTranscendence/blob/d074ef753286edf5c5a45a29d1e51598ae6d4866/approaches/periods/work/PER-proposal-triangle-terminal-residue/proof.md), without claiming nonvanishing for all primes. The [other disjoint strips](block-strips.md) already give an unconditional positive score at eight. This narrower calculation identifies exactly what is **still unknown in the originally proposed band**.

## 1. Divide before reducing

For a prime $4(18n-2)/5<p<16n$, put
$$
 N=(p-1)/2,\quad \epsilon=(-1)^N,\quad e=(16n-p+1)/2,\quad K=p-1-8n=N-e .
$$
For an entry $8n\le m\le10n-2$ let $q=p-1-m$. Then
$$
 q_{\min}=p-10n+1=K-2(n-1)\le q\le K<N,\qquad 0\le e-1\le q_{\min}.
$$
Indeed $q_{\min}-e+1=(3p-36n+3)/2>18n/5-9/10>0$; the interval is empty if it contains no prime. All factorials $(2v+1)!$ with $0\le v\le K$ are units.

Use the notation of [the real/primitive normalization](proof.md) and [the raw recurrence](block-strips.md). The whole raw moment range is above $p/2$ and below $5p/4$. In the beta product $v_p(B_n)=n$: $(1/2)_h,(1/2)_k$ each have one multiple of $p$ in their numerator, $d!$ has valuation one, the numerator shifts and $i!$ are units, and $[d+1,d+2n-2]$ contains no multiple of $p$. The weighted slopes $b'_m=(1/2)_m(1/2)_k/(m+k)!$ likewise have valuation one; here the two half-integer products each contribute one and $(m+k)!$ exactly one. Set $v=p^2u_p$. The terminal residue in #30 gives $v\equiv-5\epsilon/6\bmod p$. For $p\le v_0\le18n-2$ we have $p^2u_{v_0}\equiv v\bmod p^2$: increments at $p\le\ell<v_0$ have factorial numerator valuation at least four and $\lfloor(4\ell+3)/p\rfloor=4$. The strict range $\ell\le18n-3$ ensures the last floor, including endpoints. The first displayed valuation in [#30's residue proposition](https://github.com/alephnan/CatalanTranscendence/blob/d074ef753286edf5c5a45a29d1e51598ae6d4866/approaches/periods/work/PER-proposal-triangle-terminal-residue/residue.md) gives integrality below $p$ as well.

In the affine matrix with $Y=p^2X$ (each raw coefficient of $X$ remains $b_\ell$ and constant becomes $p^2a_\ell$), subtract $v$ times the slope from the constant to isolate the correction. Every weighted entry is divisible by $p$: below $p$ each raw $b_\ell$ contains $p$, and for raw indices at least $p$ the correction vanishes even modulo $p^2$. Divide **all** rows by $p$. With $B_m=b'_m/p\bmod p$ and $C_m$ its divided constant, the monic reduction is
$$
 \overline{\Phi_p(Y)}=
 \frac{\det [C_{8n+i+j}+Y B_{8n+i+j}]}{\det[B_{8n+i+j}]},
 \qquad \Phi_p(Y)=p^{2n}M(Y/p^2)\in\mathbb Z_{(p)}[Y].
 \tag{1}
$$
The denominator is a unit by the leading determinant valuation. Merely knowing the earlier *undivided* residue would not justify (1).

## 2. Two fixed rational series and one shared difference

Define, over $\mathbb Q$ and independently of $p,n$,
$$
 c_j=\frac{(6j+1)(4j)!}{16^j(2j+1)!(j!)^2},\qquad
 E(x)=\sum_{j\ge0}\frac{j!}{(3/2)_j}\Big(\sum_{i=0}^j c_i\Big)x^j,\qquad
 F(x)=\sqrt{1-x}\,E(x),\qquad J(x)=\sum_{j\ge0}\frac{x^j}{j+1/2}.
$$
Only coefficients through $K$ are used modulo $p$; all their denominators are units. Then
$$
 B_m=-\frac{\epsilon}{4}[x^q]\,(1-x)^{e-1}J(x),\qquad
 C_m=[x^q]\,(1-x)^{e-1}\left(\frac5{24}J(x)-\frac16 F(x)\right).              \tag{2}
$$
In particular the constant has **no** character sign. Reversing both rows and columns replaces the original index $K-i-j$ by $q_{\min}+i+j$, preserving determinant. Thus (1) is formed from two fixed sequences and the same order-$e-1$ backward difference, not from a new sequence for each prime.

**Constant correction.** For a lower raw index $\ell=p-1-j<p$, reflection of the terminal increments (signed as $d_\ell=u_\ell-u_{\ell+1}$) gives
$$
 p^2 u_\ell-v=p^2\sum_{\ell\le b<p}d_b\equiv\frac16\sum_{i\le j}c_i,\qquad
 b_\ell/p\equiv-\frac{4^j(j!)^2}{(2j+1)!}=-\frac{j!}{(3/2)_j}.
$$
The first identity uses the factorial computation in [#30, residue §1, (3)](https://github.com/alephnan/CatalanTranscendence/blob/d074ef753286edf5c5a45a29d1e51598ae6d4866/approaches/periods/work/PER-proposal-triangle-terminal-residue/residue.md): for $i>\lfloor p/4\rfloor$ up to $K$, $p\mid(4i)!$ and the denominators are units. The second follows from $(p-1-j)!\equiv(-1)^{j+1}/j!$, the corresponding stripped formula for $(2\ell)!$, and $4^{p-1}\equiv1$. The shift coefficient satisfies $(-1)^s\binom{k}s\equiv\binom{K+s}{s}$. In this convolution all lower shifts have $s\le q\le K<k$, so no extra terms occur. The divided correction equals $-[x^q]\,(1-x)^{-K-1}E/6$. Since $-K-1\equiv e-1/2\bmod p$, that equals $-[x^q]\,(1-x)^{e-1}F/6$ through the degree required.

**Slope.** The beta moment and factorial reflection give
$$
 B_m=-\frac{(q+K+1)!}{(3/2)_q(3/2)_K}
     =-\frac{(K+1)!}{(3/2)_K}\frac{(K+2)_q}{(3/2)_q}.
$$
Indeed $(1/2)_m/p\equiv(-1)^q/(3/2)_q$ and likewise for $k$; $(m+k)!/p\equiv(-1)^{q+K+1}/(q+K+1)!$. Now $K+2\equiv3/2-e$, so the last ratio is $(3/2-e)_e/(q+3/2-e)_e$. The partial-fraction identity
$$
 \frac1{(y)_e}=\frac1{(e-1)!}\sum_{\ell=0}^{e-1}\frac{(-1)^\ell\binom{e-1}{\ell}}{y+\ell}
$$
follows by the residues at $y=0,-1,\ldots,1-e$ and decay at infinity. All divisions here are valid: the reversed denominators are $q-j+1/2$ for $0\le j<e$, with $0\le q-j\le K<N$. Reversing the summation gives $[x^q]\,(1-x)^{e-1}J$ times
$$
 -\frac{(K+1)!(1/2)_{e-1}}{2(3/2)_K(e-1)!}
 =-\frac{N!}{2(3/2)_{N-1}}
 =-\frac{\epsilon}{4}.
$$
For the first simplification, $(3/2)_{N-1}=(3/2)_K(1-e)_{e-1}$ and $N!=(K+1)!(3/2-e)_{e-1}$ modulo $p$; for the second, $(1/2)_N\equiv(-1)^N N!$. Finally $C_m=vB_m+\text{correction}$ gives (2).

As an independent coefficient check, set $H_j=(6j+1)\binom{4j}{2j}/(2(2j+1)4^j)$, $H(x)=\sum H_j x^j$. Directly from the coefficients of $E$,
$(j+1/2)E_j-jE_{j-1}=H_j$ (take $E_{-1}=0$). It follows that $x(1-x)E'+(1/2-x)E=H$ and $xF'+F/2=H/\sqrt{1-x}$. Thus $[x^q]F=[x^q]\,(H/\sqrt{1-x})/(q+1/2)$.

## 3. Exact exception and what is not proved

Let $t_p=\mathrm{ord}_{Y=0}\overline{\Phi_p}$. By (1), some scaled coefficient of index $t_p$ is a unit, so $v_p(A)\ge2(n-t_p)$. Ordinary rank of the constant matrix does **not** determine this algebraic multiplicity; a regular pencil may have nilpotent Jordan blocks at zero.

At $(n,p)=(89,1381)$ the replay computes directly from the original factorial recurrence modulo $p^3$ *before* row division. The divided constant and leading determinants are respectively $950128$ and $1149864\bmod p^2$. Thus the monic constant is $1208375=875p\bmod p^2$, valuation exactly one. The leading denominator exponent is **exactly $177=2n-1$**: the constant forces it, whereas every higher monomial costs at most $2n-2$ by integrality of (1). Furthermore the divided determinant at $Y=p$ is $1887827\bmod p^2$; subtracting its value at $0$, dividing by $p$ and normalizing by the leading unit gives linear coefficient $1263\bmod p$. Thus $t_p=1$ here, by an actual coefficient, not by a rank inference. The [replay](replay.py) also compares all constant and slope entries of the raw and fixed-sequence constructions at every one of 139 crossed-band pairs for $1\le n\le30$.

For reference, if one discards the new [repeated-block strips](block-strips.md), the precise sufficient condition to close the old slope-eight deficit **using this crossed band** is
$$
 \liminf_n \frac1{n^2}\sum_{4(18n-2)/5<p<16n}(n-t_p)\log p
 >\delta,\qquad \delta=-\frac{R(8)+C(8)}4,\qquad
 0.067442735418<\delta<0.067442735419 .
$$
A uniform $t_p\le n/8$ on $(16-2/25)n<p<16n$ for all sufficiently large $n$ would suffice, since $0.08\cdot7/8=0.07>\delta$ by the prime number theorem. We do **not** prove this multiplicity estimate or a positive-density statement in this particular band. The fully nonsingular-for-all-primes variant is false. At $a=8$ the separate band $(17/2)n<p<9n$ already bypasses both questions.
