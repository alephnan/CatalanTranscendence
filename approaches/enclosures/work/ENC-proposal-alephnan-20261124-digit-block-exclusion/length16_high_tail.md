# Length 16 with at least five coefficient units above degree 460

Let $G$ denote Catalan's constant. Divide an integer polynomial by its initial power of $X$ and choose its overall sign to leave a positive constant coefficient. If its coefficient length is exactly 16 and at least five coefficient units have exponent greater than 460, the [certificate](length16_high_tail.json) verifies $|P(G)|>2^{-130}$ in all degrees. A coefficient of magnitude $j$ supplies $j$ units.

Write $P=H+X^{461}R$ with $\deg H\le460$ and $r$ coefficient units in $R$. If $|P(G)|\le T=2^{-130}$, then $|H(G)|\le rG^{461}+T$. The certified length-eight minimum exceeds $16G^{461}+T$. Thus $r\ge8$ is impossible and only $r=5,6,7$ require enumeration. This proof uses the earlier length-eight minimum and signed power intervals. It is independent of any length-14 or length-15 exclusion.

## A finite check for arbitrary high exponents

Fix $M=720$ and discard from $R$ all units with exponent greater than $M$, leaving $k\in\{0,\ldots,r\}$ units in $R_0$. The omitted sum has magnitude at most $(r-k)G^{M+1}$. A necessary condition is therefore
$$
 \left|G^{-461}H(G)+R_0(G)\right|\le T/G^{461}+(r-k)G^{M+1}.
$$
This treats arbitrarily many large exponents up to the total coefficient-length budget, including repeats and signs. The zero-unit case covers the possibility that every high exponent was discarded.

For $S=2^{104}$, the driver verifies $p_j\le SG^j\le p_j+1$ and $q_j\le SG^{j-461}\le q_j+1$ for each index used. The shifted head powers can exceed 128 bits. Each is represented by Euclidean division into a 64-bit lower limb and an upper integer. The signed sums of those limbs are accumulated separately and combined only after the small head condition has been checked. The program guards the range on recombination.

Write $h=16-r$. The finite head search keeps all centered integers of magnitude at most $h+\lceil S(rG^{461}+T)\rceil$. For a retained head, form $C=\sum_j[X^j]H\,q_j$. A completion with $k$ retained tail units must satisfy
$$
 \left|C+\sum_j [X^j]R_0\,p_j\right|
 \le h+k+\left\lceil S\bigl(T/G^{461}+(r-k)G^{M+1}\bigr)\right\rceil .
$$
The program enumerates the complete coefficients of each finite tail at increasing exponents. It uses the exact pair table and outward two-, three- and four-unit phase tests of the pinned length-frontier package. Two dense enumerations at $x=2/3$ check recovered sets of signed words for several retained counts, including nonempty matches. Searches for a full-degree $P$ need no assumption on its highest exponent.

The search checked 2 nine-unit heads, 433 ten-unit heads and 53,501 eleven-unit heads. None had a retained-tail candidate at any allowed count. The same bound holds for every normalized polynomial of length at most 16 with at most eleven units in degrees through 460. Indeed, if its length is smaller, pad it to length 16 with one distant monomial of the missing multiplicity. Choose the sign to reduce the absolute value at $G$ when this value is nonzero. A zero can be perturbed by less than $T$. A counterexample would therefore produce a length-16 counterexample with at least five high units.

## Reproduction

Run the [driver](length16_high_tail.py) with Python 3.10 or later and a C++20 compiler. By default it compiles the [native search](length16_high_tail.cpp), verifies the dense controls, repeats the finite enumeration, and compares all counts with the record.

~~~sh
python -B length16_high_tail.py
~~~

The driver accepts `--frontier DIR` for a separate checkout of the pinned predecessor. The predecessor's own replay proves the input minimum. [PR #54 at its pinned commit](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier)
