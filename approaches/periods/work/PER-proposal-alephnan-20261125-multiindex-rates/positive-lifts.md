# Explicit integer solutions above the excluded affine boxes

Let \(T_{\min}(m)\) denote the smallest \(\max_b|z_b|\) for an integer solution of (15) on the full band \(m/3\le b\le m/2\). The positive vectors below attain the affine congruence with odd numerator and nonzero denominator. Paired with the independent odd-multiplier obstructions, they bracket the actual minimum. Both sides of each finite assertion can be checked without any real or dyadic target values. The same file records the signed primitive form for \(G\) produced by each vector and its two local errors. [Integer vectors and measured primitive forms](positive-lift.json) · [Direct verification](check_lift.py) · [Independent lower witnesses](lattice-duals.json)

At total \(m=1024\), the actual minimum has 1,185 bits and starts \(3.50063525542828083305792384457\ldots\times10^{356}\). The two exact integer endpoints differ by 54,918,056,121,291,302, giving relative width below \(2^{-1128}\). The upper endpoint is attained by an explicit 171-coordinate vector. At this vector the primitive denominator of the resulting \(r=p/q\) has 4,876 bits, \(2^{-99}\le qG-p<2^{-98}\), and \(v_2(\eta-r)=3051\). Since \(v_2(q)=1\), its two-place product \(q|qG-p|\,|q\eta-p|_2\,|q|_2\) is at least \(2^{1723}\). Thus the measured positive lift does not give the strict product improvement required to infer transcendence.

| Total \(m\) | Bits of actual \(T_{\min}(m)\) | Enumerated triples up to sign | Absolute interval width below | Relative interval width below |
| ---: | ---: | ---: | ---: | ---: |
| 32 | 41 | 1 | \(2^{14}\) | \(2^{-26}\) |
| 68 | 84 | 7 | \(2^{22}\) | \(2^{-61}\) |
| 256 | 310 | 36 | \(2^{38}\) | \(2^{-271}\) |
| 512 | 614 | 302 | \(2^{50}\) | \(2^{-563}\) |
| 1024 | 1185 | 1059 | \(2^{56}\) | \(2^{-1128}\) |

## Extracting a positive vector

Use the matrices \(B,K\) of [the rank-three arithmetic](rank-three.md), with \(K\) having one row \(K_b\) for each profile. Write \(M=K^{\mathsf T}K\). A lattice triple \(v^{\mathsf T}B\), with \(v_1\) odd, has the required weight-two parity on its first coordinate in this ordering. The minimum Euclidean-norm solution of the real coefficient equation \(K^{\mathsf T}z=Hv\) is
\[
                            z_{\mathbb R}=H K M^{-1}v .
\]
It solves the equation and is perpendicular to its real kernel, so its squared norm is \(H^2v^{\mathsf T}M^{-1}v\). Reduce the positive integral quadratic form \(\operatorname{adj}(M)\), then search combinations with coefficients in \([-3,3]\) of its reduced basis and the required odd parity. The generator uses the smallest \(\|z_{\mathbb R}\|_\infty\) in that finite search as a starting point. For the chosen \(v\), it finds two profile rows defining a supporting plane for the real coefficient box. In every other coordinate it sets the coefficient equal to the signed common bound on that plane, then solves two remaining equations exactly. Floating arithmetic ranks candidate planes only. The resulting rational vector is retained when direct exact substitution verifies the equations and coefficient bounds.

To obtain one exact integral representation \(z_0\), reverse the integer row operations that produced the basis \(B\). Their coefficient multipliers can be computed modulo the absolute first nonzero consecutive three-row minor, since this minor times \(\mathbb Z^3\) lies in the lattice of those three rows by Cramer's rule. The remaining three coefficients are recovered exactly. To reduce coefficient growth, use one integral kernel vector on each four consecutive profiles. Its four entries are the alternating three-row minors, divided by their gcd. The first entry is nonzero by direct verification, so these successive vectors \(k_i\) span the real kernel by echelon elimination. Express \(z_0-z_{\mathbb R}=\sum t_i k_i\) exactly over the rationals and output
\[
                       z=z_0-\sum_i \operatorname{round}(t_i) k_i .
\]
This preserves the integer triple. Each coordinate differs from its real counterpart by at most twice the maximum absolute kernel entry, since at most four consecutive supports contain it. The integral rounding argument is due to the companion affine-gap investigation, using the consecutive determinant of PR #74. The verifier checks the final modular identity directly, independently of the search or rounding argument. [Determinant at the pinned PR #74 revision](https://github.com/alephnan/CatalanTranscendence/blob/e566dbf9f8eed0e31e627cff53db8727c36777f4/approaches/periods/work/PER-proposal-alephnan-20261125-pade-lattice/determinant.md) · [Integer reconstruction](construct_lifts.py)

## Exhausting the lower bound for the actual minimum

Let \(T\) be the largest magnitude of a supplied integer vector, and \(n\) the number of profiles. All affine solutions of norm at most \(T\), including a global minimizer, have moment coordinates \(v\in\mathbb Z^3\) with \(v_1\) odd satisfying
\[
          v^{\mathsf T}\operatorname{adj}(M)v
                  \le nT^2\det(M)/H^2 .
\]
Indeed their squared Euclidean coefficient norm is at most \(nT^2\), and their least-squares representation supplies the left-hand bound after rescaling. Sign symmetry permits \(v_1>0\). The minimum verifier enumerates **every** such \(v\) using exact Gram–Schmidt in an integral unimodular reduced basis. At recursive coordinate \(j\), the quadratic form has the square term \(\|b_j^*\|^2(k+\sum_{i>j}k_i\mu_{ij})^2\). It tests all integers in its remaining budget, using an integer square-root bound and an exact comparison.

The certificate supplies a small set of pairs of distinct profile indices \(i,j\). Seven pairs suffice for all 1,059 enumerated points at total 1024. Let \(w=K_i\times K_j\) and \(D(w)=\sum_b|K_b w|\), interpreting the dot products in this notation. The equality \(K^{\mathsf T}z=Hv\) gives
\[
             \max_b|z_b|\ \ge\
                \left\lceil\frac{H|v\cdot w|}{D(w)}\right\rceil .
\]
The verifier checks that \(D(w)>0\) for every supplied pair. For each lattice point it takes the largest resulting lower bound, then takes the minimum over the exhaustive ellipsoid. This certifies the lower endpoint for the **globally smallest integer coefficient norm**, even if a different lattice triple or a different integral lift might do better. Upper endpoints come from direct checks of the actual vectors. Candidate facet discovery can use floating arithmetic; validation of the saved certificate uses only integers and fractions. [Exact lower and upper endpoints and support pairs](minimum-bounds.json) · [Exhaustive ellipsoid checker](check_minima.py)
