# ENC-0001 review receipt

**Advisory outcome, validated to the stated scope.** For all integers $k,N\ge0$, the repository gives strict rational bounds on the real shifted tail $u_k$, including at $N=0$. This validates an input to certificates. It settles no arithmetic rung for Catalan's constant.

**Record and revision.** Rafael Guevara directed the original work with OpenAI ChatGPT/Codex assistance. On 2026-12-08 the coordinator and two separate Codex readers checked the proof and finite examples. All are from the same model family as the original assistance. Model variant and effort were not exposed. Under the repository's independence rule this is an advisory proof review. The reviewed revision is canonical `c649041dd2d6aa77df1a6449609fa6e38ba6243d`. The starting ledger records the inherited result at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. Between these revisions the only change within the ENC-0001 subsection was heading punctuation. The implementation and its tests were byte-identical. [Track proof](../../../enclosures/README.md) · [Shared routine](../../../../shared/catalan.py) · [Tests](../../../../shared/tests/test_catalan.py) · [Review ledger](../../../../docs/reviews/INDEX.md)

## Proof checked

Write $a=2k+1$ and take $m\ge0$ terms of the finite expansion of $(1+x^2)^{-1}$ in powers of $-x^2$. After integration against $x^{a-1}(-\log x)$, its absolute error is at most $1/(a+2m)^2$. Since the $j$-th monomial contributes $1/(a+2j)^2$,
$$
u_k=\int_0^1\frac{x^{a-1}(-\log x)}{1+x^2}\,dx,\qquad
u_k+u_{k+1}=a^{-2}.
$$
The tail of the original series for $G$, starting at $k$ and retaining its original signs, is $(-1)^k u_k$.

For $n\ge0$, integrate $x^{a-1}(1-x^2)^n$ with and without $-\log x$, denoting the integrals $I_n,J_n$, respectively. Integration by parts gives $J_n=2nJ_{n-1}/(a+2n)$ for $n\ge1$. Treat $a>0$ as real and differentiate the finite binomial expansion for $J_n$. This gives
$$
J_n=\frac{2^n n!}{\prod_{j=0}^n(a+2j)},\qquad
I_n=-J_n'=J_n\sum_{j=0}^n\frac1{a+2j}.
$$
In the implementation, the update for $I_n$ uses the previous $J$ before replacing it. At the end of $N$ iterations the divisor equals $2^{N+1}$ and the accumulated partial sum equals $T_N=\sum_{n<N}2^{-n-1}I_n$.

With $r=(1-x^2)/2$, finite geometric division leaves exactly $r^N/(1+x^2)$ after the first $N$ terms. Since $1/2<(1+x^2)^{-1}<1$ everywhere on $0<x<1$, integration of the positive weight gives
$$
T_N+2^{-N-1}I_N < u_k < T_N+2^{-N}I_N.
$$
The width is $2^{-N-1}I_N\le 2^{-N-1}/a^2$. Equality in this width estimate holds exactly at $N=0$. The empty sum then gives $1/(2a^2)<u_k<1/a^2$. The endpoints of the integration domain do not affect either strict inequality.

## Independent finite control

For $M\ge1$, expand the same kernel about $x^2=1/2$. Set
$$
D_M=\sum_{m=0}^{M-1}\frac{2}{3^{m+1}}
       \sum_{j=0}^m\binom mj\frac{(-2)^j}{(a+2j)^2}.
$$
Its remainder before integration is $((1-2x^2)/3)^M/(1+x^2)$, giving $|u_k-D_M|<1/(a^2 3^M)$. At $M=180$ this second closed interval lies strictly inside all 30 repository intervals for $k=0,1,2,7,55$ and $N=0,1,2,5,32,64$. Each endpoint also agrees exactly with the beta-product formula. The code checks the consistency of twelve adjacent shifts separately. At $k=0,N=64$ the outward-rounded integers at scale $10^{22}$ are `9159655941772190150455` and `9159655941772190150547`. At $M=70$ the independent test gives
$$
9159655941772190150546035149<10^{28}G<9159655941772190150546035150.
$$
The existing decimal unit test checks 19 decimal places. The control here covers all 22 published places and the strict ordering relative to the true value. [Exact replay](replay.py) · [Recorded checks](checks.txt)

**Obligations and integration.** No defect was found within ENC-0001. Scientific promotion still requires a human or an eligible different-family reviewer under the current policy and a maintainer decision. This receipt leaves that decision pending. It covers no dependent polynomial, resultant, or transcendence claim.
