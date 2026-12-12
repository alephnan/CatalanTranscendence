# PER-20261212.prime-carries · A residue test for the Catalan and pi-square moments

**Proved here, rung none.** For $G=L(2,\chi_{-4})$, linear
independence of $1,G,\pi^2$ over $\mathbb Q$ is equivalent to
[one prescribed congruence](joint.md#2-the-coverage-test)
for unbounded integers $k$ in an explicit box of elliptic moments.

**Statement.** The rational triples $v_j$ encode errors
$aG/2+b$ and $a\pi^2/16+c$. Use integral triples
$(a,b,c)=\sum_{j=0}^N z_jv_j$ with integer
$|z_j|\le65536(j+1)^2$. The test asks for
$(a,b,c)\equiv(0,k,k^2)\bmod k^3$. Full residue coverage also
recovers the ordinary and uniform linear form exponents
[via (22)](joint.md#3-quantitative-transfer).
[Scalar version](residues.md) · [Rate check](proof.md)

**Predecessor and decision.** The unreviewed
[#160, (M1)–(M2)](https://github.com/alephnan/CatalanTranscendence/blob/826738db8eb238961631ff70666bcc15f119d042/approaches/periods/work/PER-proposal-alephnan-20261212-cubic-transfer/moments.md)
provided the underlying moments. Its projected estimates left
strict nonvanishing open. We derive the rational data directly,
prove the [exact denominator jumps](arithmetic.md), and give a
[filter](analytic.md) with two real decay estimates. Each joint
jump costs one digit modulo $p^2$ at $p^e$ and $2p^e$ for
odd $p$. The [box bound](uniform.md) lets a researcher use
these congruences directly and bypass projected sign selection.

**Challenge and evidence.** Positive corrections alone give
bounded values. The new obligation is to construct the
unbounded residue witnesses from arithmetic. M2 and the
degree of $G$ remain open. The [finite certificate](controls.md)
tests 2,056 scalar prefixes, 99 joint jumps and coverage at
three sizes. The degree-256 calculation verifies (20) at
$k=2^{70}$ using real enclosures. This supplies no asymptotic
witness. Python 3.14.7, standard library, in this directory

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B replay.py --details
~~~

**Handoff.** Rafael Guevara assigned this [scope](scope.md).
OpenAI Codex GPT-6, effort not exposed, wrote and self-checked
the manuscript on base
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`. The project
verifier and pin checks passed with historical objects supplied
locally. Independent review remains open. Request scoped
incorporation of the [indexed claims](knowledge.json).
