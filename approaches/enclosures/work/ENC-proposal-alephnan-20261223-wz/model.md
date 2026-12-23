# Which WZ data can a quadratic limit preserve?

Use the [rate check and equations (1)–(5)](proof.md). The point of this obstruction is to distinguish the two fixed ranges from the variable residues. All right sides in (1) and (4) below are evaluated at the **original** coarse values.

## 1. What must be forced

For a reduced endpoint $Y=A/D$, take integers $b=z_0,z_1,\ldots,z_L$ and let $u_i=Dz_{i+1}-Az_i$ for $0\le i<L$. Assume $|b|\le B$ and $|u_i|\le H=\lfloor(D-A)/M\rfloor$. Then $|z_i-bY^i|\le(1-Y^i)/M$ by geometric summation. When $D>2B$ the first signed digit determines at most one chain, since $b\equiv-A^{-1}u_0\bmod D$ and $2H<D$ eventually. This gives no existence statement for a particular parity.

For clarity, a short pair consists of $v^\pm\in\{0,\ldots,H\}^L$ whose keys
$\kappa(v)=-\sum_{i=0}^{L-1}v_iD^iA^{-1-i}\bmod D^L$
are within cyclic distance $B$. Its digits $u=v^+-v^-$ yield an integral chain with starting value a centered difference of keys. Expand $D^Lz_L$ and reduce modulo every $D^j$ to check this, using $(A,D)=1$. Conversely split any signed chain into positive and negative parts. With $2\parallel D$, the digit parities are $z_i\bmod2$. For $Q_k=\prod_{j=1}^k(X^{2^j}-X)$ over $\mathbb F_2$, mixing means the two values of $\sum_i [X^i]Q_k\,v_i\bmod2$ differ, where $\deg Q_k+k\le L$. Every nonzero polynomial of degree at most $k$ divides $Q_k$ since each irreducible of degree $a$ occurs $\lfloor k/a\rfloor$ times by Frobenius orbits. Thus any nonzero binary recurrence of order at most $k$ valid through all its shifts precludes mixing.

## 2. A model preserving both fixed ranges

**Claim.** There are increasing rational endpoints $R'_j$ with quadratic limit $\alpha$, agreeing with any prescribed finite prefix of the diagonal, satisfying the same tail inequalities with $F_j$, the same dyadic valuations of differences, (1) and (4) with original coarse right sides, and the same exceptional-count conclusion for the reduced denominators. All eligible $k\ge2$ fail to mix eventually.

Choose an integer $J\ge2400$ at least as long as the desired prefix. Set

$$
\alpha=R_{2J}+\sqrt2\,c_{J-1}/4,\quad \Delta=\alpha-G,\qquad
Z_j=(6j+1)^2(6j+5)^2,\quad e_j=\lceil\log_3 Z_j\rceil,\quad
g_j=c_j Z_j/3^{e_j}.
$$

Then $\alpha$ is quadratic over $\mathbb Q$ and $0<\Delta<c_{J-1}$ since $F_{2J}<c_{J-1}/4$. Indeed $F_{i+1}/F_i=32(i+1)^3(2i+1)/[9(6i+5)^2(6i+7)^2]<1/160$ and $F_{J-1}=18(6J-1)^2c_{J-1}$. Set $m_j=0$ through $J$ and afterwards choose the nearest integer to $\Delta/(2g_j)$, resolving ties upward. Put
$R'_j=R_j+2m_jg_j$.
This is an existence construction using $\Delta$. For $j>J$,
$|\Delta-2m_jg_j|\le g_j\le c_j$ and $g_j>c_j/3$.

For $j\ge1$ the alternating tail gives the stronger bounds

$$
\frac89+\frac1{162}\le (G-R_j)/F_j\le\frac{17}{18}.
$$

Indeed the third relative term $((2j+3)/(6j+5))^2/9$ lies in $[1/81,1/18]$ and the fourth magnitude is at most half the third. For $1\le j\le J$ we have $c_{J-1}<F_J/162\le F_j/162$ by the ratio above, using $F_J/F_{J-1}\ge 2/729$. After $J$, $c_j<F_j/162$. Thus $8F_j/9\le\alpha-R'_j\le F_j$, also at zero by $R_1=137/150$ and the tail bound there. The ratio $<1/160$ implies strict increase. Each difference retains its dyadic valuation since $\nu_2(g_j)=\nu_2(c_j)$ and both corrections contain the extra factor two.

### Exactly what survives

Under (3) the first range $0\le r\le l$ has $g_N$ integral at $p$ and the second range $m<r\le h_p$ has $\nu_p(g_N)\ge-1$. Indeed at $r=l$ or $r=h_p$, one of $6N+1,6N+5$ is divisible by $p$, supplying two powers in $Z_N$. Away from those boundaries (3) suffices. In particular (1) survives at $N=ap$ since $6a-1<p$ implies $p^2>6ap+5$ for $a>0$ (the zero endpoint is unchanged). Thus the altered left sides of (1) modulo $p^2$ and (4) modulo $p$ still give the original right sides.

The denominator theorem also persists. On the variable ranges (3) bounds the correction by the same upper exponents. The extra power of three costs $O(\log N)$. For close endpoints the quotient $(R'_{N'}-R'_N)/c_N$ is nonzero of size $O(N^2)$ by monotonicity and the tail, and adds at most one more ratio step to the binomial bound in §5 of the proof, together with a power of three of logarithmic cost. Specifically the extra factors $6N'+1,6N'+5$ still fit the product there. The quotient is integral at two by the preserved difference valuation. All other small-prime bounds and the missing-set intersection argument apply unchanged.

Use the same $B,M,N$ and recompute $A,D,H$ from $R'_N$. Take the primitive positive-leading integer multiple of $(X-R_{2J})^2-c_{J-1}^2/8$, denoted by $P$. It annihilates $\alpha$ exactly. For every short chain the absolute value of every shifted pairing with $P$ is at most $\|P\|_1(\delta+(25/2)BF_N)=o(1)$ since $\alpha<23/25$. Hence each is zero eventually. Primitivity gives a nonzero recurrence modulo two even if the leading term disappears. Section 1 now rules out mixing for all eligible $k\ge2$. This is a relation for the changed limit only. No polynomial at $G$ is being tested.

## 3. Where the exact sequence differs

Self-consistency in (1) would require $\sigma R'_a$ on the right. For each fixed $a$, subtract the original congruence and take arbitrarily large primes. The fixed rational $R'_a-R_a$ would have to vanish. Thus the model does **not** preserve this stronger identity.

Even a partial match in the variable range is rigid within this model. Suppose at each sufficiently large $j$ there were five distinct primes $3j<p<4j$ shared by $i=j,j+1$ with $p^2R'_i\equiv p^2R_i\bmod p$ at both. For large $j$, (3) gives $\nu_p(c_i)=-2$ there, while $p\nmid Z_i$ (the factors are odd, strictly between $p$ and $3p$). Hence each such prime divides both $m_j$ and $m_{j+1}$. Their product divides

$$
32(j+1)^3(2j+1)m_{j+1}-9Z_j3^{e_{j+1}-e_j}m_j .
$$

This integer is $O(j^4)$ by taking the difference of $m_i g_i=\Delta/2+O(g_i)$ and using the exact ratio $g_{j+1}/g_j$ and bounded $e_{j+1}-e_j$. It must be zero eventually. Then $m_jg_j$ is constant on a tail. Its dyadic valuation tends to infinity, forcing that constant to be zero, contrary to $\Delta>0$. This rigidity concerns endpoint residues before rounding.

### A bounded perturbation detected by the first-block formula

For a second explicit test take $\alpha_0=R_{1600}+\sqrt2\,c_{799}/4$. Starting with $r_{800}=\alpha_0-G$, choose even $a_j$, $|a_j|\le182$, to keep $r_{j+1}=r_j-a_jc_j$ within $[-c_j,c_j]$. This is possible because $|r_{800}|\le c_{799}$, $c_{j-1}/c_j\le183$ for $j\ge800$ (substitute the recurrence and expand in $j-800$), and the intervals of radius one about the allowed even integers cover $[-183,183]$. Alter $W_j$ to $W_j+a_j$ from $j=800$ onward. The limit is $\alpha_0$, the dyadic orders are unchanged, and the tail slack above applies since $c_{j-1}<F_j/162$ for $j\ge800$. The initial endpoints use $|r_{800}|\le c_{799}$.

For every such $j$, a prime $2j+3<p<4j+6$ exists by Bertrand's postulate. Then $j+1\le m$ and $\nu_p(c_j)=-2$. Any nonzero correction changes $p^2(R_{j+1}-R_j)\bmod p$. The two consecutive endpoints cannot both retain (5). The [exact replay](output.txt) brackets $\sqrt2$ and uses $0<G-R_{1600}\le F_{1600}$ for the first sixteen corrections. At $j=803$, $p=1607$, the exponent of $p$ in the reduced denominator rises from one to two. This second example illustrates what (5) detects. It does not assert preservation of both ranges.

## 4. Remaining obstruction

If $p^2\parallel D$, let $d_p=D/p^2$, $E_i=bA^i-z_iD^i$. The exact identity
$b(p^2Y)^i-E_i/d_p^i=p^{2i}z_i$
cancels every digit below position $2i$. Determining $z_i\bmod p$ still needs the next digit. Even dropping the last $n$ steps changes $bY^i$ uniformly by at most $(25/2)BF_{N-n}=O(n^{-13/2})$ from the rate check. Thus every admissible nearest integer remains the same for large $n$, although the finer error cutoff can change. A successful argument must connect more than the protected residues and sizes to the short **rounded** differences. No inference about unbounded mixing follows from endpoint uniqueness.
