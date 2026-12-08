# Test a base-4096 approximation against Ridout's theorem

**Archived assignment.** The raw complete-block truncations and every fixed rational rewrite in the two specified zero relations miss the weighted approximation criterion. For other stride-24 formulas, the wider obstruction has explicit coefficient-height and prime-set hypotheses. [Raw truncations and fixed rewrites](../../approaches/enclosures/work/ENC-proposal-alephnan-20261123-ridout-bbp/README.md) · [Further families and exceptions](../../approaches/enclosures/work/ENC-proposal-alephnan-20261124-adelic-digits/README.md)

<details>
<summary>Original research assignment</summary>

**Question.** Do the published base-4096 partial sums for $G$ ever beat the weighted rational-approximation threshold on an infinite subsequence? This path targets **all algebraic degrees** and has an inexpensive test that can retire the raw truncations. Use `approaches/enclosures/work/ENC-proposal-<handle>-<date>-ridout-bbp/`.

**Source statement checked.** For a real algebraic irrational $\xi$, fixed $\epsilon>0$ and coprime $a,q$ with $q>0$, Ridout's theorem permits only finitely many solutions to $q^{2+\epsilon}2^{-v_2(q)}|\xi-a/q|<1$. This takes $S_1=\varnothing$, $S_2=\{2\}$. Infinitely many distinct reduced fractions satisfying the strict bound for $G$ with one fixed $\epsilon$ would therefore suffice for transcendence, using the project's [pinned irrationality statement](../../BIBLIOGRAPHY.md). [Ridout, 1957](https://doi.org/10.1112/S0025579300001182) · [Product form, section 3, (3.1)](https://irma.math.unistra.fr/~bugeaud/travaux/NbChang1.pdf)

Take the 16 coefficients $c_j$ in Bailey, Borwein, Mattingly and Wightwick (18), and write $B(k)=\sum_j c_j/(24k+j)^2$. Truncate **complete blocks**, using
$$
R_N=\sum_{k=0}^{N-1}4096^{-k-1}B(k)=a_N/q_N
$$
in lowest terms. This definition fixes the cutoff and the normalization. Digit extraction by modular arithmetic computes a different object from the reduced denominator of $R_N$. [2013 paper, equation (18)](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf)

**First 60-minute task.** Check $1\le N\le12$ using exact fractions and ENC-0001. For each $R_N$, write $d_N=q_N/2^{v_2(q_N)}$ and enclose the signed error. Then attempt an all-index lower bound for
$$
T_N=q_Nd_N\,|G-R_N|.
$$
Two estimates make this a tractable decision.

1. For primes $12N<p<24N$ congruent to $19$ or $23\bmod24$, identify the unique summand whose denominator contains $p$. Its coefficient is respectively $24$ or $-6$. Carry its valuation through addition of the other terms and reduction. Sum the surviving $2\log p$ using the prime number theorem for each of these two fixed coprime classes. [Fixed-modulus weighted PNT](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf)
2. The source coefficients sum to $-24570$. Obtain the first nonzero asymptotic term of $B(k)$ by expanding this *rational function* at infinity. Use its eventual fixed sign to bound the absolute tail on both sides by constant multiples of $4096^{-N}/N^2$. An upper bound alone cannot establish failure of the criterion.

**Success or stopping rule.** Combine the odd-denominator bound with $q_N\ge d_N$. Decide whether $T_N$ grows exponentially for **all** large $N$, or identify the cancellation that prevents this conclusion. A positive exponential lower rate would rule out the denominator-weighted Ridout test for every subsequence of these raw truncations. A prospective replacement, such as a proven zero relation added to (18), would need to change the surviving residue classes or the error exponent. The proof for one coefficient vector would leave such replacements open. A truly dyadic rounded digit prefix also needs a separate error estimate.

</details>
