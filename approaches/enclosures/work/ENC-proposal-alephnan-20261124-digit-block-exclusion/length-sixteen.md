# The length-16 low-count computation

Let $P$ be an integer polynomial with nonzero constant and coefficient length at most 16. Set $q=2^{512}$, $m=64$, $E=q^{-m}$ and $d=461$. The [compact verifier](compact_sixteen.py) proves
$$
                    |P(G)|\ge E
$$
for every such $P$ with at most four coefficient units above degree 461. A repeated exponent contributes its full coefficient magnitude to the unit count. This calculation uses the same [six digit rows](d461-six.json) and [shifted scalar](shift461.json) as the [length-15 certificate](outliers.md). It also uses the previously verified [global length-14 bound](README.md) $m_{14}\ge2^{-12288}$.

## Bounds and terminal exponent

Write the $r$ high units at $D=E_1\ge E_2\ge\cdots\ge E_r$ and multiply $P$ by its leading sign so their top sign is positive. As in the length-15 proof, $|P(G)|<E$ would imply the congruences (1) of that proof. The nonconstant length is now at most 15. The integer rounded carries have magnitude strictly below $1+15/2$ and hence at most 8. The low nonconstant coefficient length is at most $15-r$. Thus each ordinary row uses
$$
                 L_i(r)=(15-r)\lVert w_i\rVert_\infty
                               +8\lVert v_i\rVert_1 .
$$
The closed 56-bit search interval has radius $\lceil 2^{56}L_i(r)/q\rceil+r$.

The same $t=A/31$ supplies $\eta\ge\max_{1\le e\le461}\|tG^e\|$. The verifier checks $15\eta+|t|E<1/31$ for the homogeneous case. A single high unit requires $\|t(a_0+G^D)\|\le14\eta+|t|E$ with $1\le|a_0|\le15$. It checks every allowed $a_0$ at the 97 finite exponents surviving the ordinary rows. Beyond the all-zero terminal exponent, the verified inequality $14\eta+3|t|E/2<1/31$ excludes every larger $D$, since $G^D<E/2$ and $\|a_0t\|\ge1/31$.

Deleting the highest two units leaves a normalized polynomial of length at most 14. The exact directed power bound
$$
                 2G^{97043}+E<2^{-12288}
$$
therefore gives $E_2\le97042$. In the same way the archived minima $m_{13}$ and $m_{12}$ give $E_3\le748$ and $E_4\le667$. The exponent $D_0=258768$ is the first for which the certified power upper endpoint gives $q^m G^{D_0}<1/2$. One all-zero signature represents every $D\ge D_0$. Each other high exponent is strictly smaller than $D_0$.

## Noncontiguous circular joins

For two high units, index the signed $E_2$ and stream $D$. For three, index signed $E_2$ and stream $(D,\pm E_3)$. For four, index $(\pm E_2,\pm E_4)$ and stream $(D,\pm E_3)$. Placing the two long horizons on opposite sides keeps the index within the size recorded below. Each indexed signed exponent is stored in a 32-bit word.

The [C++ join](mixed_join.cpp) partitions the first two residue circles into bins, using the same inclusive-width rule as the length-15 bucket proof. Each permitted interval of radius $u$ contains $2u+1$ integer positions, at most the bin width. Thus it meets at most two circular bins per coordinate, including at a wrap. Every indexed placement in those bin pairs is tested against all selected row radii. The final test checks all descending exponent inequalities and equality of signs at tied exponents, including ties across the two halves. Hence every genuine polynomial placement is tested.

| High units | Indexed placements | Streamed placements | Bucket candidate visits | Surviving tuples |
|---|---:|---:|---:|---:|
| 2 | 193,162 | 258,307 | 143,936 | 0 |
| 3 | 193,162 | 148,185,849 | 27,429,194 | 0 |
| 4 | 79,497,872 | 148,185,849 | 390,860,514 | 0 |

Together with the [separate lower bound](length16_high_tail.md) $|P(G)|>2^{-130}$ for length-16 polynomials having at least five units above degree 460, this proves $|P(G)|\ge2^{-32768}$ at every degree. Indeed, any word with more than four units above 461 has at least five above 460; shorter lengths are already covered. An arbitrary nonzero polynomial can be normalized by dividing out its largest power of $X$. It follows that a polynomial relation for $G$ must have coefficient length at least 17.

The [regression](mixed_regression.py) compares every output against independent exhaustive enumeration on 72 small signed instances, with 3,593 canonical hits. With the existing GMP scanner compiled and the length-frontier certificate in `$minima`, run

```sh
g++ -std=c++17 -O3 mixed_join.cpp -o mixed_join
python -B mixed_regression.py
python -B compact_sixteen.py d461-six.json shift461.json "$minima"
```
