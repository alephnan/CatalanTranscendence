# A reflected conductor-four family

Put \(g=G/2,\ \kappa=\pi^2/16,\ F(t)={}_2F_1(1/2,1/2;1;t)\), and
\[
 L=t(1-t)\partial_t^2+(1-2t)\partial_t-\tfrac14,\qquad
 c_j=\binom{2j}j^2/16^j,\qquad
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2.
\]
Thus \(F(t)=\sum c_jt^j\). In the original variable \(x\) let \(B(x)\) be the rational Taylor solution of
\(x(1+16x)^2B''+(1+16x)^2 B'-4B=1+16x\), \(B(0)=0,\ B'(0)=1\).
Define
\[
 h(t)=-\tfrac14\sqrt t\sum_{j\ge0}e_jt^j+\kappa F(t)
     =\frac{B((t-1)/16)}{\sqrt t}+gF(1-t) .                           \tag{1}
\]
The equality on \(0<t<1\) is the real connection from #36/#81 divided by \(\sqrt t\). Both square roots below are positive on that interval. With \(w=\sqrt t\), the operator \(w^2(w^2-1)\partial_w^2+w(w^2+1)\partial_w-1\) sends \(w h(w^2)\) to \(-4w^3 Lh\). Hence
\[
       Lh(t)=-1/(16\sqrt t),\qquad Lh(1-t)=-1/(16\sqrt{1-t}) .         \tag{2}
\]
The second equality uses the symmetry of \(L\) under \(t\mapsto1-t\). These two forcing functions transform differently on changing the sign of either square root. [Source ODE, CDT v1 (5.9)](https://arxiv.org/html/2510.04156v1#S5.SS2) · [#81, (3)–(4), pinned](https://github.com/alephnan/CatalanTranscendence/blob/a0d623c385d03a67dd8437dc2cb3c71e9cea2808/approaches/periods/work/PER-proposal-alephnan-20261125-calegari-real/real.md)

Use the rational conic parameter
\[
 w=\frac{4z}{1+4z^2},\qquad v=\frac{1-4z^2}{1+4z^2},\qquad
 t=w^2,\quad 1-t=v^2,\qquad E(z)=F(t(z)).
\]
The segment \(0<z<1/2\) goes from \(w=0\) to \(v=0\). For \(a,b\in\mathbb Q\) with \(ab\ne0\) and \(q\in\mathbb R\), set
\[
 f_q(z)=qE(z)-\frac a4 w\sum_{j\ge0} e_j w^{2j}
                  +b\frac{B(-w^2/16)}v .                              \tag{3}
\]
Its Taylor constant at zero is \(q\). For \(q_*=a\kappa+bg\),
\[
     f_{q_*}=a h(t)+b h(1-t),\qquad f_q-f_{q_*}=(q-q_*)E .
\]
The two summands in the first expression are holomorphic on the conic at \(z=0,1/2\) on this path, using (1) at their respective endpoints. Since \(E=F(1-v^2)\) has a logarithm at \(v=0\), this continuation of \(f_q\) is holomorphic at \(z=1/2\) exactly when \(q=q_*\). Consequently a rational affine dependence of \(1,\pi^2,G\) would supply an explicit nonalgebraic rational-coefficient germ of the form (3), holomorphic at both endpoints. The coefficients \(a,b\) must both be nonzero because of the known transcendence of \(\pi\) and irrationality of \(G\). Conversely \(q_*\in\mathbb Q\) for any such pair gives that dependence. In particular, proving such a dependence would itself imply transcendence of \(G\). [OpenAI, Theorem 1.1 at the pinned release](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/introduction.tex)

## Two unavoidable logarithmic squares

Let \(\mathcal L\) denote the pullback of \(L\) to \(\mathbb C(z)\). Then \(\mathcal L f_q=-(a/w+b/v)/16\) for every \(q\). At each of \(z=\pm i/2\) the coordinate \(s=1/w\) is a uniformizer and \(v/w\) tends to \(+i\) or \(-i\). The forcing has leading term \(d s\) for \(d\ne0\), since \(a,b\) are nonzero real numbers. In \(s\),
\[
             L=-\tfrac14(1-\theta_s)^2+\tfrac14s^2\theta_s^2,
                 \qquad \theta_s=s\,d/ds.                              \tag{4}
\]
The homogeneous equation has a regular singular point with repeated exponent 1. A solution is \(s(1+O(s^2))\), and a second has a single logarithm. Variation of parameters against these Frobenius series gives a convergent expansion of an inhomogeneous solution with logarithms of degree at most two: equivalently, divide by the first solution, reduce order, and perform the two integrations of Laurent series at zero. At order \(s\), (4) forces the coefficient of \(s(\log s)^2\) to be \(-2d\). Thus every branch has a logarithmic square at both points. In particular \(f_q\) is transcendental over \(\mathbb C(z)\). All its analytic continuations differ by homogeneous solutions. A positive loop about either point has unipotent action on the three solutions with \((M-I)^2 f_q\ne0\): the coefficient of \((\log s)^2\) survives two finite differences.

## The field of the reflected equation

Let \(C_0=F(1-t(z))\), on the real branch, and let
\(\mathscr P=\mathbb C(z)(E,C_0,E',C_0',f_q,f_q')\), with all primes now in \(z\). This field includes every derivative of every solution. Its full monodromy has Zariski closure \(\mathrm{SL}_2(\mathbb C)\ltimes\mathbb C^2\), acting on the homogeneous pair and translating the particular solution by arbitrary homogeneous solutions.

Here are elementary details also used to handle arbitrary template paths. In the basis \(F(t),iF(1-t)\), the positively oriented \(t=0,1\) loops act by the matrices
\[
 M_0=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
 M_1=\begin{pmatrix}1&-2\\0&1\end{pmatrix}.
\]
This follows from the zero-balanced Gauss logarithm, whose coefficient at the opposite cusp is minus the regular solution divided by \(\pi\). The squares of these loops lift to the conic. Two nontrivial unipotents with distinct fixed lines generate a Zariski dense subgroup of \(\mathrm{SL}_2\): their iterates give the entire one-parameter subgroups, which in the basis of the two fixed lines are the opposite elementary groups. The period invariant at \(t=0\) has primitive coefficient row \((1,0)\). The two possible product orders for the loop around infinity give the eigenline with primitive row \((1,1)\) or \((1,-1)\). Every continuation path conjugates by matrices equal to \(I\) modulo 2. Thus the fixed line at \(t=\infty\) on **every** path stays distinct from the starting fixed line, by reduction of their primitive rows modulo 2. The local degree of \(t\) is two over infinity, so the lifted homogeneous action there is nontrivial unipotent. [DLMF (15.8.10)](https://dlmf.nist.gov/15.8.E10)

For any subgroup closure projecting onto \(\mathrm{SL}_2\), its translation kernel is either zero or the whole \(\mathbb C^2\), since \(\mathrm{SL}_2\) acts transitively on nonzero vectors. If the kernel is zero, the lift of the central element \(-I\) is central and fixes a unique normalized particular solution \(f_q+cE+d C_0\) in the affine space of particular solutions. The entire subgroup fixes this solution. After this change of basis no unipotent element can have a Jordan block of size three. The logarithmic square from (4) therefore forces the full affine group already using the starting loop and a loop at **either** of the two poles, on any path and with arbitrary positive local ramification. Here we use the standard fact that the image of a homomorphism of complex linear algebraic groups is closed. In these applications the homogeneous image already contains the two one-parameter groups generating \(\mathrm{SL}_2\).

The Wronskian of the homogeneous pair is nonzero in \(\mathbb C(z)\), by Abel's identity for the Legendre equation and the chain rule. At an ordinary point the affine group acts transitively on the fiber of two-by-two homogeneous period matrices with that determinant and arbitrary value and derivative of the particular solution. An algebraic relation over \(\mathbb C(z)\) must hold on this fiber at every ordinary base point. Eliminating one entry on an open chart using the Wronskian leaves five freely variable coordinates. This proves that the Wronskian generates all relations, in particular \(E,E',f_q,f_q'\) are algebraically independent. The full invariant field is \(\mathbb C(z)\). The subgroup fixing a particular solution \(Z=f_q+cE+d C_0\) and projecting onto \(\mathrm{SL}_2\) has invariant field \(\mathbb C(z)(Z,Z')\) by the same transitivity on the homogeneous matrix. [Related single-extension fiber argument, #91 at its submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/8beb787df6e60467e8b67c56ebc63f6d35105933/approaches/periods/work/PER-proposal-alephnan-20261128-holonomy/monodromy.md)
