# An all-degree coefficient-length bound for Catalan's constant

Let $G$ denote Catalan's constant. Divide a nonzero integer polynomial by its initial power of $X$ and call the resulting polynomial $P$. The normalized polynomial has nonzero constant term. If its coefficient length $\sum_e |[X^e]P|$ is at most 17, then
$$
                              |P(G)|\ge 2^{-32768}.
$$
Thus an integer polynomial relation for $G$ must have coefficient length at least 18. The length-16 result covers shorter polynomials, so suppose the length is exactly 17. Each coefficient of magnitude $k$ contributes $k$ units at its exponent, all of the same sign. Write $r$ for the number of units above degree 615, and denote their exponents in descending order by $E_1,E_2,\ldots$.

| Case | Certified exclusion |
|---|---|
| $r=0$ or $1$ | A shifted scalar excludes the low polynomial and the survivors of the ordinary filters. |
| $r=2$ or $3$ | Signed modular joins cover every exponent through the all-zero signature and its infinite tail. |
| $r=4,\ E_4\le631$ | The four-term modular join uses $E_3\le791$. |
| $r=4,\ E_4\ge632$ | The normalized 13-unit head is in the complete degree-659 archive. Its four-power real completion fails. |
| $r=5$ or $6$ | A padding argument or the earlier length-11 archive supplies every possible head. The real tail test excludes each one. |
| $r\ge7$ | Removing the high units contradicts the certified minimum at length ten. |

## Integer residues through degree 615

Put $q=2^{512}$, $m=64$, $\Delta=q^{-m}$. The [modular replay](length17_global.py) regenerates the exact nearest integers $R_{j,e}=\lfloor q^jG^e+1/2\rfloor$, using outward intervals. Set $j=1,\ldots,m$. It independently constructs each of the [16 multiplier rows](es615-sixteen.json) on $1\le e\le615$ by taking the centered representative $w_e\equiv-\sum_jv_jR_{j,e}\pmod q$. If $|P(G)|<\Delta$, the integer $z_j=\sum_e [X^e]P\,R_{j,e}$ has magnitude strictly below $1+16/2=9$, since there are at most sixteen nonconstant units and the constant is rounded exactly. Consequently $|z_j|\le8$. The contribution from the $r$ high units to their row sum modulo $q$ therefore has circular distance to zero at most
$$
              (16-r)\max_{1\le e\le615}|w_e|+8\sum_j|v_j|.
$$
The verifier multiplies by $2^{56}/q$, rounds the bound up and adds $r$ to account for rounding down each high signature. It chooses the top sign positive by reversing the whole polynomial if needed. Repeated exponents must have the same sign.

The [shifted witness](shift615.json) supplies an integer $A\equiv1\pmod {31}$. With $\eta=\max_{1\le e\le615}\operatorname{dist}(AG^e,31\mathbb Z)$, directed arithmetic gives $16\eta+|A|\Delta<1$. The constant coefficient therefore excludes the homogeneous case, since any nonzero $|a_0|\le17$ has distance at least one from $31\mathbb Z$. With a single positive top at $D$, apply the same argument to $a_0+AG^D$, allowing $|a_0|\le16$ and error $15\eta+|A|\Delta$. The verifier checks the finite ordinary survivors, then proves $15\eta+|A|(\Delta+G^{258768})<1$ for all higher exponents.

The [independent length-15 component proof](length15_components.md), including its exactly-six-high comparison at cutoff 256, gives $m_{15}\ge2^{-12288}$, and length 14 has the same bound. Here $m_j$ denotes the infimum over normalized polynomials of coefficient length at most $j$. Removing the two largest terms gives $m_{15}\le2G^{E_2}+|P(G)|$, hence $E_2\le97042$. Removing three gives $E_3\le97047$, further bounded by $E_2$. With four high terms, the length-14 remainder after removal of three still has degree at least 616. The pinned length-14 degree-tail minimum exceeds $2\cdot10^{-30}$, giving $E_3\le791$. The replay verifies each threshold with outward powers of $G$. Every rounded digit at $D\ge258768$ is zero. Since $E_2<258768$, one representative covers all those top exponents, preserving order and sign ties.

For two or four high units, the [mixed join](mixed_box.cpp) indexes signed $E_2$, or signed $(E_2,E_4)$, and streams positive $E_1$, or $(E_1,\pm E_3)$. For three, the [inverted join](inverted_box.cpp) enters each positive $E_1$ in every triple of circular bins intersecting its allowed box in the first three coordinates. It then streams signed $(E_2,E_3)$. In both joins the bin width in each coordinate is at least the number of integer positions in the closed allowed interval, which therefore meets at most two consecutive bins across that circle. The search includes both endpoints, checks exponent order and signs, and checks every one of the sixteen required circular distances. For each fixed second exponent $k$, there are exactly $4(k-615)-2$ signed lower pairs in the triple join because $E_3\le E_2\le97042$. The code verifies this total for each completed slice. Use a new journal or omit the journal option for an independent replay.

## A complete real check for four or more high units

Use the wider tolerance $T=2^{-145}$. A counterexample at $\Delta$ would also meet this tolerance. Suppose first that $r=4$ and $E_4\ge632$. The 13 low units yield a normalized head $H$ of degree at most 615 and $|H(G)|\le4G^{632}+T<2^{-78}$. The pinned degree-659, length-13 archive contains every such head with a positive constant term, after reversing sign if necessary. Its canonical sorted-word SHA-256 is `e1fa9af9412ae87c4825cc02a9350f298fcdffab57c1a007c839e532845fedf1`. The [compact archive](archive-h13.txt) reproduces that digest with the [decoder](unpack_archive.py). The [four-tail replay](archive_four.py) evaluates all 4,177 words. It retains 4,097 even allowing head degree through 659 and finds no permissible completion.

If $r=5$, then $H$ has length 12, degree at most 615 and $|H(G)|\le U=5G^{616}+T$. It contains at most one unit in degrees through 659 that are at least 580. Removing two such units would leave a normalized length-ten polynomial of magnitude at most $U+2G^{580}<m_{10}$. For every $x\in[0,U]$, at least two exponents $580\le k\le659$ satisfy $|x-G^k|\le2^{-78}$. To verify this, use the inner intervals $[u_k-2^{-78},l_k+2^{-78}]$, where $[l_k,u_k]$ encloses $G^k$. The [replay](archive_mid.py) checks the endpoints and one interior point of each complementary interval, finding coverage multiplicity at least four on $[0,U]$. Choose an unoccupied exponent and add a unit there with sign opposite to $H(G)$. Its constant coefficient is unchanged and its length becomes exactly 13. The resulting polynomial belongs to the preceding complete archive. Deleting one high unit from the archived words recovers a superset of all possible 12-unit heads. There are 448 distinct candidate deletions, of which 100 meet the stricter head-magnitude bound.

For $r=6$, $|H(G)|\le6G^{616}+T<2^{-73}$. A head exponent at least 546 would imply $m_{10}\le G^{546}+6G^{616}+T$, contrary to the earlier certificate. The complete length-11 archive through degree 545 contains just one eligible head. For $r\ge7$, the remaining normalized head has length at most ten and would have magnitude at most $17G^{616}+T<m_{10}$.

For each surviving head, the real tests apply the same finite truncation at split $s=632$ or $616$. Divide by $G^s$. Discard high exponents whose offsets exceed 720 and test all retained counts $k=0,\ldots,r$. Omitted units contribute at most $(r-k)G^{721}$ on the shifted scale. The integer centers $p_e=\lfloor2^{112}G^e\rfloor$ are certified for the retained offsets. The resulting integer sum must intersect the outward interval for $-2^{112}H(G)/G^s$, enlarged by
$$
                 k+\left\lceil 2^{112}\bigl(T/G^s+(r-k)G^{721}\bigr)\right\rceil .
$$
The search selects offsets in increasing order while more than two terms remain and uses binary search on the complete set of signed pair sums for the final two. This last pair may even precede an earlier chosen offset, a relaxation which can only add candidates. Both real replays find zero candidates. Arbitrarily large exponents are included by the omitted-power bound.

## Reproduction

Compile `outlier_scan.cpp` as in the length-16 replay, and compile `inverted_box.cpp` and `mixed_box.cpp` with a C++17 compiler, optimization enabled. Put each executable next to its source, omitting the `.cpp` suffix. Run the following commands using Python with assertions enabled and a checked-out copy `FRONTIER` of the pinned length-frontier directory from PR #54.

```sh
python -B box_regressions.py
python -B length17_global.py es615-sixteen.json shift615.json
python -B unpack_archive.py archive-h13.txt /tmp/catalan-length13-words.txt
python -B archive_four.py --frontier "$FRONTIER" --words /tmp/catalan-length13-words.txt
python -B archive_mid.py --frontier "$FRONTIER" --words /tmp/catalan-length13-words.txt
```

Two separate full reruns produced the identical [modular replay transcript](length17-output.txt), SHA-256 `5b95dbfc1c4ad8c20778c2df813f8f0915e305d79a887b44e8279833eabb4649`. The triple search considered 18,596,332,658 signed pairs. Of 403,736,274 occupied-bin queries, 307,344,402 ordered top candidates reached the final checks, with no survivors.

The test programs verify signed triples, two-term and four-term joins against complete small enumerations, including positive examples, and check the real-tail relaxation against exact small rational inputs. The predecessor supplies the sharp minima and word-list completeness. [Pinned length-frontier source](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier)
