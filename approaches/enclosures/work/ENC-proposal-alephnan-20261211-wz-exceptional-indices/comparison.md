# Comparing the three arithmetic routes

## Rate check and selection

The fixed symmetric WZ criterion concerns every hypothetical algebraic degree of $G=L(2,\chi_{-4})$. At row ratio five and slope $5/7$, the required log-product rate per $n$ is below $15.3932885026\ldots$. #108's usual rate lies between 69.144 and 69.150. Its exceptional-index count allows infinite sparse subsequences. Three distinct readers compared the following bottlenecks before the cross-row obstruction was selected. [Pinned all-degree criterion](inputs.md)

| Candidate | Exact missing input or obstruction | Economical test |
| --- | --- | --- |
| A sparse congruence construction on $n,5n$ | Construct infinitely many actual products below $4{,}844{,}179^n$. Even one surviving power at enough carry primes would defeat the construction. Protecting a chosen small modulus controls too little prime mass. | Isolate the pooled weight of carry primes absent altogether. Three multiples $7\cdot2^j$ remove none of the tested carry primes. |
| The fixed pair at two qualifying indices | A single pair gives the individual floor $6h=13.0997666\ldots$. Comparing $5n$ and $m$ brings the dyadic and real lcm bound to the scale of both putative hits. Common prime squares produce a strictly positive lower margin. | Check all 90 rational ratio boxes and the identical middle endpoint at $m=5n$. [Selected proof](arithmetic.md) |
| A different paired ratio and distinct slopes | #106 already permits arbitrary fixed ratios on one ray. A genuinely unequal-slope example retains polynomial escape, but balancing the real exponents makes the determinant incompatible with the symmetric cutoff. Unequal powers can then help only if a scalar all-degree saving is already present. | Check the real-rate difference against $8\log2$ and compare the exact product with the rational 21st power of the new cutoff. |

## A. How much cancellation a sparse construction must explain

The following calculations assume the #100 prime-cell inputs. For $N=n,5n$, let $k=\lfloor5N/7\rfloor$, $U=2k+4N$, $r=2N\bmod p$, and $y=(k+(p-1)/2)\bmod p$. Count an odd prime in a carry cell if $p\le U$ and $y+r\ge p$. Count occurrences separately at each row. One may first keep $\epsilon N<p\le U$, then take $\epsilon\downarrow0$. Legendre's formula for the factorial quotient in [the input review](inputs.md) gives the carry log mass $(H+2\log2)N+o(N)$. Indeed higher prime powers contribute $O(\sqrt{U}\log U)$, and the small-prime first-power mass is $O(\epsilon N)$. In the same sense the surviving no-carry squares contribute at least $hN-o(N)$.

A hit of the original integer bound has room for only
$$
 (\log4{,}844{,}179-6h)n+o(n)=2.2935217354\ldots\,n+o(n)
$$
beyond these no-carry squares. Each carry prime present at all in the reduced denominator costs at least $\log p$. Consequently absent carry primes must account for at least $23.72802353\,n-o(n)$, over $91.186\%$ of the pooled carry-prime log mass. A zero of the leading cube residue at a prime only lowers its exponent by at least one. Disappearance of that prime requires all its powers to cancel.

If all prescribed large-prime congruences in a construction use divisors of a nonzero integer $M_n$ with $\log|M_n|=o(n)$, their possible contribution to cancellation at both rows is at most $6\log|M_n|$. The clearing factor bounds each proportional-prime exponent by three. Primes $p\le\epsilon n$ contribute at most $O(\epsilon n)+o(n)$ to the total available weight, using the same lcm and binomial valuation bound. Such prescribed congruences alone cannot account for the loss. Extra cancellations away from those primes remain possible on the same sequence.

For a concrete check set $z=y+r-p+1$ at a carry. Then $14z-19r\equiv7-2(5N\bmod7)\pmod p$ follows from $7k=5N-(5N\bmod7)$. At $n=7,14,28$, both monotone WZ paths give product/cutoff bit counts $640/156,\ 1352/311,\ 2707/622$. The congruence holds in all 225 carry occurrences with $p^2>U+1$. Every such prime divides the reduced denominator of its row. These are finite controls on an explicit sparse candidate. [Witness replay](witness.py)

## B. What distinguishes the selected comparison

With the smaller integer budget, the lcm of the two denominators in a single hit has lower rate $K=10.06014\ldots$, already below the outer row's individual floor $5h=10.91647\ldots$. Combining just these floors and guaranteed common squares cannot reach the target. At two putative hits, the ratio of the *middle* rows varies. On the remaining critical range every protected prime square common to those rows strengthens the determinant lower bound without increasing either hit budget. This supplies a checkable positive margin at every ratio through 9.15, apart from exact row equality. The method rules out a class of two-hit schedules and leaves the infinite-occurrence question open.

## C. Changing the ratio and slopes

At a common slope $5/7$ and row ratio 3, the symmetric threshold from #106 is $2A+B/3=10.87832\ldots$. For $z=n/p$, the no-carry test works for both $s=1,3$ on the three open intervals
$$
 (1/2,21/38),\qquad (7/10,91/114),\qquad(5/6,35/38).
$$
Their floor pairs $(\lfloor2sz\rfloor,\lfloor5sz/7+1/2\rfloor)$ are respectively $(1,0)/(3,1),\ (1,1)/(4,2),\ (1,1)/(5,2)$. Taking reciprocals sends each interval $(a,b)$ to $(1/b,1/a)$ in $p/n$. Twice their total length is $8/21+32/91+8/35=1312/1365$. Trimming and the prime number theorem give this lower rate for the common gcd. The real and dyadic lcm estimate adds $K$, giving a log-product floor $11.02131\ldots$ and surplus $0.14299\ldots$. This particular new arithmetic comparison covers every symmetric degree at ratio three.

For a genuinely different pair, take $(n,2n)$ and $(2n,\lfloor10n/7\rfloor)$. Let $E_1=10\log2,\ E_2=2A$ denote their positive real error exponents per $n$. They differ, so the lexicographic pairs $(iE_1+jE_2,i+j)$ still separate all monomials of each fixed bidegree. The inferred symmetric cutoff changes to $(E_1+E_2)/2+B/3=9.82909\ldots$. The nonzero lcm determinant alone forces a product rate at least $\min(E_1,E_2)+B=12.47664\ldots$. The replay checks the strict excess by exact integer powers at three floor controls.

The obstruction also explains what changing the bidegree would buy here. In any fixed rectangle $(u,v)$, write $z_i=\log(q_i^2|R_i-G|)$. The same determinant gives
$$
 z_1+z_2\ge(2B-|E_1-E_2|)n-o(n)>Bn
$$
eventually. If neither row has a scalar Roth saving of fixed exponential size along a subsequence, each $z_i\ge-o(n)$ in lower-limit terms. Hence $uz_1+vz_2\ge\min(u,v)Bn-o(n)$. The diagonal dyadic gain of the pinned rectangular test is $2MB/D<\min(u,v)B$, with $D=(u+1)(v+1)$ and $M=\sum_{j=1}^{\min(u,v)}(u-j+1)(v-j+1)$. A mixed power saving would therefore already force a scalar all-degree saving at one row. This is a limitation for those forms and this pair. Changing the ratio alone supplies no estimate on the exceptional reduced denominators of the original test. [Rectangular product and escape](https://github.com/alephnan/CatalanTranscendence/blob/d35481331f8c9ca6ed4c3c940c7ee73746af0a85/approaches/determinants/work/DET-proposal-alephnan-20261128-tensor-rank/proof.md)
