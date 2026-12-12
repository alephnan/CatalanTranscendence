# Prime-square compression and adjacent slope forms

## Rate check

Put $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$, $g=G/2$ and $\gamma=\pi^2/32$. Let $s=\sqrt3$ and $K=\mathbb Q(s)$. Both $a,b$ solve
$$
 \begin{aligned}
 n^2 c_n&=C_n(s)c_{n-1}+2(n-1)^2c_{n-2}
     &&(n\ge2),\qquad C_n(s)=10n(n-1)+3-(2n-1)s,\\
 (a_0,a_1)&=(1,3-s),\qquad (b_0,b_1)=(0,(1+s)/2).
 \end{aligned}                                                       \tag{1}
$$
For each sign of $s$ the ratio tends to $X_s=g+s\gamma$. Define
$$
 \alpha=5+3\sqrt3,\quad \beta=5-3\sqrt3=-2/\alpha,\qquad
 \tau=\log\alpha-\log2=1.62886325\ldots .
$$

**Question.** Can a combination of **two adjacent rows** of (1) give small integer forms for $\theta_r=g+r\gamma$ with $r$ rational? This changes the single-row test in [#136](https://github.com/alephnan/CatalanTranscendence/pull/136). Write
$$
 P=u a_n+v a_{n-1},\qquad Q=u b_n+v b_{n-1},\qquad
 u,v\in\mathbb Z[s].
$$
Take the lattice $\Lambda_n(r)$ of input vectors $(u,v)\in\mathbb Z^4$, using the basis $1,s$ in each coordinate, subject to
$$
             P=(1+sr/3)t,\qquad Q=k+s h,\qquad
                       t,k\in\mathbb Z,\quad h\in\mathbb Q .
$$
Averaging $P X_s-Q$ at the two signs gives $t\theta_r-k$. The averaging acts on the coefficients only. There is no Galois action on $g,\gamma$. For a proof of irrationality one needs $0<|t\theta_r-k|\to0$ along unbounded indices. Nonzero $t$ alone proves only that $tX-k$ is a nonzero polynomial.

The two errors at the real signs are at most $\exp((-\tau+o(1))n)$ times the Euclidean input norm. The lattice has rank three. Thus $\log\operatorname{covol}(\Lambda_n(r))<3\tau n$ with a fixed linear margin guarantees a nonzero input with both errors exponentially small. It leaves the strict nonvanishing of the projected value to be proved.

**Rates after clearing the integrality conditions exactly.** Write $z_m=b_m/a_m=x_m+s y_m$ and set $\lambda_r=2-1/(m(m+1))$ for $r=\pm x_m/y_m$ with $m\ge1$, and $2$ otherwise. The ratios $x_m/y_m$ are positive and distinct. Put $h_r=(\log\alpha+\log2+\lambda_r)/3$. The real signs use the positive root in $\alpha,\beta$ throughout.

| $r$ | $\lambda_r$ | input exponent $h_r$ | upper exponent for primitive height | margin $\tau-h_r$ |
|---|---:|---:|---:|---:|
| $\pm3/2$ | $3/2$ | 1.505053 | 3.827063 | 0.123811 |
| $\pm95/64$ | $11/6$ | 1.616164 | 3.938174 | 0.012700 |
| $\pm x_3/y_3$ | $23/12$ | 1.643941 | 3.965952 | −0.015078 |
| other than any $\pm x_m/y_m$ | $2$ | 1.671719 | 3.993730 | −0.042856 |

The first two rows amount to $G\pm3\pi^2/32$ and $G\pm95\pi^2/1024$ after multiplying by two. The inequalities can also be checked using $(\tau-h_r)=(2\log(\alpha/4)-\lambda_r)/3$. For example $1.87<2\log(\alpha/4)<1.88$ by the first eight terms of $\log t=2\sum_{j\ge0}((t-1)/(t+1))^{2j+1}/(2j+1)$ and a geometric tail. The decisive gain at $m=2$ requires removal of *both* prime powers on the exceptional prime class. Removing only one would put the second row at $23/12$.

**Three sizes.** Each entry is the maximum over the two indicated slopes of a natural logarithm divided by $n$. The first column per pair uses the exact covolume, the second gives the largest norm in a computed integer basis. For the first vector in that basis divide $t,k$ by their full gcd and fix positive leading coefficient. The last two columns per pair give the resulting leading coefficient and the absolute value at $\theta_r$, on the same log scale. Full per-sign data are in [the output](output.txt) and [rational witnesses](witnesses.json).

| $n$ | volume, $3/2$ | basis | leading | value | volume, $95/64$ | basis | leading | value |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|40|4.037146|1.349791|3.466751|−0.416933|4.273209|1.440518|3.551184|−0.286560|
|80|4.321273|1.443061|3.675257|−0.232309|4.676389|1.560219|3.763167|−0.161476|
|120|4.293956|1.433686|3.626477|−0.264896|4.566905|1.527002|3.764112|−0.130546|

**Decision.** The error upper bounds justify testing nonvanishing on these four slopes. The basis bounds are finite observations only. The volume argument supplies no positive margin at the other rational slopes. No slope irrationality, degree exclusion or change of rung follows here.

## Theorems

**Theorem 1 (proved here).** Let $p>3$ be prime, $\chi=(-1)^{(p-1)/2}$, and $w=1-(2^{p-1}-1)/2$. Let $\dot a_j$ be the derivative of the shifted recurrence [(5)](compression.md) at zero. For all $0\le m,j<p$,
$$
 \begin{aligned}
 a_{mp+j}(s)&\equiv
      w^m(a_j(s)+mp\dot a_j(s))\, a_m(\chi s),\\
 p^2 b_{mp+j}(s)&\equiv
      \chi w^m(a_j(s)+mp\dot a_j(s))\, b_m(\chi s)
                   \pmod{p^2}.
 \end{aligned}                                                       \tag{2}
$$
Both statements hold componentwise over $\mathbb Z_{(p)}[s]$, including nonunit indices. The common multiplier makes the entire signed residue modulo $p^2$ available before taking ratios. [Proof by reversal, trace and transfer](compression.md)

**Theorem 2 (proved here).** For each fixed rational $r$,
$$
       \log\operatorname{covol}(\Lambda_n(r))=(3h_r+o(1))n .
$$
For every sufficiently large $n$ there exists a nonzero input of norm at most $\exp((h_r+o(1))n)$ with $t\ne0$ and
$$
 |P X_s-Q|\le\exp((h_r-\tau+o(1))n)
$$
at **both** signs. Its integer form $tX-k$ has height and coefficient $1$-norm at most $\exp((h_r+\log\alpha+o(1))n)$, also after primitive reduction. The projected value obeys the same upper bound as the two errors, including after reduction. [Proof of the covolume and short vectors](lattice.md)

**Open.** To obtain irrationality for a given slope it would suffice to exhibit nonvanishing of $t\theta_r-k$ on unbounded indices with input norm at most $e^{cn}$ for some fixed $c<\tau$. Two alternatives are to bound the third successive minimum by $e^{cn}$ along such indices, or to get a single vector there with $v_2(t)<(3/2-\epsilon)n$ for some fixed $\epsilon>0$. See [the exact-zero plane](lattice.md#exact-zero-plane-under-a-rationality-assumption) for the first implication and its volume limitation, and [the dyadic criterion](dyadic.md) for the second.

## Basic identities

For $n\ge1$ the determinant of consecutive terms of (1) gives
$$
       a_{n-1} b_n-a_n b_{n-1}=(-2)^{n-1}b_1/n^2.                  \tag{3}
$$
This follows by induction since each step multiplies the determinant by $-2(n-1)^2/n^2$. The [differential and local estimates](inputs.md) show for either sign that
$$
 \log a_n=n\log\alpha+O(\log(n+2)),\qquad
             |a_n X_s-b_n|\le \exp((-\tau+o(1))n).                   \tag{4}
$$
They also show integrality at every odd prime of $a_n$ and $\operatorname{lcm}(1,\ldots,n)^2 b_n$, and dyadic valuation $-n/2+O(\log(n+2))$ for $a_n$.
