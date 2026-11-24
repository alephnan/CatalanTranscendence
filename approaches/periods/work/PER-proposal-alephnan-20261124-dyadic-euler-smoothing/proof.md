# Height of the two-cutoff Euler extrapolate

All cutoffs are real, logarithms are natural, and denominator means the positive denominator in lowest terms. For odd primes put $F(p)=p^2-\chi_{-4}(p)$, where $\chi_{-4}(p)=1$ for $p\equiv1\pmod4$ and $-1$ otherwise. Write
$$
 A_t=\prod_{2<p\le t}p^2,\quad B_t=\prod_{2<p\le t}F(p),\quad R_t=A_t/B_t.
$$
This is the complete Euler cutoff for $G=L(2,\chi_{-4})$. Set
$$
 S_t=2R_{2t}-R_t,\quad U_t=A_{2t}/A_t,\quad V_t=B_{2t}/B_t,\quad
 C_t=U_t/V_t=u_t/v_t\quad ((u_t,v_t)=1),\quad W_t=2U_t-V_t .
$$
As $C_t\to1$, $W_t>0$ for all sufficiently large $t$; $S_t\to G>0$. Finite exceptional signs do not affect the limits.

**Theorem.** For the actual Catalan signs, unconditionally,
$$
 \frac{11}{4}\ \le\ \liminf_{t\to\infty}\frac{\log\operatorname{den}S_t}{t}
 \ \le\ \limsup_{t\to\infty}\frac{\log\operatorname{den}S_t}{t}=4.
$$
More precisely, for each fixed $\varepsilon>0$ the exceptions to
$|\log\operatorname{den}S_t/t-4|\le\varepsilon$ in $[X,2X]$ have Lebesgue measure $o(X)$, include $o(X)$ integers, and include $o(X/\log X)$ primes. These are three different sampling conventions. More strongly, only $O_\varepsilon(1)$ distinct cutoff states in each such band are exceptional: among all event points $t=p$ or $p/2$ (odd primes $p$), only $O_\varepsilon(\log X)$ up to $X$ are exceptional. The uniform limit $4$ is **not** proved.

## 1. Reduction to the only significant gcd

We need two results from [the pinned predecessor, Theorem 1 and Lemma 2](https://github.com/alephnan/CatalanTranscendence/blob/19caea4e8e3fa0e0250cb7fb152ac29e5b92df9c/approaches/periods/work/PER-proposal-alephnan-20261124-euler-exact-height/proof.md): $\log\gcd(A_T,B_T)=o(T)$, and the primes $q\le T$ dividing some $p^2\pm1$ at a prime $p\le T$ form an exceptional set $E(T)$ of size $o(\pi(T))$. The latter statement holds for the two signs simultaneously. Their inputs are unconditional; no information on zeros of $L(s,\chi_{-4})$ is assumed.

Set $d_t=\gcd(B_t,|W_t|)$, $g_t=\gcd(U_t,V_t)$, and let $e_t$ be the odd part of $\gcd(B_t,|2u_t-v_t|)$. Then
$$
 \log\operatorname{den}S_t=4t-\log d_t+o(t)=4t-\log e_t+o(t). \tag{1}
$$
Indeed, the unreduced fraction is $A_t W_t/(B_t V_t)$. For its gcd $D_t$ one has
$$
 d_t\mid D_t,\qquad D_t/d_t\le \gcd(A_t,B_{2t})\,\gcd(2U_t,V_t)
 \le 2\gcd(A_{2t},B_{2t})^2 .
$$
This follows prime by prime, first separating the numerator factor $A_t$, then the denominator factor $V_t$. Also $\log B_{2t}=2\vartheta(2t)+O(1)=4t+o(t)$ since $\sum_{p>2}|\log(1-\chi_{-4}(p)/p^2)|<\infty$. Finally $g_t\mid\gcd(A_{2t},B_{2t})$ and $W_t=g_t(2u_t-v_t)$. The odd part changes the log by only $\log 2$ for all large $t$: $U_t,u_t,g_t$ are odd and $4\mid V_t,v_t$ once the block contains two odd primes. In particular $e_t\mid d_t\mid 2g_t e_t$ for large $t$. All errors in (1) are uniformly $o(X)$ for $X\le t\le2X$; alternatively use the bound at $T=4X$ and the uniform dyadic form of the ordinary prime number theorem.

## 2. The all-cutoff lower bound

Fix $A\ge 6$. Choose $B$ large enough for the prime-counting form of Bombieri–Vinogradov and put $y=\sqrt t/(8\log^B t)$. Both cutoff endpoints $z=t,2t$ allow every modulus $4q$ for $q\le y$ once $t$ is large. With $E_z(q)=\max_{(a,4q)=1}|\pi(z;4q,a)-\pi(z)/\varphi(4q)|$, [Bombieri–Vinogradov in Pascadi, (1.1)](https://www.cambridge.org/core/journals/compositio-mathematica/article/smooth-numbers-in-arithmetic-progressions-to-large-moduli/D8E4EE07BDAA6D41CCD8C5455D81CD7A) gives
$$
 \sum_{2<q\le y,\ q\ {\rm prime}}(E_t(q)+E_{2t}(q))\ll_A t/\log^A t .
$$
If some prime $r\in(t,2t]$ is $1\bmod 4q$, then $q\mid F(r)$, so $q\mid V_t$. For every odd $q\le t$, $q\nmid U_t$; hence such a $q$ is absent from $d_t$ **at every exponent**. If $q\le y$ has no such witness, the subtraction of the two progression counts implies
$$
 E_t(q)+E_{2t}(q)\ \ge\ (\pi(2t)-\pi(t))/\varphi(4q).
$$
Since $\pi(2t)-\pi(t)\sim t/\log t$, the sum of $\log q/\varphi(4q)$ over these missed primes is $O_A(\log^{2-A}t)$.

Write $N_t(q)=\#\{2<p\le t:q\mid F(p)\}$. Exactly $\rho(q)=2+2\mathbf1_{q\equiv1\bmod4}$ reduced classes modulo $4q$ qualify: combine $p=1\bmod4$ with roots of $+1$ and $p=3\bmod4$ with roots of $-1$ modulo $q$. In particular $N_t(q)=\pi(t)\rho(q)/\varphi(4q)+O(4E_t(q))$. The fixed-modulus prime number theorem and partial summation give
$$
 \sum_{2<q\le y}\frac{\rho(q)\log q}{\varphi(4q)}
   =(3/2+o(1))\log y
$$
over primes: the weights per class $1,3\bmod4$ are respectively $2/(q-1)$ and $1/(q-1)$. Thus the non-missed primes protect at least
$$
 \sum_{\substack{2<q\le y\\q\ {\rm non\text{-}missed}}} N_t(q)\log q
 =\tfrac34t+o(t)
$$
of the logarithm of $B_t$. Here the cost of the missed main terms and aggregate progression errors is $O_A(t/\log^{A-1}t)$. This is **one power per earlier factor**, with no assumption that different factors have different prime divisors. Since $\log B_t=2t+o(t)$, $\log d_t\le5t/4+o(t)$. Equation (1) proves the lower bound.

## 3. Why full height holds in density

The key is to compare different cutoffs for the **same** coefficient 2. The mass of the individual raw block gcds has already been removed in (1).

**Pair lemma.** Suppose $X\le t<s\le2X$ and $C_t\ne C_s$. If $a/b=C_s/C_t$ in lowest terms with $a,b>0$, then
$$
 \gcd(e_t,e_s)\mid |a-b|,\qquad
 \log\gcd(e_t,e_s)\le 6(s-t)+o(X). \tag{2}
$$
The error in the inequality is uniform in $s,t$ on this band. For any odd prime power $q^j\mid\gcd(e_t,e_s)$, the numerator and denominator of each of $C_t,C_s$ are units modulo $q^j$ (a common divisor with $2u_t-v_t$ would contradict lowest terms). Both rational numbers therefore equal $2^{-1}\bmod q^j$. Their ratio is $1$, giving the divisibility. The prime 2 was removed deliberately. To bound $a,b$, compute the ratio before reduction as
$$
 \frac{(A_{2s}/A_{2t})(B_s/B_t)}
      {(B_{2s}/B_{2t})(A_s/A_t)} .
$$
The log of either integer is $2(\vartheta(2s)-\vartheta(2t)+\vartheta(s)-\vartheta(t))+O(1)$, as in §1. Since $\vartheta(z)=z+o(X)$ uniformly for $z\in[X,4X]$, this is $6(s-t)+o(X)$. Nonzero $|a-b|\le\max(a,b)$.

**Packing lemma.** For fixed $\eta>0$, the cutoffs with $e_t>\exp(\eta X)$ in $[X,2X]$ have only $O_\eta(1)$ distinct values of $C_t$. To see this choose a fixed $m\ge2$ with $m\eta>5$ and put $h=1/(6m^2)$. Divide $[X,2X]$ into at most $\lceil1/h\rceil+1$ intervals of width at most $hX$. If one interval contained $m$ exceptional cutoffs with different ratios, all the $e_i$ would divide the same integer $B_{2X}$. For divisors $e_i$ of an integer $B$,
$$
 \prod_{i=1}^m e_i\le B\prod_{i<j}\gcd(e_i,e_j).
$$
At each prime the largest exponent fits inside $B$; each of the other exponents is covered by pairing its divisor with one attaining the maximum. Taking logs and using (2) would give
$$
 m\eta X < \bigl(4+6h\tbinom m2+o(1)\bigr)X <5X
$$
for large $X$, a contradiction. This argument does **not** bound the number of occurrences of a repeated ratio.

**An injectivity lemma removes all repeated nonconsecutive states.** Distinct finite subsets of odd primes give distinct rational Euler products $\prod_{p\in P} p^2/F(p)$. After cancelling the intersection of two unequal sets, let $r$ be their largest remaining prime, say $r\in P$. No odd prime $r\ge p$ divides $p^2-1$ for odd $p\le r$: all odd prime divisors of $p\pm1$ are smaller than $p$. Nor does $r$ divide its own factor $r^2+1$. Among odd primes $p<r$, at most one can satisfy $p^2=-1\bmod r$, because the two different roots in $[1,r-1]$ sum to the odd integer $r$ and have opposite parity. Such a $p$ has $p^2+1<r^2$, so contributes at most one power. The product on the $r$ side thus has $r$-adic valuation at least $2-1=1$; on the other side it has valuation at most zero. This proves injectivity, including an empty set on one side. The argument does not assert multiplicative independence for arbitrary integer exponents.

On $[X,2X]$ take any $t<s$. Exactly the primes in $(t,s]$ leave and those in $(2t,2s]$ enter the block $(t,2t]$. These two switching intervals are disjoint because $s\le2t$. Thus $C_t=C_s$ **if and only if** no prime event occurred between them. Each state occupies a single interval. Events are $p/2$ (admission) and $p$ (removal) for odd primes $p$; the inclusive upper and exclusive lower cutoff place each event in its new interval. Consequently the packing lemma gives $O_\eta(1)$ exceptional states, hence $O_\eta(1)$ exceptional events, in one dyadic band. Initial/end cells can alter the count by at most a constant. The largest cell has length $o(X)$: for fixed $K$, PNT gives primes in each of the $K$ equal subintervals of $[X,2X]$ for large $X$, so the largest gap between events is at most $2X/K$. Take $K\to\infty$ after $X$.

The exceptional cells therefore have total length and total integer count $o(X)$. By (1) the denominator's $\varepsilon$-exceptions are included among these cells on taking, for example, $\eta=\varepsilon/2$. Prime cutoffs themselves are events, so at most $O_\varepsilon(1)$ are exceptions in each band; summing dyadically gives $O_\varepsilon(\log X)$ exceptional prime and half-prime event points up to $X$. In particular the limsup is 4 among prime cutoffs alone. The dyadic length and integer estimates also yield the usual density statements up to $X$. No part of the packing argument rules out one exceptional state in infinitely many bands.

## 4. A pointwise target stronger than merely discarding fixed primes

Let $y$ be as in §2, and use $v_q(|W_t|)$ for large $t$. Define the nonnegative quantities
$$
 M_t=\sum_{\substack{y<q\le t,\ q\ {\rm prime}\\q\nmid V_t}}
       \min\{N_t(q),v_q(|W_t|)\}\log q,
 \qquad
 L_t=\sum_{\substack{2<p\le t,\ p\equiv3\bmod4\\
     q=P^+(p^2+1)>2t,\ q\mid W_t}}\log q .
$$
Here $p$ in the second sum is prime and $P^+$ denotes largest prime factor. Then
$$
 \log d_t=M_t+L_t+o(t),\qquad
 \log\operatorname{den}S_t=4t-M_t-L_t+o(t). \tag{3}
$$
This is a localization of the exact gcd in (1), not a pointwise estimate of the two sums. The exact exponents in $d_t$ are $\min(v_q(B_t),v_q(|W_t|))$.

- Up to $y$, non-missed odd primes give zero and the missed first-power mass is $O_A(t/\log^{A-1}t)$ by §2. Replacing $v_q(B_t)$ by $N_t(q)$ at *all* odd primes costs $O(t/\log t)$ in log, by the [prime-power lemma](prime-powers.md). The single dyadic exponent costs $\log 2$. If $q\le t$ and $q\mid V_t$, then $q\nmid W_t$.
- For $t<q\le2t$, a contributing $q$ divides $p^2+1$ at an earlier prime $p\equiv3\bmod4$: the odd divisors of $p-1$ or $p+1$ are less than $p$. In the range $2<p<q$ the two opposite roots cannot both be odd (they sum to the odd integer $q$). Also $q^2>p^2+1$. Thus $v_q(B_t)\le1$. This set of $q$ lies in $E(2t)$ and has total log $o(t)$. More generally the whole band $[ct,2t]$ has raw log mass $o(t)$ for every fixed $0<c<1$, since each $q$ there has $O_c(1)$ possible inputs per root and bounded exponents.
- For $q>2t$ the same argument gives a unique earlier $p$, with $q$ necessarily $P^+(p^2+1)$ and exponent one. Conversely, each earlier $p$ has at most one such $q$, since $(2t)^2>p^2+1$. Such $q$ cannot divide $U_t$ **or** $V_t$: the two odd inputs $p$ and an alleged later $r\le2t<q$ cannot be equal or opposite roots of $-1$, and the split factors $r\pm1$ have no odd prime divisor exceeding $r$. The remaining test is exactly $2U_t\equiv V_t\pmod q$; there is no later denominator witness to appeal to.

Thus the all-cutoff limit is equivalent to $M_t=o(t)$ and $\#\{p\text{ counted in }L_t\}=o(t/\log t)$: each weight in $L_t$ lies between $\log(2t)$ and $\log(t^2+1)$. Density one supplies these estimates outside a sparse set, not along every sequence. Keeping $N_t(q)$ rather than replacing it by 1 in $M_t$ is essential: different earlier factors may contain $q$. None of these height statements proves an approximation-error estimate or excludes any algebraic degree of $G$.
