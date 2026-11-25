# Three high units and the length-14 minimum

For normalized integer polynomials of coefficient length 14 with at least three coefficient units at exponents above 256, the unique minimizer has degree 736. Its magnitude is approximately $2.01028095889\times 10^{-30}$, with an exact dyadic enclosure and signed word in the [record](length14_three.json). The finite three-high search covered 21,588,185,976 distinct integer head placements. 973,412,090 passed the bit test, 0 full words met the integer radius, and 0 met the true band. Any globally better length-14 polynomial must have degree at most 615 and at most two units above 256.

If a normalized length-17 polynomial with at least six units above exponent 256 has $|P(G)|\le2^{-200}$, delete the three highest units. The 14-unit remainder is in this sharp class. Comparison with three times the power of the third-largest exponent bounds that exponent by 791, counting multiplicities.

Within the stated class, the [four-high-unit result](length14_four.md) and the degree-616-and-above minimum leave only the finite case with exactly three units in degrees 257 through 615. In this case write $P=H+R$, where $H$ has length 11 and degree at most 256. The three signed units of $R$ have exponents in $257,\ldots,615$.

## Integer certificate

Set $S=2^{104}$, $T=2^{-98}$ and let $p_j\le SG^j\le p_j+1$ be the certified outward power centers. Each signed coefficient unit contributes an error of magnitude at most one at this scale. Any $|P(G)|\le T$ must therefore have an integer center of absolute value at most $ST+14=78$. In particular the center $W$ of its head satisfies $|W|\le3p_{257}+78$.

The [native search](length14_three.cpp) enumerates all normalized eleven-unit heads in this interval. It fixes complete nonzero coefficients at increasing exponents. Its low-head magnitude checks, closed signed-pair lookup, and outward phase tests are the same safe integer checks as in the previous component calculations.

For any signed three-unit tail center $z$, mark the index
$$
\left\lfloor |z|/256\right\rfloor\bmod 2^{30}
$$
in a bit array. Reversing all three signs preserves $|z|$, so the first sign is fixed positive during construction. There are 30,845,639 admissible signed placements with this convention, including repeated exponents of equal sign. If $|W+z|\le78$, the magnitude $|z|$ belongs to $[\max(0,|W|-78),|W|+78]$. Its width is less than 256. Testing both endpoint indices, including wraparound, therefore discards a head only when no legal tail center can complete it. Bit collisions can retain extra heads.

For every head passing the bit test, an outward three-unit phase check is followed by an exact integer search. Choose the smallest high exponent $e$ and its sign, then query a sorted table of every allowed signed high pair in the closed interval centered at $-W\mp p_e$ with radius 78. Check the ordering and matching signs at equal exponents. This recovers precisely the retained complete integer words. The final verifier reevaluates each with 384-bit rational power intervals.

The first four signed exponent units in a normalized head assign it to one of 512 hash buckets. All continuations share the same bucket and every bucket is checked. The partition has no randomness or probabilistic rejection. Dense reference searches at $x=2/3$ compare all results across a seven-bucket partition and include genuine words lying exactly on the integer search boundary.

## Reproduction

The [driver](length14_three.py) uses the same predecessor files as the length-15 component and four-high-unit certificates. The replay uses Python 3.10 or later and a C++20 compiler with 128-bit integer support and 32-bit unsigned integers, such as GCC or Clang on x86-64. With those components present, repeat all 512 partitions or check one partition against the [counts table](length14_three_counts.tsv).

~~~sh
python -B length14_three.py --workers 4 --journal length14-three-journal
python -B length14_three.py --partition 173
~~~

Each journal entry binds the native source, power input and integer parameters. A new directory checks every search from scratch. An interrupted run can resume using its existing directory. The [record](length14_three.json) includes the full counts-table digest and the exact winning interval. For a separate checkout use `--frontier` for the pinned PR #54 directory, `--components` for the length-15 code, and `--four` for the preceding four-high-unit record. [Pinned PR #54 package](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier)
