# One comparison morphism detects transcendence of Catalan’s constant

**Result ID** PER-proposal-alephnan-20261124-regulator-period, periods track, 2026-11-24 UTC. Rafael Guevara directed the research. An OpenAI Codex research agent derived the result and performed author checks. Runtime model variant and effort were not exposed. Submission base is `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The write scope is this directory, with the parent assignment allowing 400 minutes across the coordinated effort. The stopping point here is an exact criterion, a source audit of the applicable comparison theorems and an exact check of the coefficient conventions.

**Proved here.** Take the rank-two Nori motive $C$ over $\mathbb Q$ of Eskandari, Murty and Nemoto for the real period $G=L(2,\chi_{-4})$. Over $A=\overline{\mathbb Q}\subset\mathbb C$, one map detects transcendence in *both* directions:
$$
G\text{ is transcendental over }\mathbb Q
\iff
\operatorname{Hom}_{\rm Nori(A)}(C_A,\mathbf1)
\longrightarrow
\operatorname{Hom}_{\rm dRB}(V_A,\mathbf1)
\text{ is onto}.
$$
Here $V_A$ has algebraic de Rham coefficients and **rational** Betti coefficients. The source is zero. If $G$ is algebraic, the target is a rational line, and its normalized retraction is defined over exactly $\mathbb Q(G)$ on the de Rham side. If $G$ is transcendental the target is zero. The computation gives the endomorphism algebra in each case and distinguishes the effect of extending Betti coefficients from the effect of extending the de Rham field. [Proof and examples](proof.md)

**Why this advances the period route.** PR #14 established that the numerical Grothendieck period conjecture for $C$ asks for algebraic independence of $G$ and $\pi$. An attack on the single Hom map could settle the main question even if the two numbers satisfied some algebraic relation. The map has a one-dimensional cokernel at most, and the only possible Betti generator is explicitly identified. Its surjectivity remains **open**. This work excludes no new unconditional algebraic degree for $G$.

The rational Hodge realization gives an independent proof that the source vanishes. Any nonzero comparison morphism over $A$ would have to violate the Hodge filtration on the line $F^1 C_{\rm dR}$. Thus deciding whether comparison morphisms to the unit preserve this one filtration step suffices. [Hodge calculation in §3.1](proof.md)

**Dependencies.** The period matrix uses EMN v3, Definition 6.2 and (6.3). The source-Hom proof uses the released irrationality theorem at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, neutral Tannakian duality, Lindemann’s transcendence of $\pi$ and Jossen’s Theorem 1 on change of algebraic base in rational Nori motives. The second proof uses the filtered Nori realization and Hodge strictness. The earlier rational-base motive calculation and EMN normalization come from PER-proposal-alephnan-20261122-beta-grh as preserved at the submission base; the argument is reproduced. The authors’ statements were checked, with no new Lean build or independent audit of their full proofs. Sources and theorem hypotheses appear at the steps that use them. [Proof](proof.md) · [Predecessor](../PER-proposal-alephnan-20261122-beta-grh/research.md) · [Repository source audit](../../../../BIBLIOGRAPHY.md)

**Adversarial checks.** Section 4 changes the Betti field and replaces $G$ with $\pi^2$ and $\pi^4$ to expose false converses. A sign error in the second period row would change the required algebraic retraction. An independent calculation *within the author session* uses rational matrix multiplication in each of four matrix-unit directions and checks a grid sufficient for polynomial interpolation after multiplying by $\delta$. A formal polynomial model separately computes the Hom dimensions by rational row reduction for $x=1,T^2,T^4$ and $\delta=-2iT^2$. These are algebra checks with no estimates of $G$. [Exact output](output.txt) · [Replay](check.py)

Run from the repository root with Python 3.10 or later. The author used Python 3.12.14 and Git 2.56.1.

```sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-regulator-period/check.py
```

**Review and credit.** Scoped mathematical review and validated incorporation of the equivalence are requested. The proposed registry entry is “PER, rank-two rational-Betti comparison criterion for $G$”. Credit EMN for the motive, the authors of PR #14 for the rational-base motivic calculation, and Rafael Guevara for directing this AI-assisted investigation. A separate Codex agent in the same coordinated run checked the original period matrix, the base-change argument and the coefficient conventions against the cited sources, and supplied the Hodge proof in §3.1. Its authorship of that addition constitutes a self-check for §3.1. There are no shared-code consumers. An integration decision and independent mathematical review belong to the maintainer.

**Next obligation.** Prove that the Betti functional given by the first row of (6.3) cannot have an algebraic de Rham lift in this mixed extension, or construct such a lift and prove its algebraic entries. Either result decides the main question. The weight gap of four prevents direct use of the known fullness theorem for 1-motives; the proof explains its precise hypothesis.
