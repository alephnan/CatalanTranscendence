# The quotient that coalesces the two forced poles

The Catalan column is even in \(z\). Write \(y=z^2\),
\[
 v=(1-4y)/(1+4y),\qquad t=1-v^2,\quad
 \widehat H(y)=H(z),\quad \widehat E(y)=E(z),\quad \widehat C(y)=C(z).
\]
The obligatory values \(z=\pm i/2\) coalesce at \(y=-1/4\). The other two cusp values \(y=0,+1/4\) correspond to \(v=+1,0\), respectively. Infinity corresponds to \(v=-1\).

**Proposition 5.** Under the same algebraicity hypothesis, suppose a non-base-algebraic \(K\)-Taylor germ algebraic over \(K(y,\widehat H,\widehat H')\) is meromorphic on the local templates in the \(y\)-plane. Then
\[
         L_\phi <\frac{\log 10+e\log4}{d}\le\frac{\log40}{2}<2,
            \qquad \sigma_{\rm row}\ge2 .                              \tag{9}
\]
The pure column attains row cost two. The same positive margin calculation as in the main note holds with unit cost replaced by two. In particular this natural quotient of the parameter also fails the basic adelic rank test for every algebraic degree \(d\ge2\).

## Winding parity in the complex plane

Use the homogeneous column vector \(S=(\widehat E,i\widehat C)^{\rm t}\) and a base point \(0<y_b<1/4\) on the regular real branch. For any based loop \(\gamma\) in the four-punctured sphere, write \(S^\gamma=M_\gamma S\) and define the translation row \(b_\gamma\) by
\[
                 \widehat H^\gamma=\widehat H+4i\kappa\, b_\gamma S .
\]
Every \(M_\gamma\in\mathrm{SL}_2(\mathbb Z)\) is \(I\) modulo 2. Indeed \(t=1-v^2\) takes the loop into the thrice-punctured Legendre sphere, whose two oriented cusp generators in the indicated basis have matrices \(M_0=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)\), \(M_1=\left(\begin{smallmatrix}1&-2\\0&1\end{smallmatrix}\right)\). We compute \(b_\gamma\) modulo 2, retaining the integral scaling.

On the signed \(v\)-line, choose the three generators about \(v=0,+1,-1\) with paths from the positive interval. The first two fix \(\widehat H\) by its two regular expressions in [(2)](recovery.md). For the third, cross to negative \(v\) by a half-circle near zero. The reference continuation of \(C=F(v^2)\) is unchanged across this passage, since it is regular at zero. Near \(v=-1\) the arriving \(\widehat H\) is \(2\kappa C-H_{\rm reg}\), with \(H_{\rm reg}\) the positive-\(|v|\) branch regular at \(v^2=1\). This follows immediately by changing the sign of the odd particular term in (2). Its increment on that generator is therefore \(2\kappa\) times the increment of \(C\). Upon returning along the connecting path,
\[
             b_-=-\tfrac12(0,1)(M_--I),\qquad M_-=P M_0 P^{-1}.
\]
Here the cusp \(v=-1\) lies simply above \(t=0\), and the difference of its connecting path from the one to \(v=+1\) transports along a closed \(t\)-loop. Explicitly, take the positive reference path to equal small absolute values of \(v\), the half-circle near zero, and the reflected real path thereafter. Only the half-circle contributes a closed turn about \(t=1\). Hence \(P\) belongs to the Legendre monodromy group and \(P\equiv I\bmod2\). Reversing the turn or the convention for path products changes none of the reductions. Because \((M_0-I)/2=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)\), the row \(b_-\) is integral and \(b_-\equiv(1,0)\bmod2\).

The cocycle rule composes translations by a sum with one homogeneous matrix multiplying a row. It gives integral \(b_\gamma\) for every word and makes the reduced row an additive homomorphism, since all the matrices reduce to \(I\). The sphere relation gives \(b_\infty\equiv(1,0)\) at \(v=\infty\) as well. On the affine \(y\)-plane the finite loops at \(y=0,+1/4,-1/4\) correspond to \(v=+1,0,\infty\). The first two have zero translation and the last has reduction \((1,0)\). Consequently for **every** loop
\[
           b_\gamma\equiv
               \operatorname{wind}_\gamma(1+4y,0)\,(1,0)\pmod2 .       \tag{10}
\]

Now let \(\phi\) be an archimedean template for the distinguished column. The map is holomorphic into the affine plane on a neighborhood of the unit disc, so \(1+4\phi\) has no poles. It has no zeros there in the open disc: \(y=-1/4\) is the forced formal Puiseux obstruction from [Proposition 3](places.md), and \(z\mapsto z^2\) is locally invertible at \(z=\pm i/2\). Thus \(U=\log(1+4\phi)\), with \(U(0)=0\), is single-valued and holomorphic on the simply connected unit disc.

We claim \(U\) omits \(\log2+2\pi i n\) for every odd integer \(n\). At a putative preimage one has \(y=1/4\). Connect the starting and terminal points in the template by a path avoiding all other preimages of the cusps; a nonconstant holomorphic map has discrete fibers. Compare its image path with the positive real reference from \(y=0\) to \(1/4\). One may start the comparison at \(y_b\) by the local inverse of \(\phi\) at zero, and compare endings at an ordinary point arbitrarily close to \(1/4\). Small detours about either endpoint have zero winding around \(y=-1/4\), and do not affect (10). The difference in the terminal logarithm from the reference value is \(2\pi i n\), so the based loop obtained by closing with the reference has odd winding. Its transported solution relative to the reference is \(\widehat H+4i\kappa(b_1\widehat E+b_2 i\widehat C)\) with odd \(b_1\). Along the reference \(\widehat H,\widehat C\) are regular at \(y=1/4\), whereas \(\widehat E=F(1-v^2)\) has a nonzero logarithm. The arriving solution thus has a nonzero logarithm, which persists after any positive local multiplicity of \(\phi\). This contradicts the meromorphic pullback. In particular the two values \(\log2\pm2\pi i\) are omitted regardless of the connecting path.

Put \(x=(U-\log2+2\pi i)/(4\pi i)\), so \(x\) omits \(0,1\) and
\(x(0)=x_0=1/2+i\log(2)/(4\pi)\). The Legendre lift can be chosen with the inverse branch \(\tau(x)=iF(1-x)/F(x)\) continued directly from \(1/2\) to \(x_0\). Since \(1-x_0=\overline{x_0}\), \(|\tau(x_0)|=1\). The local derivative is \(1/(\pi |x_0|^2|F(x_0)|^2)\) in absolute value by the Wronskian. Schwarz–Pick and \(\operatorname{Im}\tau(x_0)\le1\) give
\[
           |\phi'(0)|\le 2\pi^2 |x_0|^2|F(x_0)|^2<10 .
\]
Indeed \(U'(0)=4\phi'(0)\), \(|x_0|^2<13/50\) and \(|x_0|<13/25\) by \(\log2<1,\ \pi>3\). The nonconstant coefficients of \(F\) are at most \(1/4\), giving \(|F(x_0)|<1+13/48<4/3\); then use \(\pi^2<10\).

## The other places and the prime cost

The affine differential Galois group over \(\mathbb C(y)\) is still the full group: its pullback to \(\mathbb C(z)\) already has that group, and the same homogeneous Wronskian and rational forcing give the ambient upper bound. Thus the recovery proof applies to \(\widehat H\) in this coordinate. At unmatched infinite places the same translation lattice and algebraic conjugate difference force \(\widehat E\circ\phi\) meromorphic. In particular all the signed \(v\)-line generators used above have been accounted for. At finite places omission of \(y=-1/4\) bounds the derivative by one at odd primes and by four at 2. At unmatched dyadic places the dyadic particular expression remains analytic on \(|y|_2<4\) since \(v=(1-4y)/(1+4y)\), so \(\widehat E\circ\phi\) is again meromorphic. The unit-derivative comparison applies to \(\widehat E\) using the integral Taylor series and the explicit archimedean template \(\widehat\Phi(Q)=\Phi(\sqrt Q)^2=Q+O(Q^2)\). It is holomorphic on the unit disc because \(\Phi\) is odd, and \(\widehat E(\widehat\Phi(Q))\) is the even function \(E(\Phi(\sqrt Q))\) of \(\sqrt Q\). At a matched dyadic place the bound four is attained locally by \(u\mapsto u/4\). Local-degree weighting therefore gives the first inequality in (9). The first six Taylor terms for the exponential show \(\exp(4)>40\).

Finally (6) of [the arithmetic proof](arithmetic.md), selecting even degree \(2p+2j\), gives \(p^2[y^{p+j}]\widehat H\equiv-\chi_{-4}(p)[y^j]\widehat E\); differentiation gives the companion formula. The first block has now moved to index \(p\). The same implicit-derivative proof yields a fixed positive offset at every sufficiently large prime for each non-base-algebraic row in the stated class. Two widths at least one are required. The original ODE upper bound gives those widths for \(\widehat H\) itself.
