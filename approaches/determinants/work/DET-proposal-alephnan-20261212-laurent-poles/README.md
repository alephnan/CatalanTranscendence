# DET-20261212.laurent-poles · One prime reduction for two Catalan determinants

**Proved here, M1 and M2, author manuscript.** For Catalan’s constant $G=L(2,\chi_{-4})$, the [two applications](proof.md) give $\mu(G)<92.138$ and a uniform linear independence measure for $1,\pi^2,G$.

For every $\omega>2596768697/10981803$ and all sufficiently large $H=\max(|a|,|b|,|c|)$ with $a,b,c\in\mathbb Z$,
$$
                    |a+b\pi^2+cG|>H^{-\omega}.
$$
In particular $\mu(G-c\pi^2)<237.462$ for each rational $c$. The thresholds are ineffective. Both proofs await independent review. Neither excludes a quadratic $G$.

**What changed.** [#184](https://github.com/alephnan/CatalanTranscendence/pull/184) and [#185](https://github.com/alephnan/CatalanTranscendence/pull/185) proposed bounds below $131.033$ and $487.833$ respectively. When the pole order exceeds $(p-1)/2$, a denominator survives in the residue classes of exponents. The [Laurent reduction](laurent.md) retains that denominator in the moment at the smaller indices and recovers both contact coefficients. This makes higher pole orders usable in the [single](m1/proof.md) and [uniform](m2/proof.md) designs. All needed proofs are included.

**Checks.** From this directory, use Python 3.10+ and the standard library, with assertions enabled. We ran these commands with Python 3.14.7. All ten transcripts matched.

```bash
set -e -o pipefail
(
  cd m1
  python3 -B replay.py | diff -u output.txt -
  python3 -B checks.py | diff -u digits.txt -
  python3 -B residual.py | diff -u residual.txt -
  python3 -B matrix_check.py | diff -u matrix.txt -
  python3 -B finite.py | diff -u finite.txt -
)
(
  cd m2
  python3 -B replay.py | diff -u output.txt -
  python3 -B digits_check.py | diff -u digits.txt -
  python3 -B matrix_check.py | diff -u matrix.txt -
  python3 -B finite.py | diff -u finite.txt -
  python3 -B uniform_check.py | diff -u uniform.txt -
)
```

**Challenge.** Check (L1) at a multiple of $p$, the restored endpoint orders, the trial estimates including the [volume proof](energy.md), and the [uniform extension](m2/uniform.md) through slope zero. The three smaller uniform controls have negative finite margins. The asymptotic conclusion depends on the proof.

**Handoff.** Rafael Guevara’s assignment, OpenAI Codex author team. See [scope, pinned predecessors and credit](scope.md). Request scoped incorporation of the [claims](knowledge.json) after review.
