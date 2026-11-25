# Counting all coefficient prefixes under a fixed quadratic hypothesis

Use the matched system of [PR #50, Proposition 2](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md). Write $b=k+1$, $c=s+1-b$, $M=\lfloor\lambda n\rfloor$. A form of bidegree at most $(n,s)$ matches the first $b$ divided $X$ derivatives to order $M$ at $u=0$, with $y=u-1$. Its coefficient height is the maximum in the basis $y^iX^j$. Assume the rank hypotheses of that proposition. Assume also $s+1\ge2b$, so $q=s+1-2b\ge0$.

Let $N_n(B)$ count **all** matched integer forms of height at most $B$. Suppose that, in the box of radius $2B$ with the same parameters $n,M,s$, every endpoint $P(0,X)$ is divisible by the $b$-th power of a fixed primitive irreducible quadratic $A$. This includes the zero endpoint. Then
$$
 N_n(B)\ \le\ (2\lfloor B\rfloor+1)^{q(n+1)}.                         \tag{1}
$$
In fact the following bound also records the Mahler measure $\mathcal M(A)$:
$$
 N_n(B)\ \le\
 \big(1+C_s B/\mathcal M(A)^b\big)^{q(n+1)},\qquad
 C_s=2^{s+2}\sqrt{s+1}.                                                  \tag{2}
$$

To prove these bounds, group the forms by their first $i$ coefficient polynomials in $y$, starting with the empty prefix. Subtract two forms with that prefix and divide by $y^i$. The quotient has integral coefficients of height at most $2B$, degree at most $n$, and retains all the Taylor equations because $y=u-1$ is a unit at the Taylor origin. Its endpoint is the difference of the two possible next coefficient rows. Within this node of the prefix tree all children therefore lie in one affine translate of $A^b\mathbb Q[X]_{\le s-2b}$, of dimension $q$ (dimension zero if $s=2b-1$). Some $q$ coefficient coordinates are injective on the translate. This gives at most $(2\lfloor B\rfloor+1)^q$ choices *at each depth*, proving (1). The single-equation version of the prefix argument appears in [PR #46](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/obstruction.md).

For (2), choose a reference row in each nonempty group. Every difference $D$ equals $A^b V$ with $V\in\mathbb Z[X]$ by Gauss's lemma. For $D\ne0$,
$$
 H(V)\le 2^s\mathcal M(V)
 = 2^s\mathcal M(D)/\mathcal M(A)^b
 \le 2^{s+1}\sqrt{s+1}\, B/\mathcal M(A)^b .
$$
The first inequality follows by expanding the polynomial from its roots. The last uses $\mathcal M(D)\le\|D\|_2$ on its coefficient vector, by Jensen's formula on the circle, concavity of the logarithm and Parseval. Counting all integral $V$ in the resulting $q$-dimensional coordinate box gives (2).

## Comparison with the available determinant bound

Write
$$
 S_{b,c}=\sum_{i=1}^b\sum_{j=1}^c\frac1{i+j-1},\quad
 D=2\lambda^2 S_{b,c}+bC(\lambda),\quad
 L=\lambda\log(3+\sqrt8)-\log4 ,
$$
where $C(\lambda)=\int_0^\lambda E(x)\,dx$ and $E$ is the row-envelope function of PR #50. Its determinant upper bound yields, for $B=\lfloor e^{h'n}\rfloor$ with $0<h'<h$,
$$
 \liminf_{n\to\infty}n^{-2}\log N_n(B)
 \ \ge\ (s+1-b\lambda)h'-D.                                             \tag{3}
$$
For detail, the lattice rank is $r=(s+1)(n+1)-bM$ and its covolume is at most $\exp((D+o(1))n^2)$. The mean number of lattice points in a translate of the intrinsic Euclidean ball of radius $B/2$ is its volume divided by the covolume. Subtract any one point from a translate attaining at least that mean. All differences have height at most $B$. The log-volume is $r\log B+O_s(n\log n)$ by inscribing a cube.

Under the hypothesis that $G$ has minimal polynomial $A$ of degree two, PR #50's sufficient norm condition $L>2h$ implies the divisibility used above at all sufficiently large $n$, since $2B\le e^{hn}$. Comparing (3) and (1) would contradict that hypothesis if $D<b(2-\lambda)h'$. **These particular estimates cannot meet that inequality for any of these parameters.** Indeed $c\ge b$ and the mean of $i+j-1$ on the $b$ by $b$ square is $b$. Convexity of $1/x$ gives $S_{b,c}\ge b$. The displayed definition in PR #50 gives $E(x)\ge-x\log2$ for $x\ge0$. Hence
$$
 D/b\ge(2-\tfrac12\log2)\lambda^2>L .
$$
For the strict inequality, $L/\lambda^2\le\log^2(3+\sqrt8)/(4\log4)<1$ by completing the square (or $\log(3+\sqrt8)<2$ and $\log4>1$). But $(2-\lambda)h'<2h<L$. For the degree-65 parameters, $D$ is approximately $43.94324$; even taking $h'\uparrow0.7$, the prefix comparison offers only $7/12$ on the other side.

The large lower bound on the height of a hypothetical $A$ does not close this comparison by itself. To see what the explicit $\mathcal M(A)$ term can buy, put $z=\log\mathcal M(A)/n$. For an endpoint derivative $W$ of degree at most $s$ and the second conjugate $G'$, the nonzero integer resultant would have ordinary size at most $\mathcal M(A)^s\|W\|_1 |W(G)|$, since $0<G<1$. Thus a uniform sufficient norm budget with a strict margin is $s z+2h<L$, up to the lower-order analytic terms. In exponent units, replacing (1) by (2) adds at most $qz$ to the gain *per $b$*: the refined gain is $(2-\lambda)h'+q\min(h'/b,z)$. Since $q\le s$, it is still at most $2h+s z<L$. This compares sufficient estimates even if one chooses an index in terms of the candidate height. For a fixed actual candidate $z\to0$ as $n\to\infty$.

The obstructed calculation uses the stated **upper bound** for covolume in (3). It supplies no lower bound on the actual size of the shortest form in a specified endpoint residue class. The local endpoint reduction and its real lifting problem therefore require additional information about the lattice.

The [single-condition multiplicity theorem in PR #53](https://github.com/alephnan/CatalanTranscendence/blob/5b2d875d6c4d06e2c50cdc79e85bfe39ca6da502/approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/multiplicity.md) gains endpoint derivatives beyond the number of prescribed Taylor conditions. For its quadratic specialization take $T=2$, $h=1$ and $\lambda=\tfrac12\sqrt{s/H_s}$, with $s$ sufficiently large and fixed before $n\to\infty$. It proves divisibility by $A^{e_s}$ with $e_s=k+1=O(\lambda/\log s)$. The one-contact lattice has rank $(s+1)(n+1)-M$, whereas the exponent of the prefix count (1) now uses $q=s+1-2e_s$. The putative gain before the determinant cost is $(2e_s-\lambda)h'$, already negative for sufficiently large $s$. Thus these certified extra endpoint derivatives also fall short in this explicit asymptotic family.
