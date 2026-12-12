# Common equations on the symmetric square

Use [§§1–3 of the theorem](proof.md), $m=o(N)$, $\delta=1/16$, an arbitrary finite list of short pairs at size $N$, and their concatenated prefix vectors $U,V$ of length $M$. Assume $\|V\|_\infty\le e^{418N}$, so $\|U\|_\infty\ll e^{418N}$ as $G\ne0$. Here $W$ denotes the prefix space of normals in §3 of that proof. The following claims hold for all sufficiently large $N$, with the cutoff independent of the collection.

Work in the rational symmetric $M\times M$ matrices with pairing $\langle J,K\rangle=\sum_{i,j}J_{ij}K_{ij}$. Put
$$
  \mathsf A=UU^{\mathsf T},\qquad
  \mathsf B=UV^{\mathsf T}+VU^{\mathsf T},\qquad
  \mathsf C=VV^{\mathsf T}.
$$
Their contractions with $J$ are denoted $Q_J,R_J,V_J$. Thus $R_J=2U^{\mathsf T}JV$, and $S_J=rQ_J-R_J$, $T_J=V_J-\sigma Q_J$ are exactly (1) used on the same concatenated vector in each factor.

## 1. Congruence equations

Define $\mathcal H$ as the orthogonal complement of the rational span of the following integer symmetric matrices,
$$
        |J|_1\le e^{79.1N},\qquad S_J=0,\qquad D_m^2\mid V_J .
$$
We have
$$
       \mathcal H\subseteq\operatorname{Sym}^2(W^\perp),\qquad
       \dim\mathcal H\le11.                                         \tag{T1}
$$
For the inclusion, take any generator $x$ of $W$ with $|x|_1\le e^{50.5N}$. The first implication in [the theorem](proof.md) gives $x^{\mathsf T}U=x^{\mathsf T}V=0$. For every coordinate vector $e_j$, the matrix $xe_j^{\mathsf T}+e_j x^{\mathsf T}$ satisfies all three conditions since its norm is at most $2e^{50.5N}$. Thus each $K\in\mathcal H$ has $2x^{\mathsf T}K e_j=0$ and all its columns lie in $W^\perp$. By symmetry this is membership in the indicated symmetric square, whose dimension is at most $45$ by the prefix bound.

If $\dim\mathcal H\ge12$, choose twelve standard symmetric directions independent modulo the defining span. A standard direction is a single diagonal unit or a symmetric pair of off-diagonal units. Take integer coefficients between zero and $\lfloor e^{79.1N}/24\rfloor$ on those directions. On that box the map
$$
    J\ \longmapsto\
       \left(\frac{\operatorname{den}(r)S_J}{D_m},\
                        V_J\bmod D_m^2\right)
$$
is injective by considering differences. The first component is integral by (4), with absolute value $\ll e^{(836+79.1)N}/D_m$. Hence the number of values is at most $\exp((836+79.1+28.5+o(1))N)$, while the box has size $\exp((12\cdot79.1+o(1))N)$. This is impossible and proves (T1).

The matrix $r\mathsf A-\mathsf B$ belongs to $\mathcal H$. **Under $F(G)=0$** the congruence implication in [§2](proof.md) gives $\mathsf C-\sigma\mathsf A\in\mathcal H$ as well. Therefore in the quotient by $\mathcal H$ the three images satisfy
$$
    \overline{\mathsf B}=r\,\overline{\mathsf A},\qquad
    \overline{\mathsf C}=\sigma\,\overline{\mathsf A}.                 \tag{T2}
$$
In particular $\mathsf A,\mathsf B,\mathsf C$ all belong to $\mathcal H+\mathbb Q\mathsf A$, of dimension at most twelve. The space $\mathcal H$ may already contain $\mathsf A$. If $F(\theta)\ne0$, every individual generating $J$ additionally satisfies (6) under the same real hypothesis. That divisibility pertains to the bounded integer generators and need not survive rational linear combination.

## 2. Exact equations and a different size range

Let $\mathcal H_0$ use instead the generators
$$
        |J|_1\le e^{101.1N},\qquad S_J=0,\qquad V_J=0 .
$$
Then $\mathcal H_0\subseteq\operatorname{Sym}^2(W^\perp)$ by the same argument. Under $F(G)=0$ we have $\mathsf A,\mathsf B,\mathsf C\in\mathcal H_0$, by the exact implication in [§2](proof.md). For this size range even products $xy^{\mathsf T}+yx^{\mathsf T}$ of two generators of $W$ satisfy the norm constraint because $2e^{101N}\le e^{101.1N}$ eventually.

Unconditionally, $\dim\mathcal H_0\le13$. To prove it, suppose fourteen symmetric directions are independent modulo the defining span and use the corresponding box with upper endpoint $\lfloor e^{101.1N}/28\rfloor$. Equality of the three integers $Q_J,R_J,V_J$ at two points implies equality of $S_J,V_J$, so the triple map is injective. With $\gamma=101.1$ we have
$$
\begin{aligned}
  &|Q_J|\ll e^{(836+\gamma)N},\qquad D_m^2\mid Q_J,\\
  &|R_J-2GQ_J|\ll e^{(418+\gamma-\delta)N},\qquad
           D_m\mid R_J,\qquad \nu(R_J-2\theta Q_J)\ge s_m,\\
  &|V_J-GR_J+G^2Q_J|\le e^{(\gamma-2\delta)N},\qquad
                  \nu(V_J-\theta R_J+\theta^2Q_J)\ge 2s_m .
\end{aligned}
$$
These follow by expansion using the real errors, (4) and integrality. For fixed $Q_J$ the allowed $R_J$ lie in a single class modulo $D_m2^{s_m}$ if present. For fixed $Q_J,R_J$ the allowed $V_J$ lie in a single class modulo $2^{2s_m}$ if present, as seen by subtraction in $\mathbb Q_2$. Counting in order gives a log cardinality divided by $N$ at most
$$
    (836+\gamma-2d_*)+(418+\gamma-\delta-d_*-e_*)
            +(\gamma-2\delta-2e_*)+o(1)<14\gamma .
$$
All three parenthesized rates are positive. This contradicts the box count. As with (T1), the dimension controls the equations on bounded products. It gives no vector violating a prescribed equation at unbounded indices.
