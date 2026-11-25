# Differential order of the function in the small-argument identity

Retain \(H_R\), \(W_R\), and \(B_{N,R}\) of [the descent construction](descent.md). Although \(H_R\) uses only classical weight-two functions, its scalar differential order grows with the target scale.

**Theorem 6.** Every \(w\in W_R\) yields two distinct nonreal singular points of the continued function \(H_R\), at \(T=w/R\) and \(T=\bar w/R\). For every integer \(R\ge32\), every nonzero homogeneous linear differential operator over \(\mathbb C(T)\) annihilating \(H_R\) has order greater than \(7R/256\). For \(R\) a power of two the lower bound improves to \(7R/128\). These conclusions refer to the explicit holomorphic interpolation in Theorem 2. Alternative descriptions of the number \(G\) may use different functions.

**Local monodromy.** At \(T=w/R\) only the term for \(w\) has a singular letter there. All \(B_{N,R}\) have their finite singularities on the positive real axis. The distinct Gaussian denominators have negative imaginary part and their conjugates have positive imaginary part. Near this point put \(s=RT/w\). The logarithmic term in \(\operatorname{Li}_2(s)\) has coefficient \(-\log s\), as follows from differentiation of the dilogarithm reflection formula or from \(d\operatorname{Li}_2(s)=-\log(1-s)\,ds/s\). The coefficient of \(\log(1-s)\) in the \(w\)-term of \(H_R\) is
\[
 -\frac{c_w}{2i}\left(\log s+\tfrac12 B_{N,R}(T)\right),\qquad N=|w|^2 .
\]
An additive constant in the local coefficient from another determination of the logarithms has no effect below. The coefficient cannot vanish identically since its derivative has residue 1 at zero and \(B'_{N,R}\) is analytic there. The conjugate argument gives the upper-half-plane singularity. Continuing around the point, transporting the difference back along the same path, and differentiating gives a nonzero constant multiple of
\[
 L_N(T)=2/T+B'_{N,R}(T).
\]
This expression is rational and independent of the return path. At a common ordinary basepoint, analytic continuations of a solution of a rational scalar homogeneous differential equation stay in its solution space. Consequently the dimension of the span of any such rational derivatives is at most the order of that equation.

**A matrix of residues.** For any integer \(R\ge32\), let \(D\) be the largest power of two at most \(R/2\), so \(R/4<D\le R/2\). Take integers \(D\le x\le9D/8\), a set of size \(m=D/8+1\). The additive branch starting at \(1-i\) visits \(x-i\), which has modulus below \(R\). Its square \(w_x=(x-i)^2\) is already normalized and has modulus \(x^2+1\ge D^2+1>R\). It is a terminal denominator of positive weight. The norms \(N_x=(x^2+1)^2\) are distinct. Throughout this range \(\lfloor\log_2N_x\rfloor=e=4\log_2 D\), since
\[
 1<\frac{N_x}{D^4}\le ((9/8)^2+1/D^2)^2<2.
\]
The integers \(j_x=\lfloor RN_x/D^4\rfloor\) belong to \([R,2R)\) and successive values differ by at least eight. The derivative of \(R(x^2+1)^2/D^4\) on this interval is at least \(4R/D\ge8\).

The negatives of the residues of \(L_{N_x}\) at \(T=k/R\) for \(R<k\le2R\) are
\[
 e+\mathbf1_{k\le j_x}+\mathbf1_{v_x\ne0,\ k=1/v_x},
 \qquad  v_x=(RN_x-j_x2^e)/(RN_x).
\]
The last term comes from a single remaining logarithm. Delete every row \(k\) where any last term is present. This removes at most \(m\) rows. There are \(m-1\) disjoint integer intervals \((j_{x-1},j_x]\), each of length at least eight, so at least \(m-1-\lfloor m/8\rfloor\) of them have a surviving row. Choose one in each. Along the ordered columns the surviving row has constant background \(e\) and one unit step starting exactly at its own column \(x\). Their successive column differences form distinct coordinate vectors. Writing \(h=D/8\), an even integer, we have \(\lfloor(h+1)/8\rfloor\le h/8\). The rank is at least \(7D/64>7R/256\), and it is at least \(7R/128\) when \(D=R/2\). This proves the order assertion. ∎

The number of singularities alone does not control differential order. The rank argument uses the particular logarithms introduced to express all terms at small arguments. It shows explicitly which part of this representation makes a uniform specialization estimate more demanding.
