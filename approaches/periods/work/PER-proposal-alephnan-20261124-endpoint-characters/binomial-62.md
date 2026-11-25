# A short raw binomial-residue lift at the third selected index

For $n=(5^3-1)/2=62$, $s=65$ and $M=\lfloor19n/12\rfloor=98$, the [integer certificate](witness-62.json) gives a polynomial $P(y,X)$ with actual bidegree $(62,65)$. Its integer coefficient maximum in this basis is
$$
 H(P)=3,476,333,298,899,475,585 < e^{217/5}.
$$
The first nonzero coefficient of $P(u-1,f(u))$ is at degree 98. Its raw endpoint $W(X)=P(0,X)$ reduces to $X^{64}-2$ modulo 5, as required by [the one-contact criterion](trace.md). This supplies the third selected index for this particular quadratic-excluding residue.

## The integer expression

The recorded polynomial is the sum of 89 terms
$$
 (1+y)^h D(X)\prod_{i\in I}F_i(y,X).
$$
There are 462 distinct recorded factors. Each has one of the following degree bounds and minimum value-contact orders.

| Maximum $y$ degree | Maximum $X$ degree | Minimum contact |
|---:|---:|---:|
| 7 | 8 | 11 |
| 7 | 8 | 12 |
| 6 | 7 | 10 |
| 10 | 10 | 16 |

The JSON contains the tuples in this order. Each factor record starts with its zero-based family index, then gives its full rectangular coefficient array flattened by increasing $y$ degree and then increasing $X$ degree. Each term record gives $h$, the list $I$ of zero-based factor indices with multiplicities, and the ascending coefficients of $D$. The factor matrices came from integer kernels of the smaller contact problems. Lattice reductions in coefficient norms weighted by the other factors produced additional candidates. Linear combinations over $\mathbb F_5$ selected the prescribed endpoint residue. The published certificate verifies the resulting integers without running the search.

In each term, $h$ plus the sum of the listed contact orders is at least 98. The powers and factor degrees also keep each term within bidegree $(62,65)$. For an independent check on the complete sum, put $N=99$ and
$$
 d=2^{N-1}\operatorname{lcm}(1,3,\ldots,2N-1)^2,\qquad g=d f\pmod{u^N}.
$$
Here $g_0=d$. Composition of the defining $F(z)$ with $z=u/(2-u)$ gives
$$
 g_k=\sum_{j=1}^k(-1)^j\binom{k-1}{j-1}\frac{d}{2^k(2j+1)^2}\quad(1\le k<N).
$$
Write $P=\sum_a C_a(y)X^a$. The [standard-library replay](replay_witness_62.py) evaluates $\sum_a d^{65-a}C_a(u-1)g^a\bmod u^{99}$ directly from the expanded coefficients. It checks zero through index 97 and a nonzero integer at index 98.

The expansion uses the integer substitution $X=B$, $y=B^{66}$ with $B$ a power of two. The code takes $B$ larger than twice the computed sum of $2^h\|D\|_1\prod_{i\in I}\|F_i\|_1$ over the terms. This bounds the absolute value of every final coefficient by $B/2$ strictly. The degree cap of 65 prevents two monomials from sharing a digit position, so balanced digits recover the exact centered matrix. The rational partial sum of the exponential series through degree 149 at $217/5$ already exceeds the stated height.

The endpoint is primitive of degree 64 with leading coefficient $-9,278,304$, height $4,284,911,152,541,335$ and length $67,546,181,584,822,586$. Its positive-leading primitive part is $-W$. The rational enclosure gives $-25/10^{33}<W(G)<-24/10^{33}$. The short lifts at $n=2,12,62$ remain a finite set. A proof of the criterion needs short representatives at unbounded indices for the same prescribed residue.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/replay_witness_62.py
~~~
