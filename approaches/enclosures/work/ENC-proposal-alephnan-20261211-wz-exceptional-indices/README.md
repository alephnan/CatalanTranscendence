# Two qualifying WZ indices must share a row or be more than 9.15 apart in ratio

**Conditional obstruction.** For the two-row Wilf–Zeilberger test for transcendence of real Catalan's constant $G=L(2,\chi_{-4})$, sufficiently large qualifying indices $n<m$ satisfy $m=5n$ or $m>(183/20)n$, assuming the protected prime-square result of archival #100. No algebraic degree is excluded.

## Rate check

Write $q_r$ for the positive reduced denominator of the WZ endpoint at $(r,\lfloor5r/7\rfloor)$ and $Q_n=q_nq_{5n}$. The result holds for **every pair** with $\log Q_j\le15.396j$ at both indices. This includes the explicit test $Q_n\le4{,}844{,}179^n$ and all indices below #106's strict symmetric cutoff $15.3932885026\ldots$. Infinite occurrence of the integer test would exclude every finite algebraic degree, conditional on #106. The enlargement to 15.396 serves the obstruction only. [Criterion and dependencies](inputs.md)

The known individual prime squares force a product rate of $13.0997666\ldots$. Comparing the middle rows $5n,m$ adds a real and dyadic determinant bound and a common prime-square divisor. Ninety rational interval tests give a uniform surplus greater than $0.00652$ on the remaining ratio range. At $m=5n$ the middle determinant is zero. An explicit assignment of growth rates satisfies all these bounds along a powers-of-five chain. Existence of an actual infinite qualifying subsequence remains **open**. [Proof and limits](arithmetic.md) · [Three routes compared](comparison.md)

Run from the repository root with Python 3.10 or later.

~~~sh
pkg=approaches/enclosures/work/ENC-proposal-alephnan-20261211-wz-exceptional-indices
python -B scripts/verify.py
python -B "$pkg/replay.py"
python -B "$pkg/witness.py"
~~~

The finite witnesses include three exact row coincidences, 24 nonzero determinants, and common denominator factors $79^2$ at rows 70 and 126. [Recorded output](verification.txt)

Rafael Guevara directed this local contribution. One Codex writer and eight same-family readers worked from main `569e5fa33e1a4afba0a98fa384bffe916f0a7030`. Their reviews are advisory. The proposed archival entry is the spacing obstruction for the fixed two-denominator question. Maintainer review, a stable ID and admission remain pending. [Scope and review record](inputs.md)
