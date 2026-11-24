# Odd-prime bands and the simultaneous height threshold

Take $s=1-w,\ A=(1-s)F(2s-s^2),\ R=B/A$ from the [ODE](real.md).
Write $a_n=[s^n]A,\ b_n=[s^n]B$ and $r_n=-2b_n/a_n$.
For every odd prime $p$ and every $0\le j<p$, we have
$$
 p^2 b_{p+j}\in\mathbb Z_{(p)},\qquad
 p^2 b_{p+j}\equiv-\frac{\chi_{-4}(p)}8\,a_j\pmod p .                 \tag{1}
$$
Here $\chi_{-4}(p)=(-1)^{(p-1)/2}$. In particular $v_p(b_p)=-2$.

## Proof of the prime-band formula

Apply the Wronskian calculation to $B,A$, in that order, instead
of $B,C$. The Wronskian with the same factor $(1-w^2)/w$ has
derivative $-A/(4w)$ in $w$ and value zero at $w=1$. Consequently
$$
 R'(s)=-\frac{1-s}{4s(2-s) A(s)^2}
                   \int_0^s F(2u-u^2)\,du.                            \tag{2}
$$
All power series outside the integral, after moving $s^{-1}$ out,
are integral at every odd prime. Both $A$ and its inverse are
integral there and $A(0)=1$. The first integration introduces at
most one $p$ in denominators through degree $2p-1$. The second
integration can introduce an additional $p$ only at degree $p$
in that range. Precisely there, the only twice-divided term is
$-[u^{p-1}]F(2u-u^2)/(8p^2)$.
In that coefficient of $F$, the indices $(p-1)/2<j\le p-1$
have $p\mid\binom{2j}j$, and those below $(p-1)/2$ have
insufficient degree. The sole surviving term modulo $p$ is
$$
 (-1)^{(p-1)/2}\binom{p-1}{(p-1)/2}^2/16^{(p-1)/2}
 \equiv\chi_{-4}(p)\pmod p .
$$
Multiplying the resulting truncated congruence for $p^2 R$
by $A$ proves (1).

The same two integrations show globally that the odd part of
${\rm lcm}(1,\ldots,n)^2$ clears all odd denominators of $b_n$.
Indeed each coefficient used by the first integration has index at most
$n$, and the second division also uses an index at most $n$. The
intermediate multiplication uses series integral at odd primes.

## What survives primitive reduction

For $n=p+j,\ 0\le j<p$ such that $a_j\not\equiv0\pmod p$,
(1) implies $p^2\mid\operatorname{den}(r_n)$ since $a_n$
is $p$-integral. Under the degree-$d$ hypothesis of the
[norm calculation](dyadic.md), exclude the finitely many primes where
$G$ fails to be integral at some place. For each remaining $p$
in this case, every factor $b_n+\alpha a_n/2$ has $p$-adic
valuation exactly $-2$, normalized by $v_p(p)=1$.
Thus $v_p(N_n)=-2d$, also when the field is ramified.

For every $n\to\infty$ at least one $i\in\{0,1,2\}$ satisfies
$$
 \log\operatorname{den}_{\rm odd}(r_{n+i})\ge (1/3-o(1))n ;
$$
under the algebraicity hypothesis the corresponding maximum for
the $N_{n+i}$ is at least $(d/3-o(1))n$. To see this, the
homogeneous $s$-recurrence for $A$ is
$$
 2(m+1)^2 a_{m+1}=(5m^2-m-1)a_m
 -(m-1)(4m-5)a_{m-1}+(m-2)^2a_{m-2},                                \tag{3}
$$
with missing entries zero. On $0\le j<p$ the residues $a_j\bmod p$
cannot have three successive zeros. A triple starting at $j\ge2$
can be propagated backwards using (3) at $m=j+1$, since the
coefficient $(j-1)^2$ is invertible. A triple at 0 or 1 already
contradicts $a_0=1$ or $a_1=-1/2$. Apply this to the three offsets
$n-p,n+1-p,n+2-p$ for each prime $(n+2)/2<p\le n$.
The sum of log denominators across the triple counts at least twice
the sum of the $\log p$ in this band (respectively $2d$ times).
The prime number theorem gives that sum as $n/2+o(n)$.
This proves a maximum over the triple, leaving individual exceptions
possible.

At the prime cutoffs $n=p$ no exception occurs. In the borderline
case $d=2,\ M(\eta)=0$, this forces $p^4$ into the odd denominator.
The rate found for $T_p$ gives
$p^4 T_p\asymp_M p\,2^{-v_2((p+1)/2)}\gg_M 1$.
Thus a contradiction based solely on discarding the odd numerator and
bounding the odd denominator times $T_p$ by a quantity tending to
zero cannot be obtained along these prime cutoffs.

## Distinct algebraic targets and the height needed

Let $U_n/V_n=r_n$ be reduced with $V_n>0$, and $H_n=\max(|U_n|,V_n)$.
For all large $n$, $v_2(V_n)=1$: the first term in the series
for $\eta$ has valuation $-1$, all later terms have larger
valuation, and $r_n\to\eta$ in $\mathbb Q_2$.
Over the reals $0<G<1$, so $H_n=V_n$ eventually.

If $G$ and $\eta$ were both algebraic, as local numbers over
$\mathbb Q$, infinitely many indices satisfying
$H_n\le 2^{(3-\epsilon)n}$ for some fixed $\epsilon>0$ would
contradict the two-place subspace theorem. Indeed take the independent
forms $X-GY,Y$ at infinity and $X-\eta Y,Y$ at 2. At the primitive
integer point $(U_n,V_n)$ the product of their absolute values is
$$
 H_n^2 |V_n|_2^2 |r_n-G|_\infty |r_n-\eta|_2
 =H_n^2\,2^{-6n+O(\log(n+1))}.
$$
This is at most $H_n^{-\delta}$ for some $\delta>0$ under the
displayed strict exponent improvement. Heights tend to infinity:
the approximants converge to $G$, and differ from it eventually
by the proved nonzero asymptotic. Finitely many rational lines
therefore cannot contain those primitive points. The theorem permits
different local algebraic coefficients. Its consequence here would
be that at least one of $G,\eta$ is transcendental, and would
imply transcendence of $G$ only given algebraicity of $\eta$ or
another argument. [Schlickewei's theorem, statement in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

The elementary clearing bound instead gives
$\log H_n\le(3\log2+2+o(1))n$.
Indeed $v_2(a_n)=-3n+2S(n)$, and
$v_2(b_n)=v_2(a_n)-2$ eventually, since $r_n\to\eta$.
Together with the odd clearing bound above, $2^{3n+2}$ times the
odd part of ${\rm lcm}(1,\ldots,n)^2$ clears $a_n,b_n$. Their
ordinary absolute values are bounded for large $n$. Applying the
prime number theorem gives the claimed primitive-height **upper**
bound, which does not imply the required improvement. The exact
primitive height on all subsequences and the algebraic status of
each local target remain unresolved by this construction.

## Gap principle for the reduced heights

There is an absolute constant $C$ such that, for all sufficiently
large $m>n$,
$$
 \log_2(H_nH_m)\ \ge\ 6n-C\log(n+1).                                  \tag{4}
$$
The real error is eventually positive and its consecutive ratio tends
to $1/2$, so the approximants are eventually strictly increasing and
$0<r_m-r_n\ll n2^{-n}$. At 2, the exact valuations give
$v_2(r_j-\eta)\ge5j-C_0\log(j+1)$, uniformly for large $j$.
The right side increases eventually. Thus $v_2(r_m-r_n)\ge
5n-C_0\log(n+1)$ uniformly in $m>n$. The nonzero integer
$U_mV_n-U_nV_m$ has at least this valuation, since $V_m,V_n$
are integers. Its ordinary size equals $V_n V_m(r_m-r_n)$.
The resulting two bounds prove (4).

In particular **every sufficiently large cutoff has exponential reduced
height**:
$$
 \liminf_{n\to\infty} \frac{\log H_n}{n}\ge 3\log2-2>0 .
$$
This follows by taking $m=n+1$ in (4) and applying the preceding upper
bound at $m$. In every pair of adjacent indices at least one has height
at least $2^{3n-O(\log n)}$. More strongly, for any fixed $0<\epsilon<3$,
two indices $n<m$ with $H_j\le2^{(3-\epsilon)j}$ at both indices satisfy
$$
 \frac mn \ \ge\
 \frac{3+\epsilon}{3-\epsilon}-O_\epsilon\!\left(\frac{\log(n+1)}n\right).
$$
There are at most $O_\epsilon(\log X)$ such cutoffs through $X$, by
eventual geometric separation. This leaves open whether that exceptional
set is infinite, as the subspace-theorem argument would need. The
calculation uses neither algebraicity nor any relation between the targets.
