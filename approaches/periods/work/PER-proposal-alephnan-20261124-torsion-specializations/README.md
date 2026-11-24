# Transcendence at neighboring arguments of the Catalan germ

For the even-weight functions
$$
f_{2s}(u)=\sum_{m\ge0}\frac{(-u/(2-u))^m}{(2m+1)^{2s}},\qquad f=f_2,
$$
the central value is $f(1)=G$. There are real and complex algebraic arguments arbitrarily close to $1$ where the corresponding value is transcendental. At the central argument, the identities that establish these conclusions have zero on the side supplying the transcendence. This contribution leaves the algebraicity of $G$ undecided.

| Question | Result | Proof |
|---|---|---|
| How close can an algebraic argument get to $1$ while its paired values are both algebraic? | For a fixed $c>0$, every real algebraic $0<u<2$, $u\ne1$, with $[\mathbb Q(u):\mathbb Q]\,|\operatorname{atanh}(u-1)|<c$ has at least one transcendental value among $f(u),f(2-u)$. This includes unbounded degrees when degree times distance tends to zero. Every neighborhood supplies infinitely many linearly independent values at rational arguments, even modulo the span of $1,G,\pi^2$. The neighborhood radius is ineffective. | [Real neighborhood](real-neighborhood.md) |
| Can the approaching arguments be algebraic integers with specified degrees? | An explicit pair of degree $p$ for every prime $p\ge5$ approaches $1$ at distance $\exp(-p\log(p)/4+O(p))$ and equals $1$ modulo $p$ and every fixed integer eventually. From every pair one can choose one value such that the whole sequence is linearly independent over the algebraic numbers. Removing at most two primes permits independence modulo the span of $1,G,\pi^2$. | [Integral arguments of prime degree](integer-ladder.md) |
| What happens across weights at two fixed real arguments? | For every positive algebraic $x\ne1$, take $u=2x^2/(1+x^2)$. At every sufficiently large even weight one can choose one of $f_{2s}(u),f_{2s}(2-u)$ so that all the chosen numbers are linearly independent over $\overline{\mathbb Q}$. At most one weight has both values algebraic. | [Reciprocal weights](reciprocal-weights.md) |
| Can one identify individual transcendental values? | At every root of unity $z\ne\pm1$, each $f_{2s}(2z/(1+z))$ is transcendental. At fixed $z$ these values have infinite linear dimension over $\overline{\mathbb Q}$. For every odd conductor the exact span of a primitive orbit is given by twisted Dirichlet $L$-values. At the third roots the two values generate $\overline{\mathbb Q}(\pi^{2s},\beta(2s))$. | [Torsion specializations, (1)–(6)](torsion-specializations.md) |
| Which real quadratic arguments can be separated? | The ratio $f(1-\sqrt5)/f(1-\sqrt5/2)$ is transcendental. For all primes $p\ge2\cdot10^{13}$, $f(1-\sqrt{p/(p-1)})$ lies outside $\mathbb Q(\sqrt{p/(p-1)})$. At every prime there is an infinite family of further explicit quadratic arguments with this field exclusion. At the stated rational and quadratic arguments, the derivatives together with $1$ have exact linear rank three over the argument field. | [Golden-ratio pair](torsion-specializations.md) · [Lerch criterion and thresholds](real-field-exclusion.md) |

Linear independence here is over the algebraic numbers wherever $\overline{\mathbb Q}$ is specified. The results do not assert algebraic independence of the germ values. For instance, the identity at a third-root argument is
$$
e^{i\pi/6} f(1-i\sqrt3)=\pi^2/12+(2i/3)G.
$$
The real component gives transcendence at that argument. The imaginary component carries exactly the original problem. On the real line, the reciprocal difference at $x=1$ reads $G-G=0$. The next central question is to isolate arithmetic information about $G$ in a relation whose known nonzero transcendental term still survives at $u=1$.

The reciprocal differences, every prescribed finite list of noncentral real algebraic Taylor data, and the dyadic reflection can all hold for a rational-coefficient G-function whose real and dyadic central values equal any chosen rational number. A second comparison has any prescribed exact algebraic degree at both places, even while matching arbitrary finite real and dyadic precision at the center. The explicit comparison proves a limitation of drawing conclusions at the center from the neighboring independence results. [Comparison with prescribed central degree](real-neighborhood.md)

There is also an explicit real expression for the target. Set $x_\pm=2\pm\sqrt3$ and $u_\pm=1\pm\sqrt3/2$. Then $5x_- f(u_-)+x_+ f(u_+)=4G$. The same analysis gives all the central Taylor coefficients of the weighted germ: $G$ is its integration constant, the odd coefficients are rational multiples of $\pi$, and the other even coefficients are rational. [Real identities and central expansion](real-neighborhood.md)

For every fixed prime, explicit integral units of unbounded degrees give unconditional field exclusions with the one-place norm margin of the Taylor method at contact ratios from $9019/9428$ upwards. For these families the field of the argument has an exact three-dimensional span of $1$ and the derivatives. The threshold calculation also identifies where this particular application stops. [Field exclusions at unbounded degree](high-degree-real-centers.md)

## Dependencies and verification

The arguments apply classical Fourier, dilogarithm, logarithmic-independence, Gauss-sum and Lerch-value theorems. Each proof identifies the source, normalization and parameter choices it uses. The real and torsion results are unconditional mathematical deductions from those published results. The small golden-center preprint is cited only for its reported irrationality conclusion. This package does not rerun its Lean build. The connection to the short Taylor lifts is described in [the endpoint contribution, head 9e46a2a](https://github.com/alephnan/CatalanTranscendence/tree/9e46a2a6cbe78205d1b5084d7bded8c85aba1801/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters). The proofs here stand independently of its conjectural height bound.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-torsion-specializations/specializations_check.py
~~~

The standard-library replay performs exact finite checks for Bernoulli and reciprocal polynomials, primitive orbit filters, imaginary frequencies, and numerical height thresholds. The arguments covering all indices are in the proofs. The coordinator and separate workers checked the reciprocal valuations, both neighborhood results, the Fourier-sign convention, and the primitive character calculation. Verification used CPython 3.12.14. This is a proposal for mathematical review.

**Scope and credit.** Provisional result `PER-proposal-alephnan-20261124-torsion-specializations`, periods track. Rafael Guevara directed the 400-minute research assignment. The coordinated OpenAI Codex team derived and checked the specializations. The runtime variant and effort were not exposed. The dedicated branch begins at the snapshot of canonical main `bc8efb97054729a8cc12e35b772c11209c856e93` and changes only this work directory. Suggested integration is to register the neighboring specializations and their explicit central exception. Maintainer review governs acceptance.
