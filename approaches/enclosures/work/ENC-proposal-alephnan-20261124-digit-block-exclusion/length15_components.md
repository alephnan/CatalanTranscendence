# Degree-256 certificate through coefficient length 15

Let $G$ be Catalan's constant. For any nonzero integer polynomial $P$ of coefficient length $\sum_e|[X^e]P|\le15$, divide out its initial power of $X$ and choose the overall sign to give a positive constant term. The resulting polynomial $Q$ obeys
$$
                         |Q(G)|\ge 2^{-12288}.
$$
This implies that $P(G)\ne0$ in every degree. The numerical bound uses the normalized polynomial because initial powers of $X$ multiply its value by powers of $G$.

An additional sharp result holds for normalized polynomials of length exactly 14 with at least five coefficient units above exponent 256. Their unique minimum is the degree-736 polynomial listed in the [record](length15_components.json). Write its absolute value as $\delta_{14}$. The record encloses it near $2.0102809588920444\times10^{-30}$. Any polynomial improving this value at length 14 must have degree at most 615 and at most four coefficient units above 256.

## Integer enumeration

Count a coefficient of magnitude $j$ as $j$ units at its exponent. Split a normalized polynomial as $H+X^{257}R$, with $\deg H\le256$, and let $h$ and $r$ be the respective coefficient lengths. Set $S=2^{104}$ and $U=2^{88}$. The [integer search](length15_components.cpp) uses $p_j\le SG^j\le p_j+1$ and $q_j\le UG^{j-257}\le q_j+1$ for $0\le j\le256$ in the latter table. The [driver](length15_components.py) verifies the second table by dividing 384-bit rational intervals outwards.

If $|P(G)|\le T$, searching the ordinary powers for $H$ needs to retain only integer centers of absolute value at most $h+\lceil S(rG^{257}+T)\rceil$. For each retained head, form
$$
 C=(S/U)\sum_j [X^j]H\,q_j .
$$
Then the tail centers obey
$$
 \left|C+\sum_j [X^j]R\,p_j\right|\le h(S/U)+r+\lceil ST/G^{257}\rceil .
$$
The search chooses a complete nonzero coefficient at each increasing exponent and checks an exact sorted pair table when two units remain. The outward phase-membership tests from PR #54 prune tails of two through four units, and optionally five. These tests apply at any signed integer starting center. The two searches stream their candidates, so each retained head can be checked immediately. Dense tests at $x=2/3$ include genuine matches for positive and negative centers and 288 five-tail matches.

At length 14, degree at least 616 is covered by the sharp tail minimum in PR #54. In degrees through 615 the wider tolerance $2^{-98}>\delta_{14}$ gave zero tail matches. The low-head counts for $r=5,6,7,8$ were respectively 7,808,263, 102,281, 936 and 3. With nine or more high units the head length is at most five. The certified bound $m_5>15G^{257}+2^{-98}$ excludes this case. The degree-736 winner itself has five high units, so it attains the restricted sharp minimum.

## All degrees at length 15

For a polynomial with at least six high units, deleting its highest unit leaves a normalized length-14 polynomial in the preceding sharp class. Thus $\delta_{14}\le G^D+|P(G)|$ for its highest exponent $D$. The exact comparison $G^{780}+2^{-107}<\delta_{14}$ gives $D\le779$ in that band. The filed narrow exclusion uses the larger finite cap 884.

| High units above 256 | Exclusion |
|---|---|
| 0 or 1 | The homogeneous and single-outlier tests of PR #57 give the bound $2^{-12288}$. |
| 2 through 5 | The signed modular joins of PR #57 return no surviving placements. The largest exponent is unrestricted. |
| 6 | The same join, using the admissible cap 884, checks 54,268,830 lower placements and 141,965,263 upper placements. None of its 486,285,570 bin visits gives a surviving tuple. |
| 7, 8 or 9 | Through degree 884 the enclosure search finds no match at $T=2^{-200}$. It checks 119,377, 1,062 and 4 low heads respectively. |
| At least 10 | The head length is at most five and $m_5>15G^{257}+2^{-98}$. |

For the six-unit join, deleting the highest $j$ coefficient units gives $m_{15-j}\le jG^{E_j}+2^{-200}$, where $E_j$ is the $j$th largest exponent with multiplicity. The driver checks the resulting caps 744, 663, 614, 563 and 461 for $j=2,\ldots,6$. Lengths below 15 use the all-degree theorem of PR #57.

## Sharp length-15 component

Among normalized length-15 polynomials with at least six coefficient units above exponent 256, the unique minimum has degree 710 and magnitude approximately $2.407495068039\times10^{-33}$. The signed exponents and exact 384-bit interval are in the [record](length15_components.json). The degree-779 bound proved above covers the entire band $2^{-107}$. A complete search found 2 polynomials in that band; the winning interval ends below every other lower endpoint. The degree-736 length-14 winner plus $X^{779}$ is among the band members. Use `--part real --sharp` to reproduce the wider enumeration.

Deleting one or two highest units from any length-16 polynomial with at least seven units above exponent 256 leaves members of the sharp length-15 and length-14 components. For $|P(G)|\le2^{-200}$, outward comparison gives largest exponent at most 855 and second largest at most 786, counting multiplicities.

## Fresh replay

The default command builds both native search programs and the signed-residue join, reconstructs the digit-dual matrix, reruns all listed searches and compares the real counts with the checked-in JSON. It needs Python 3.10 or newer, NumPy, a C++20 compiler and GMP development headers. With the required packages in neighboring work directories, run

~~~sh
python -B length15_components.py
~~~

For separate checkouts, pass the length-frontier package with `--frontier` and the degree-256 digit-block package with `--digit-block`. The driver checks the predecessor files' hashes. Use `--part real` for the component enumeration, `--part residues` for the digit joins, or `--part control` for the dense regressions. PR #54 supplies the global minima through length 13 and the degree-616 tail theorem. PR #57 supplies the global length-14 lower bound and the proof of the modular sieves. Their individual complete replays verify those prerequisites. [Pinned PR #54 package](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier) · [Degree-256 digit certificates in PR #57](https://github.com/alephnan/CatalanTranscendence/pull/57)
