# Signs across all shapes of each fixed total

Let \(I\) be any nondegenerate closed interval in \((2-\sqrt3,1/2]\). At **each** total degree \(m\to\infty\) consider all \(b\) with \(b/m\in I\) and \(a=m-b\). Among these actual rationals \(r_{2,b}\), the proportions above and below \(G\) each tend to \(1/2\). Given any sequence of such totals, outside \(o(m)\) shapes per total one has, uniformly on the remaining shapes,
\[
 -\frac1m\log|G-r_{2,b}|=\frac32 h(b/m)+o(1).
\]
In particular an arbitrary unbounded selection of totals still contains both signs at the measured accuracy at every sufficiently large selected total. Exponentially better individual shapes in a sparse exceptional set remain possible.

Use the notation of [the real proof](real.md). The upper saddle \(w_+(q)\), the phases and each smooth nonzero local prefactor vary real-analytically on a neighborhood of \(I\), by simplicity of the cubic roots and separation from the cuts at positive imaginary height. Put
\[
 \theta(q)=\Im S_q(w_+(q)).
\]
The stationary-phase estimate there, now with \(q=b/m\), gives uniformly
\[
  e^{3h(q)m/2}(G-r_{2,b})
       =(-1)^m A(q)\big(\cos(m\theta(q)+\varphi(q))+o(1)\big)
\]
for smooth \(A(q)>0\) bounded above and below and a smooth real phase \(\varphi\) on \(I\). To handle moving lines near a sine pole, take the vertical contour at the nearest half-integer divided by \(m\) to \(\Re w_+(q)\). Its displacement is \(O(1/m)\). In a fixed small saddle neighborhood expansion along this displaced line gives the same Gaussian integral with relative error \(o(1)\), since the displacement times \(m\) times the Gaussian-scale imaginary coordinate is \(O(m^{-1/2})\), and the square of the displacement times \(m\) is \(O(m^{-1})\). Uniform Taylor bounds follow on compact neighborhoods of all the separated saddles. On the complement the truncation argument in (5) and compactness give a fixed exponential saving. If simple poles are crossed, their upper exponent is at most \(F(\Re w_+)\), strictly below the saddle maximum whenever that crossing interval is nonempty. Compactness keeps the gap positive even if its length tends to zero, since at \(\Re w_+=q\) the unique maximum on the half-line is still at positive imaginary height. This verifies the uniform approximation including those moving shapes.

Differentiating at the stationary point eliminates the derivative of \(w_+\) and gives
\[
 \theta'(q)=\arg(w_+-q)-\arg(w_+-p).
\]
At \(q=1/2\) this vanishes and \(\theta''(1/2)=\Im[-2/(w_+(1/2)-1/2)]>0\). Hence \(\theta'\) is nonconstant, also on every subinterval by real analyticity.

For any fixed nonzero integer \(j\), the resonances \(j\theta'(q)\in2\pi\mathbb Z\) form a finite set on \(I\). Delete arbitrarily short neighborhoods of them. On each remaining subinterval let \(f_b=j(m\theta(b/m)+\varphi(b/m))\). Then \(|e^{i(f_{b+1}-f_b)}-1|\) is bounded below uniformly for large \(m\). Also adjacent increments differ by \(O_j(1/m)\) there, by two derivatives on a fixed compact interval. In the sum of \(e^{if_b}\), replace each term by
\((e^{if_{b+1}}-e^{if_b})/(e^{i(f_{b+1}-f_b)}-1)\).
Summation by parts bounds each remaining partial sum by \(O_{I,j}(1)\) for fixed deleted neighborhoods. The discarded contribution divided by \(m\) can be made arbitrarily small. This proves the Weyl criterion on every subinterval and yields the sign densities. If the uniform additive remainder in parentheses is bounded by \(\epsilon_m\to0\), the proportion with \(|\cos(m\theta+\varphi)|<\max(\sqrt{\epsilon_m},1/m)\) also tends to zero, by first enclosing these arcs in a fixed arbitrarily small set. On the complement the logarithm of the absolute factor is \(o(m)\) uniformly. This proves the rate claim. The calculation on one fixed total uses no irrationality statement for an individual angle.
