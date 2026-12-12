# Filtered cubic forms at all rational slopes

## Rate check

Let
$$
 G=L(2,\chi_{-4})=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
 g=G/2,\qquad \gamma=\pi^2/32,\qquad \theta_r=g+r\gamma
$$
for a fixed $r\in\mathbb Q$. The linear-form test for irrationality requires integers $t,k$ with $0<|t\theta_r-k|\to0$. We prove the **upper bound and $t\ne0$**. The strict lower inequality for arbitrary rational $r$ remains open here. As $2\theta_r=G+r\pi^2/16$, all rational slopes occur.

Take $K=\mathbb Q(s)$, $s=\sqrt3$ and $\mathcal O=\mathbb Z[s]$. Use the two solutions of the cubic recurrence
$$
 \begin{aligned}
 j^2 c_j&=\big[10j(j-1)+3-(2j-1)s\big]c_{j-1}+2(j-1)^2c_{j-2}
     &&(j\ge2),\\
 (a_0,a_1)&=(1,3-s),\qquad (b_0,b_1)=(0,(1+s)/2).
 \end{aligned}                                                       \tag{1}
$$
The consecutive determinant is
$$
        a_{j-1}b_j-a_j b_{j-1}=(-2)^{j-1}b_1/j^2,                  \tag{2}
$$
since each step multiplies the previous one by $-2(j-1)^2/j^2$. Put $\alpha=5+3\sqrt3$ and $\beta=5-3\sqrt3=-2/\alpha$ with the positive root throughout. In estimates involving both signs of $s$, the target for each sign is $X_s=g+s\gamma$.

[The adjacent rows in #140](https://github.com/alephnan/CatalanTranscendence/pull/140) have signed error exponent $\log(\alpha/2)=1.62886\ldots$ but charging all odd primes gives input exponent $(\log\alpha+\log2+2)/3\approx1.67172$. The favorable volume test there applies to four slopes. We replace the monomial and its translate by a polynomial **small on the whole interval $[\beta,0]$**, and its translate. For $m\ge1$ and $n=80m$ use
$$
 \begin{aligned}
 p(z)&=z^{70}(1+5z)^8(1+6z)^2,\qquad p(z)^m=\sum_{j=70m}^{n}c_{m,j}z^j,\\
 A_i&=\sum_j c_{m,j}a_{j+i},\qquad B_i=\sum_j c_{m,j}b_{j+i}
                    &&(i=0,1).
 \end{aligned}                                                       \tag{3}
$$
These coefficients are integers before application to the rows. The even leading factor $6$ in the last binomial also decreases the dyadic cost.

Write $[x+s y]_0=x$, $[x+s y]_1=y$ for the two rational components. For $u,v\in\mathcal O$ set
$$
       P=uA_1+vA_0,\qquad Q=uB_1+vB_0 .
$$
Let $\Lambda_n(r)$ be the lattice of pairs satisfying
$$
         P=(1+sr/3)t,\qquad Q=k+s h,\qquad
                 t,k\in\mathbb Z,\quad h\in\mathbb Q .                  \tag{4}
$$
Use the Euclidean input norm on the four coefficients in the basis $1,s$. Averaging $P X_s-Q$ at the two signs gives $t\theta_r-k$.

The resulting rates are
$$
 \begin{aligned}
 A&=\tfrac1{80}\log p(\alpha)\approx 2.5300961,\\
 \tau&=-\tfrac1{80}\log\!\left(\max_{\beta\le z\le0}p(z)\right)
                       \approx 1.7903713,\\
 D&=A+\tfrac{39}{40}\log2+2\approx 5.2059146,\qquad
 H=D/3\approx 1.7353049,\\
 \delta&=\tau-H\approx 0.0550664 .
 \end{aligned}                                                       \tag{5}
$$
Here $D$ is an upper bound for the log covolume per $n$ with **all** integrality conditions imposed. This estimate grants no exceptional prime classes. The resulting upper bound for the primitive height exponent is $A+H<4.266$. For the separate check that $t\ne0$, the comparison is
$$
             \tfrac{21}{16}\log 2-\tfrac14(1+\textstyle\sum_{j=1}^7 1/j)
                     =0.01154\ldots>0.                                \tag{6}
$$

**Three sizes.** Displayed logs are natural and divided by $n$. Growth and decay use the two filtered rows at both signs, taking the maximum magnitude before taking the log or negative log. The last six columns use $r=2$ and the exact lattice. They report log covolume, largest log norm in an exhibited basis, log norm of an input satisfying [the sign test (9b)](moments.md#two-consequences-for-nonvanishing), log leading coefficient of its primitive form, log absolute value of that form at $\theta_2$ and largest log absolute signed error of the input before primitive reduction.

| $n$ | growth | decay | volume | basis | sign input | leading | value | raw error |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|80|2.515723|1.820254|4.997059|1.669846|1.666246|4.052130|−0.221939|−0.149043|
|160|2.520057|1.807452|5.038794|1.681566|1.677505|4.160070|−0.136053|−0.127465|
|240|2.522285|1.802585|5.108871|1.703389|1.702974|4.180547|−0.121790|−0.097751|

The finite controls also include $r=0$ and $r=3/2$. See [output](output.txt), [exact witnesses](witnesses.json) and [method](scope.md). The table does not establish asymptotic nonvanishing.

## Theorem and decision

**Theorem (proved here, rung none).** For each fixed rational $r$, the lattice (4) has rank three and
$$
    \log\operatorname{covol}(\Lambda_n(r))\le (D+o(1))n .
$$
For all sufficiently large positive multiples $n$ of $80$, there exists a nonzero input in it with
$$
 \begin{aligned}
   \|(u,v)\|&\le e^{(H+o(1))n},\qquad t\ne0,\qquad
          |t|+|k|\le e^{(A+H+o(1))n},\\
   |P X_s-Q|&\le e^{(-\delta+o(1))n}\quad\text{at both signs},\qquad
   |t\theta_r-k|\le e^{(-\delta+o(1))n}.
 \end{aligned}
$$
The height, coefficient norm and projected value upper bounds persist when the integer polynomial $tX-k$ is made primitive with positive leading coefficient. Further, **every** nonzero input in (4) of norm at most $e^{\tau n}$ has $t\ne0$ once $n$ is sufficiently large.

The [moment argument](moments.md) proves the analytic gain, including strict signs, a monotone density ratio and nonzero determinants for the two filtered rows. [The lattice argument](lattice.md) proves the remaining assertions. The input calculations used by both are given in [inputs.md](inputs.md).

**Decision.** This construction makes nonvanishing a concrete question at *every* rational slope. In particular no favorable large-prime congruence class is required for a positive error margin. There is still no exclusion of any rational slope by this theorem alone.

**Open tests.** For fixed $r$, any of the following along unbounded multiples of $80$ would suffice for irrationality of $\theta_r$. Where a norm upper bound is required, use a fixed $c<\tau$.

* Three independent vectors in (4) of norm at most $e^{cn}$.
* One nonzero vector in (4) of norm at most $e^{cn}$ with $v_2(t)<(21/16-\epsilon)n$ for some fixed $\epsilon>0$, before primitive reduction.
* One nonzero vector in (4) of norm at most $e^{cn}$ satisfying the endpoint inequalities in [the sign test (9b)](moments.md#two-consequences-for-nonvanishing).
* A lower bound $e^{1.708n}$ for the shortest nonzero input norm. The more precise [volume comparison (13)](lattice.md#a-lower-bound-test-using-one-minimum) can also be used.

The first test and a limitation of combining filters are explained in [the rank calculation](lattice.md#the-exact-zero-plane). The second follows from [the dyadic calculation](dyadic.md). None of these tests is established at unbounded indices.
