# Where a signed Taylor block has a nonzero lowest term

Let $G=\beta(2)=L(2,\chi_{-4})$ and use Litsey v7's integer polynomial
$Q_p=(53p)!D_p\Delta_p$ of degree $m=53p$ at all sufficiently large rational prime indices. Here $n=58p$ and $D_p$ is the particular clearing in the proof of Proposition 3.4. Put $P_p=\pm Q_p/C_p$ with $C_p$ its positive coefficient content and choose positive leading sign.

We use the index-prime factorization of the preceding pencil submission. Set $F_p(Y)=p^{2n}\Delta_p(Y/p^2)$. This is integral at $p$. Its reduction, up to a nonzero scalar, is
$$
 f(Y)=C(Y)B(Y)^{(p-1)/2}D(Y)^{(p-1)/2}.
$$
Here $C,B,D$ are the reductions of the three degree-53 base determinant polynomials, after the same substitution $Y\mapsto(-1)^{(p-1)/2}Y$. They have nonzero constant and leading terms. They are squarefree and pairwise coprime over $\overline{\mathbb F}_p$ for **every sufficiently large prime**. Indeed the three rational polynomials are pairwise nonproportional and irreducible in characteristic zero, so their discriminants and pairwise resultants are nonzero. Exclude the finitely many primes in those invariants, denominators or endpoint coefficients, and $p\le312$. No simultaneous irreducibility of their reductions is required. [Pinned factorization and characteristic-zero separability, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/e186affaca4462be83d31efeb6f12c6568803697/approaches/determinants/work/DET-proposal-alephnan-20261124-pencil-roots/proof.md) · [Litsey v7, (2.3), (2.4), (3.5) and Proposition 3.6](https://hexagonmath.org/pdf/2610.00187v7)

**Support theorem.** Put $S_p=\{j:[Y^j]f\ne0\}$. It contains $0,m$, and consecutive elements differ by at most **159**. In particular $|S_p|\ge1+\lceil m/159\rceil$.

In fact let $f$ be a polynomial over a field of characteristic $p$ with nonzero constant coefficient. Suppose every multiplicity of a root over the algebraic closure is between 1 and $p-1$, and put $d=\deg\operatorname{rad}(f)$ for the number of distinct roots there. Write $A=\operatorname{rad}(f)$, monic over the algebraic closure, and $E=A f'/f$. Logarithmic differentiation shows that $E$ is a polynomial of degree at most $d-1$ and $Af'=Ef$.

For two consecutive support indices $u<v$, truncate $f$ through $u$ to obtain $T$. The polynomial $AT'-ET$ has degree at most $u+d-1$. Subtracting the same identity for $f$ shows that it vanishes to order at least $v-1$ at the origin. If $v-u>d$, then $AT'=ET$. At each root $z$ of $f$ of multiplicity $e_z$, compare the residues of $T'/T$ and $f'/f$ at $z$. The multiplicity of $T$ at $z$ is congruent to $e_z$ modulo $p$, hence at least $e_z$. This also rules out $T(z)\ne0$, since $e_z\not\equiv0$. Thus $f\mid T$, contradicting $0\le\deg T<\deg f$ and $T(0)\ne0$. Applying the lemma gives $d=3\cdot53$. The multiplicity condition matters: $1+Y^p$ has radical degree one and support gap $p$.

**Valuations of shifted blocks.** Let $K$ be a fixed number field and fix distinct $x,t\in K$. For all sufficiently large $p$, both are integral at every place $v\mid p$ and $y=x-t$ is a unit at all such places. Normalize $v(p)=1$. For $j\in S_p$ and $j\le l\le m$, one has the exact equality
$$
 v\left(\sum_{i=j}^{l}[Z^i]P_p(t+Z)\,y^i\right)=2j.                 \tag{1}
$$
To verify it, recall that $P_p(X)$ is a $p$-adic unit times $F_p(p^2X)$, since the latter has integral coefficients and unit constant term. After writing $P_p(t+Z)$ as a polynomial in $p^2Z$, its reduction is a unit multiple of $f$: translating the argument of $F_p$ by $p^2t$ preserves its reduction. Thus the $i$th Taylor coefficient has valuation at least $2i$, with equality precisely for $i\in S_p$. The $j$th term of the sum uniquely attains its minimum valuation. For $Q_p$, add $v(C_p)$ to the right of (1).

For each target depth $0\le k\le m$, there is a depth $k'\in[\max(0,k-158),k]$ with $m-k'\in S_p$, by taking the least support element at least $m-k$. In particular (1) certifies a nonzero **signed sum**, at a depth within 158 of any requested depth. It also certifies the individual upper orders at these indices. The resulting Taylor coefficients concern Litsey's actual polynomial; its possible roots are distinct from the small analytic value $Q_p(G)$. The application to its hypothetical quadratic conjugate is in [the block size estimate](size.md).
