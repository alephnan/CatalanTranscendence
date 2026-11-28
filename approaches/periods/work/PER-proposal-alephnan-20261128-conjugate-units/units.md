# An S-unit cannot be 1 at every prime in a proportional interval at linear height

Let $K$ be a fixed number field, $S$ a fixed finite set of its finite prime ideals, and $h$ the absolute logarithmic Weil height. An $S$-unit is a nonzero element with valuation zero outside $S$. Normalize a prime-ideal valuation to have value one on a uniformizer.

**Theorem 1 (proved here).** Fix $0<c_0<c_1$ and $C>0$. For all sufficiently large real $M$, the only $S$-unit $w$ satisfying $h(w)\le CM$ and
\[
       w\equiv1\bmod\mathfrak p
       \quad\text{for every }\mathfrak p\mid p,\quad c_0M<p<c_1M
       \tag{1}
\]
for all rational primes $p$ in the interval is $w=1$. In particular this holds in a fixed field of arbitrary unit rank. There is no requirement that $K$ be real or that $w$ have field norm one.

Extend $K$ to a fixed Galois closure and take all primes above $S$ and their conjugates. The height is absolute and (1) passes to every prime above the original primes, so assume $K/\mathbb Q$ Galois. Let $U$ be its $S$-unit group and $\mu$ its roots of unity. Theorem 5.11 of Milne gives $U/\mu\simeq\mathbb Z^r$. A nonidentity torsion element can satisfy (1) for only bounded $M$, since the nonzero difference from 1 has only finitely many prime divisors. There are finitely many torsion elements. [Milne, *Algebraic Number Theory*, v3.08, Theorems 5.11 and 8.31](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

Suppose for a contradiction there is an infinite sequence of nontorsion examples with $M\to\infty$. Choose generators for the free part, let $g$ be the positive gcd of the integer exponents of $w$, and write
\[
                       w=\zeta v^g,\qquad \zeta\in\mu,\quad v\in U.
                       \tag{2}
\]

## Fixed Kummer fields force the exponent gcd to grow

Fix an odd prime $\ell$ coprime to $|\mu|$. If infinitely often $w\notin U^\ell$, the finite group $U/U^\ell$ allows passage to one fixed nontrivial class $uU^\ell$. The representative $u$ is not an $\ell$-th power in $K$: any such root would have zero valuations away from $S$. It remains a nonpower in $L=K(\zeta_\ell)$, since the degree $[L:K]\mid\ell-1$ is prime to $\ell$. Indeed, taking the relative norm of a putative root would make $u^{[L:K]}$ an $\ell$-th power in $K$, contradicting Bézout’s identity.

The extension $E=L(u^{1/\ell})/L$ is cyclic of degree $\ell$. To obtain rational primes use its normal closure $\widetilde E$ over $\mathbb Q$. Choose $\sigma\in\operatorname{Gal}(\widetilde E/L)$ whose restriction to $E$ is nontrivial. The fixed-field Chebotarev prime-counting theorem gives a positive density, in the prime number theorem sense, for the rational primes with Frobenius conjugate to $\sigma$. In particular every sufficiently late interval $(c_0M,c_1M)$ contains one outside the finitely many bad primes. For a suitable prime of $\widetilde E$ above it, the Frobenius equals $\sigma$. This rational prime splits completely in $L$ since $L/\mathbb Q$ is Galois. At the prime of $L$ so selected, $u$ is not an $\ell$-th power in the residue field. Otherwise the separable polynomial $X^\ell-u$ would split there, giving trivial Frobenius on $E$. But $w=u b^\ell$ with $b\in U$, and (1) makes $u$ a residue $\ell$-th power. This contradiction proves $w\in U^\ell$ eventually, for every such fixed $\ell$. All these primes eventually divide $g$. Taking arbitrarily many fixed ones proves $g\to\infty$. The proof has used only fixed fields to obtain this qualitative conclusion.

## Count the possible orders in finite fields

There is a positive height gap for nontorsion elements of the fixed field, by Northcott finiteness and the characterization of height zero as torsion. Equivalently this follows from discreteness of the logarithmic $S$-unit lattice on the fixed group in use. Thus (2) gives
\[
               h(v)=h(w)/g\le CM/g,\qquad g=O_{K,S,C}(M).
\]
Put $t=|\mu|$ and $N=tg$. There are $\asymp_K M/\log M$ rational primes in the interval splitting completely in $K$, by Chebotarev. At each such prime select one degree-one prime ideal. The multiplicative order $d$ of the reduction of $v$ divides both $N$ and $p-1$, by (1) and (2). We will bound the entire count by $o(M/\log M)$.

* If $d\le\sqrt g$, each prime of order $d$ contributes at least $\log(c_0M)$ to the logarithm of the norm of the numerator ideal of $v^d-1$. That numerator has logarithmic norm at most $[K:\mathbb Q]\,h(v^d-1)\le [K:\mathbb Q]\,(dCM/g+\log2)$. This follows by computing the finite denominator contribution to the height of $(v^d-1)^{-1}$. The number of primes in this range is at most $O\big(\tau(N)(M/\sqrt g+1)/\log M\big)$.
* If $\sqrt g<d\le\sqrt M$, the Brun–Titchmarsh theorem gives at most $O_{c_1}(M/(\varphi(d)\log M))$ primes for each $d$, since $p\equiv1\bmod d$. For $d\mid tg$ we have $d/\varphi(d)\le 2^{\omega(d)}\le\tau(tg)$. The count in this range is at most $O(M\tau(N)^2/(\sqrt g\log M))$. [Maynard, *On the Brun–Titchmarsh theorem*, Theorem 1.1](https://ora.ox.ac.uk/objects/uuid%3Af34a2af4-c36d-4f9b-bad7-016a7a989203/files/m22685a8edf2e5142a452f7a8fd0f6ea3)
* If $d>\sqrt M$, counting all integers congruent to $1\bmod d$ gives $O(\tau(N)(1+\sqrt M))$.

Here $\tau(k)$ is the divisor count and $\omega(k)$ is the number of distinct prime factors. For every fixed $\epsilon>0$, $\tau(k)\ll_\epsilon k^\epsilon$: for sufficiently large primes $p$, $j+1\le 2^j\le p^{\epsilon j}$, and the suprema of $(j+1)p^{-\epsilon j}$ at the remaining primes give a fixed constant. As $N=tg$, $g\to\infty$ and $g=O(M)$, all three estimates are $o(M/\log M)$. For $g>M$ the ranges can overlap, which only increases the upper bound. This contradicts the count of split primes and proves Theorem 1. The middle range matters when the common divisibility of the exponents grows arbitrarily slowly.

For the application, the field, set of allowed primes, degree and height constant are each fixed *before* the limiting index tends to infinity. The fixed-field proof supplies no numerical cutoff or rate for the growth of the largest prime divisor.
