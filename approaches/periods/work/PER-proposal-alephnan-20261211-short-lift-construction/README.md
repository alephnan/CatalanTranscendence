# Short Catalan lifts with shifted powers in their first coefficient rows

**Proved here, obstructed.** For Taylor lifts at $G=L(2,\chi_{-4})$, putting the first $2D+1$ centered rows on a common arithmetic progression of $D+1$ shifted powers forces a positive degree or height cost on the contact scale. The all-degrees criterion still needs an arithmetic construction.

Let $y=u-1$, $f(u)=\sum_{k\ge0}(-u/(2-u))^k/(2k+1)^2$, $P=\sum y^iP_i(X)\in\mathbb Z[y,X]$ of bidegree at most $(n,m)$, $m\le n$, with centered height $H$ and $P_0\ne0$. Assume $P(u-1,f(u))=O(u^M)$, $M=o(n)$, and $R=M^2/n\to\infty$. Fix $D\ge1$. If $P_0,\ldots,P_{2D}$ use only powers $(X-b)^{a+qj}$, $0\le j\le D$, then

$$
 R\le C_D(1+d_*+\log H),\qquad d_*=\max_{i\le 2D,\,P_i\ne0}\deg P_i .
$$

The shift $b\in\mathbb Z$, offset $a\ge0$, and step $q\ge1$ may vary with the index. All later rows may be dense. In the unshifted two-power case $a+q=o(R)$ gives $\liminf(\log H)/R\ge 1/53{,}760$. The argument recovers two logarithmic derivatives of the Catalan germ, even at a repeated root, and applies a published measure for $\pi$. [Proof and exact scope](proof.md)

**Open.** For each fixed alleged minimal polynomial $A$, produce an integral lift at unbounded indices with $A\nmid P_0$ and $m+\log H=o(R)$. Its integer resultant would exclude $A$. The obstruction permits progressions whose length grows with the index. [Alternatives and dependency checks](assessment.md)

**Finite certificate.** The standard-library replay exercises a true contact-three form, repeated-root extractions, integer translations, and the distinction between a lattice point and an attainable output. [Exact output](output.txt)

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261211-short-lift-construction/replay.py --check
~~~

**Record.** PER-proposal-alephnan-20261211-short-lift-construction, canonical base 569e5fa33e1a4afba0a98fa384bffe916f0a7030. Rafael Guevara directed one Codex writer and seven read-only agents. The result is local and proposed for archival review. All mathematical checks by the team are same-family advisory. [Credit, source status and verification](assessment.md)
