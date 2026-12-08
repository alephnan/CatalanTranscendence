# ENC-0001 review and the conductor-four holonomy test

**Obstructed for M2.** For the rank-two reflected Legendre construction attached to real $G=L(2,\chi_{-4})$, the required logarithmic derivative exceeds the largest possible value by at least $0.716811214$ in the specified conic coordinate. M2 and the transcendence of $G$ remain open.

**Rate check.** For $1,K$, the least ordinary CDT denominator cost is $\tau=3/2$. Every admissible holomorphic disk map satisfies $|\varphi'(0)|\le\pi F(1/2)^2/2<2.188439615227$. The opposite signs at the two cusps and the surviving double prime poles in each parity explain the shortfall. The aligned residues at $p+1,p+2$ have determinant $16\chi_{-4}(p)$ modulo every odd prime. [Branch, arithmetic and inequality](bridge.md)

**Review first.** The strict ENC-0001 bounds hold for all nonnegative integer shifts and truncations. Thirty independent exact containments include empty sums and the printed 22-place enclosure. The coordinator and two other Codex readers used separate derivations. All are same-family advisory readers. [Review receipt](ENC-0001-review.md)

**Reference.** ArXiv v2's printed slit order admits an extra preimage of $-1/72$. Calegari's 220-page author manuscript changes the order. For that contour we certify admissibility and reproduce a rank upper bound below $13.877263<14$, using CDT's functional rank and denominator inputs. [Conductor-three reference and certificates](reference.md)

**Evidence.** The prime residues and derivative ceiling are **proved here** for the stated pair. The enclosure samples and contour bounds are **finite certificates**. Regularity at the second real cusp is **conditional** on the mixed relation.

**Record.** Rafael Guevara directed this 2026-12-08 assignment. The provisional ID is `PER-proposal-alephnan-20261208-holonomy-audit`. Canonical base and reviewed revision are `c649041dd2d6aa77df1a6449609fa6e38ba6243d`. The coordinator was sole writer in an isolated clone. Ten same-family Codex readers contributed across two stages. The platform allowed six simultaneous readers plus the coordinator. Variant and effort were not exposed. All decisions on admission remain with Rafael.

From the root, set `p=approaches/periods/work/PER-proposal-alephnan-20261208-holonomy-audit` in a POSIX shell.

~~~sh
python -B scripts/verify.py
python -B "$p/replay.py"
python -B "$p/contour.py" --grid
python -B "$p/reference_integral.py"
~~~

[Recorded checks, overlap and dependency revisions](checks.txt)
