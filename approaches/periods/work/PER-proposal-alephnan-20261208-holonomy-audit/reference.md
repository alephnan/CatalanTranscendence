# Conductor-three reference inequality and contour check

**Source statement checked.** CDT's Theorem A concerns $\mathbb Q$-linear independence of $1,\zeta(2),L(2,\chi_{-3})$. Its contradiction requires a rank upper bound strictly below 14. The contour in arXiv v2 §A.4 and the one in the 220-page author-hosted manuscript differ. The certificates here identify the difference and reproduce a rank bound with the latter contour using the theorems and rank data in v2. [arXiv v2 §13](https://arxiv.org/html/2408.15403v2#S13) · [Author manuscript pp. 204–206](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf#page=204)

## The reference arithmetic

Under $a+bL(2,\chi_{-3})/2+c\zeta(2)/4=0$ over $\mathbb Q$, Proposition 11.1.8 supplies a rational Taylor germ regular through $x=1/9$. The symmetrization at $y=x^2/(x-1)$ gives a germ $S(y)$ of type $\operatorname{lcm}(1,\ldots,2n)^2$. Lemma 12.1.1 gives 14 independent functions over $\mathbb Q(y)$, namely seven source auxiliary functions, $S$ and three derivatives, and three normalized integrals. For this audit the source inputs are the holonomy theorems, construction, independence, denominator types, and the analytic pullback criterion of Corollary 9.0.19. We check its contour condition below. [Construction and symmetrization](https://arxiv.org/html/2408.15403v2#S11) · [Rank lemma](https://arxiv.org/html/2408.15403v2#S12) · [Pullback criterion](https://arxiv.org/html/2408.15403v2#S9)

The two-column nesting in (13.0.2) has rows $(0,0)$ once, $(2,0)$ twice, and $(2,2)$ eleven times. Six integration flags equal one. Constant shifts in lcm endpoints are covered by Remark 6.0.12. The weighted row sums give $\tau^\flat=191/49$. In Definition 6.0.1 at $\xi=2$ the integral is $2(H_1+\cdots+H_5)+3H_6/2=843/40$, where $H_j=\sum_{r=1}^j1/r$. This gives $\tau^\sharp\le(12+843/40)/98=27/80$, sufficient for the contradiction. CDT gives equality in (13.0.5). Set
$$
 T=\frac{16603}{3920},\qquad R=256\,\frac{5448339453535586608000000000}{8658833407565631122430056127}.
$$
We find $\log R-T>0.84644913$. With the authors' upper cap $J\le11.845$ on the Bost–Charles double integral, Theorem 7.0.1 gives
$$
 m\le\frac{J}{\log R-T}\le\frac{11.845}{\log R-T}<13.993752896<14.
$$
Only the last arithmetic comparison in this display uses the exact logarithm replay. The independent two-radius certificate below replaces the input on $J$ with a directly bounded different integral. [Theorem 7.0.1](https://arxiv.org/html/2408.15403v2#S7) · [Appendix A.5.1](https://arxiv.org/html/2408.15403v2#A1.SS5) · [Arithmetic replay](replay.py)

## Which slit order works

Read the four rotated slit operations from the innermost application outwards. With $r_1,r_2,r_3,r_4$ fixed in this order, arXiv v2 uses $\theta_4,\theta_3,\theta_2,\theta_1$. Calegari's author-hosted copy pairs them with $\theta_1,\theta_2,\theta_3,\theta_4$ and reports $J=11.842\ldots$, retaining the same cap. The corrected PDF has SHA-256 `9d778fc22f82fb064371722ff457d54a2fc787608b8493ed9893a8fd39929a1c`. The arXiv v2 source archive has SHA-256 `00dd2b1078a2e6c166562e29c18f98dabb27d0c711225c455e7afae913ddce11`. Both angle orders have derivative modulus $R/256$ for the map $\psi$ preceding the modular function. [arXiv v2 §A.4](https://arxiv.org/html/2408.15403v2#A1.SS4) · [Author manuscript, contour](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf#page=204) · [Author manuscript, integral](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf#page=206)

Let $h(q)=-256q\prod_{n\ge1}(1+q^n)^{24}$. Its positive real solution $h(q_0)=-1/72$ satisfies $5418/10^8<q_0<5419/10^8$. The replay evaluates the product inequalities using $\log(1+x)\le x$. Write $q_0=e^{-2\pi t}$. The Hauptmodul identity (9.0.1) identifies all inverse images in the punctured disk with the $\Gamma_0(2)$ orbit of $it$ modulo integer translations.

**Literal v2.** The matrix with rows $(1,0),(2,1)$ yields a second image
$$
q_1=-\exp[-2\pi t/(1+4t^2)]\exp[-i\pi/(1+4t^2)].
$$
For $z_0=(-11+57i)/100$, outward rational evaluation of the printed radicals and rotations gives $\psi(z_0)\in(-.384,-.383)+i(.115,.117)$ and $|q_1-\psi(z_0)|<1/200$. Univalence, Koebe quarter, and the distortion theorem put the disk of radius
$$
 |\psi'(0)|\frac{(1-|z_0|)^2}{4(1+|z_0|)^2}>\frac1{200}
$$
about $\psi(z_0)$ in the image. Koebe quarter at zero also puts $q_0$ inside. Therefore the literal contour has at least two preimages of $-1/72$ under $h\circ\psi$, contrary to the uniqueness requirement of v2 Lemma A.4.4 for that order. The issue concerns that contour specification. [Hauptmodul (9.0.1)](https://arxiv.org/html/2408.15403v2#S9) · [Interval certificate](contour.py)

**Author-hosted order.** Bounding the first four positive product factors and the exponential of the remaining geometric tail gives
$1.56340192269611150694<t<1.56340192269611150696$.
For a matrix with lower row $(c,d)$ the transformed imaginary part is $t/(d^2+c^2t^2)$. Up to changing the matrix sign and integer translation, the only noncentral candidates in $|q|\le0.77$ have $c=2$, $d=\pm1,\pm3,\pm5$. For $c\ge4$ one has $|d|\ge1$, and for $c=2,\ |d|\ge7$ the same bound $2\pi t/(d^2+c^2t^2)<1/4$ places the image outside. For $c=2$ the candidates are
$$
 q_d=-\exp[-2\pi t/(d^2+4t^2)]\exp[-i\pi d/(d^2+4t^2)].
$$
Undo the lune and four rotated slits on their centered inverse branches. For a slit, $k=4r/(1+r)^2$ and $S/(1-S)^2=kz/(1-z)^2$ determine its inverse on its image. A preimage in the closed disk would yield $|z|\le1$. The initial factor $0.995$ keeps all intermediate slit and lune inputs strictly inside their disks even on the boundary. All six inverse moduli have rational lower bounds exceeding $1.002$. The central candidate is inside. Koebe at zero includes the segment $[0,q_0]$. The positive product gives $h'(q)<0$ on that segment. Its real inverse extends to a sufficiently thin complex neighborhood of the segment image, giving the continuation branch required by Corollary 9.0.19. The zero of $h$ and the even ramification over $4$ are those of the source modular map. [Admissibility lemma in the author manuscript](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf#page=205) · [Exact inverse calculations](contour.py)

The paired $1024$-point offset angular grids gave $12.119516$ for the literal order and $11.842437$ for the corrected order. These are floating diagnostics of the double integral. The uniqueness test above and the integral bound below have independent error controls.

## Certified two-radius alternative

Use Theorem 6.0.2 with $m=14,\ \gamma=2.926$ and circle radii $e^{-1/2},1$ as in §13. Let $Q$ be the unshrunk corrected slit/lune composition, so $\varphi(z)=h(Q(0.995z))$. The rearrangement integral $I$ in (6.0.10) averages the maximum of two independent draws of $\log|\varphi|$, each drawn from the inner or outer circle with respective weights $0.209,0.791$.

For $P(q)=24\sum_{j\ge1}\log(1+q^j)$, the coefficients are $P_n=24\sum_{k\mid n}(-1)^{k+1}/k$. The map $Q$ is univalent into $|q|<R_0=0.77$. By change of area in the Dirichlet integral, $\sum n|[z^n]P(Q)|^2\le\sum n|P_n|^2R_0^{2n}<1800$. The first 80 terms are rational, and the tail uses $|P_n|\le24n$ and a geometric bound. The same argument gives energy at most $R_0^2$ for $Q$. Koebe distortion gives $|Q|>.09$ on both source circles since $|Q'(0)|>.6$ and both shrunk radii lie between $0.6$ and $0.995$. Parseval, $\max_n nr^{2n}<40$ for $r\le0.995$, and Cauchy–Schwarz then bound the normalized $L^1$ norm of the angular derivative of $\log|h(Q)|$ by $\sqrt{40}(.77/.09+\sqrt{1800})<325$.

On each of $N=16384$ equal cells, replacement by the center value costs at most $\pi\,325/N$ in mean absolute error after summing the cells. The maximum of two draws incurs at most twice that error, below $2048/N=1/8$. The replay sorts rigorous upper values on both grids using fixed-point complex balls, bounds the logarithmic series after degree 80, and averages with the two discrete masses. It certifies
$$
 I\le 11.315630+1/8=11.440630,\qquad
 m\le\frac{I+\gamma^2/28}{\log R-T}<13.877263<14 .
$$
The interior of the disk, the rank and the arithmetic types in this implication have the source scope stated above. The cited rank lemma and the general holonomy theorem were read as inputs. This is a numerical and contour replay of their application. [Theorem 6.0.2](https://arxiv.org/html/2408.15403v2#S6) · [Two-radius interval replay](reference_integral.py)

**Scope of the comparison.** Remark 11.1.17 treats two other rational-approximant families for Catalan's constant. Its comparisons $e^4>((1+\sqrt5)/2)^5$ and $e^2>16/4$ belong to those families. The [conductor-four test](bridge.md) computes its own rank, denominator cost and derivative bound from the §5.2 equation. [CDT Remark 11.1.17](https://arxiv.org/html/2408.15403v2#S11.SS1)
