# A finite algebraic family of shrinking arguments cannot represent a nonzero period

Let \(D(z)=\Im\operatorname{Li}_2(z)+\log|z|\arg(1-z)\) be the Bloch–Wigner dilogarithm, with \(D(0)=0\). Write \(G=D(i)=\sum_{k\ge0}(-1)^k/(2k+1)^2>0\). Real parameter values below approach zero from above.

**Theorem.** Fix finitely many complex algebraic-function germs \(z_j(t),c_j(t)\) over \(\mathbb C(t)\) on a positive interval \(0<t<\epsilon\). Choose any Puiseux branches there, assume \(z_j(t)\to0\), and allow poles of unbounded prescribed order in the weights. If
\[
 F(t)=\sum_{j=1}^m c_j(t)D(z_j(t))
\]
agrees with an algebraic-function germ \(a(t)\) at infinitely many distinct \(t\downarrow0\), then \(F(t)=a(t)=0\) identically near zero. In particular no such family can take the value \(G\) on an infinite sequence, even if the sequence is very sparse. The coefficient field \(\mathbb C\) can contain the target constant. There is no hypothesis about Bloch-group identities, algebraic-specialization heights, signs of the weights, or rationality of the sampling points.

The same conclusion holds for finite sums of products of small-argument classical polylogarithms, their complex conjugates and nonnegative integer powers of logarithms of absolute values of nonzero algebraic functions. Every product must contain at least one polylogarithm \(\operatorname{Li}_k(z(t))\) or its conjugate, with positive integer \(k\) and \(z(t)\to0\). Multipliers may be algebraic. For \(D\), use its displayed formula and \(\arg(1-z)=\Im\log(1-z)\) near zero. A finite union of such families satisfies the same obstruction for any fixed nonzero constant, by the pigeonhole principle.

## 1. Equality on the sample sequence is a germ identity

Adjoin the finitely many germs, including their reflected conjugates \(f^*(t)=\overline{f(\bar t)}\) and \(a(t)\), to \(\mathbb C(t)\). These generate a finite extension, the meromorphic function field \(K=\mathbb C(C)\) of a connected compact smooth curve \(C\). Our selected branches lie at one point \(P\) above \(t=0\). Locally choose a coordinate \(s\) with \(t=s^e\) by absorbing a holomorphic unit into the parameter. Choose the determination with \(s>0\) on the sampling ray. Every input is then a meromorphic germ in \(s\). Identically zero polylogarithm arguments contribute zero and can be discarded.

If \(z(s)=s^u v(s)\) with \(u>0\) and \(v(0)\ne0\), then \(\log|z(s)|=u\log s+\log|v(0)|\) plus a convergent Taylor series with zero constant along the ray. The corresponding statement allows signed \(u\) for other logarithms. The polylogarithms of small arguments and their reflected conjugates are convergent Taylor germs. Thus \(F-a\) has the form \(\sum_{j=0}^J b_j(s)(\log s)^j\), with meromorphic germs \(b_j\) at zero. If some \(b_j\ne0\), the lowest Laurent exponent among them gives a nonzero polynomial in \(\log s\); all terms of next and higher exponent, divided by that lowest power of \(s\), are \(O(s(1+|\log s|)^J)\). The leading polynomial cannot vanish along any sequence tending to zero. This proves the asserted identity of germs, after holomorphic complexification on a sector by using \(f^*\) for conjugates. This step uses neither a density assumption nor an identity theorem across a singular boundary point.

## 2. Iterated logarithmic integrals and meromorphic coefficients

Consider the finitely generated group of all nonzero multiplicative letters \(z,1-z\), their reflected conjugates, and the arguments of the other logarithms and their reflected conjugates, modulo \(\mathbb C^\times\) in \(K^\times\). It is free abelian, since the divisor map embeds it in the free group on the points of \(C\). Choose representatives \(g_1,\ldots,g_h\) for a basis. Their divisor columns \((\operatorname{ord}_Q g_i)_Q\) are linearly independent over \(\mathbb Q\) because a meromorphic function with zero divisor on \(C\) is constant. The case \(h=0\) gives only constant letters, and every shrinking argument then vanishes identically.

Write \(\omega_i=dg_i/g_i\). For a word \(w=i_1\cdots i_k\) define \(I_{\varnothing}=1\) and
\[
 d I_{iw}=\omega_i I_w.
\]
At \(P\) choose the local primitive whose expansion in powers of \(s\) and \(\log s\) has zero coefficient on \(s^0(\log s)^0\), for each nonempty word. This is well defined. Each \(\omega_i\) has at most a simple pole at \(P\), and integrating a polynomial in \(\log s\) times \(ds/s\) or a nonnegative power of \(s\) times \(ds\) preserves expansions with no negative powers of \(s\). The coefficients remain convergent on a sufficiently small punctured sector. Termwise integration or the differential equation with this normalization gives the usual shuffle formula for products of the \(I_w\). In particular the span of nonempty words is closed under products. For the normalization, a product of terms with no negative powers and zero regularized constant has zero regularized constant.

**Lemma.** The words \(I_w\), including the empty word, are linearly independent over \(K\).

For a based loop \(\gamma\) avoiding the finite singular locus, let \(\Delta_\gamma\) denote the continued germ minus the original germ and \(p_i(\gamma)=\int_\gamma\omega_i\). A small based loop about \(Q\) gives \(p_i(\gamma)=2\pi i\operatorname{ord}_Q g_i\). Write \(V_k\) for the constant span of words of length at most \(k\), with \(V_{-1}=0\). For length \(k\ge1\), differentiating the defining primitive along continuations gives
\[
 \Delta_\gamma I_{i_1\cdots i_k}
 =p_{i_k}(\gamma) I_{i_1\cdots i_{k-1}}\pmod{V_{k-2}}.
\]
For \(k=1\) this is the integral of the closed one-form. For successive lengths use \(d\Delta_\gamma I_{iw}=\omega_i\Delta_\gamma I_w\); primitives of \(\omega_i I_{w'}\) equal \(I_{iw'}\) up to constants. Constants are included in the error for \(k\ge2\). This also shows that one such difference lowers the length by at least one.

Take a \(K\)-linear relation of maximal word length \(k\). Applying \(k\) successive differences kills every shorter word. The coefficient functions pass through every difference since they are single valued on \(C\). What remains is the contraction of the tensor of length-\(k\) coefficients with \(k\) period vectors, in reverse word order. The period vectors from loops around the divisors span \(\mathbb C^h\) by the column independence proved above. Their pure tensor products therefore span \((\mathbb C^h)^{\otimes k}\). All length-\(k\) coefficients vanish in \(K\). Descend on \(k\) to prove the lemma. The order of the loops matters in general and the argument uses every ordered tuple.

## 3. The coefficient of the empty word

Every logarithm of an algebraic function on our sector is a constant plus an integral linear combination of \(I_i\), by its logarithmic derivative. For a letter \(1-z\) with \(z(P)=0\), the small logarithm has zero regularized constant, so its representation has no empty word. The same is true after reflected conjugation. For \(\log|g|\) along the ray use one half the logarithms of \(g\) and \(g^*\), with compatible constants. Its representation may have an empty word.

The series \(\operatorname{Li}_1(z)=-\log(1-z)\) starts in the span of length-one words. For \(k\ge2\) use \(d\operatorname{Li}_k(z)=\operatorname{Li}_{k-1}(z)\,dz/z\) and \(dz/z\) an integral combination of the \(\omega_i\). Integration expresses \(\operatorname{Li}_k(z)\) in words of length \(k\): its zero at \(P\) fixes the integration constant. Products are evaluated by shuffle. Each product in the theorem contains a small polylogarithm, so every resulting word has strictly positive length. Hence \(F\) is a \(K\)-linear combination of nonempty words. The identity \(F=a(t)I_\varnothing\) from §1 and the lemma force \(a(t)=0\) and \(F=0\). This proves the theorem.

**Boundaries of the statement.** The hypothesis that every product contains a vanishing polylogarithm matters. Pure logarithms can telescope to a constant, e.g. \(\log|2t|-\log|t|=\log2\). Allowing division of vanishing words also allows a function divided by itself. The fixed-family and algebraic-input hypotheses matter separately. The nonzero weight \(G/D(it)\) gives a numerical representation with one shrinking argument for all sufficiently small \(t>0\), and the theorem shows this weight is transcendental over \(\mathbb C(t)\). The finite five-term identity \(2D(i)=D(i/2)+2D((2+i)/5)\) and iterated subdivisions with a varying combinatorial description are compatible with the result. The argument classifies a proposed representation of the actual number. It does not decide its algebraic degree.

The proof uses basic facts about meromorphic functions on a compact curve, the classical power series of \(\operatorname{Li}_k\), and the monodromy calculation above. For the corresponding independence and shuffle results on a punctured projective line and their relationship to the Bloch–Wigner function, see Brown, §1 and Theorems 1.1–1.2. [Brown, *Single-valued hyperlogarithms and unipotent differential equations*](https://www.ihes.fr/~brown/RHpaper5.pdf) · [Zagier, *Polylogarithms, Dedekind zeta functions and the algebraic K-theory of fields*, §2](https://people.mpim-bonn.mpg.de/zagier/files/scanned/PolylogsDedekindZetaAndKTheory/fulltext.pdf)
