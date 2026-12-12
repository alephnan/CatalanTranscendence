# A determinant argument for all rational slopes in Catalan’s constant and $\pi^2$

## 1. Rate check and statement

**Theorem (proved here, M2, author manuscript).** Write
$$
      G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4})
$$
for the real value at two of the primitive odd character modulo four. For every fixed $\kappa\in\mathbb Q\setminus\{0\}$ put $X_\kappa=G-\kappa\pi^2/16$. Then
$$
 X_\kappa\notin\mathbb Q,\qquad
 \mu(X_\kappa)\le \frac{1221392000}{2503713}<487.833 .
$$
Explicitly, for each such $\kappa$ and each real $\mu$ strictly above the fraction, every sufficiently large positive integer $b'$ and every integer $a$ satisfy $|X_\kappa-a/b'|>(b')^{-\mu}$. The starting denominator can depend on $\kappa,\mu$ and is ineffective. In particular, using the [released irrationality theorem for $G$][m0] at slope zero,
$$
             \dim_{\mathbb Q}\langle 1,\pi^2,G\rangle=3 .
$$
This result would exclude a rational affine expression for $G$ in $\pi^2$. It leaves open whether $G$ is quadratic and whether it is transcendental. The manuscript awaits independent review.

**Uniform refinement.** [A second proof](uniform.md) treats triples of integers of growing height with a common threshold. It derives the zero-slope case by normalizing the first $r$ contact columns. The proof below stands separately and uses the released M0 theorem only in the last step of §4.

**Criterion.** Use $N\to\infty$ through positive integers and
$$
 (n,b,q,g,h,r,k,\ell)=(63,9,2,7,2,7,-4,8)N.
$$
At every complex argument there will be a nonzero minor of degree at most $dn$. We need log decay $D$ per $n^2$ **strictly larger** than the arithmetic cost $\Lambda$ for all permitted minors at $X_\kappa$. Then a rational value is impossible, since the fixed denominator contributes $O(n)$ to the log cost. Extending that decay to the disk of radius $e^{-\rho n}$ suffices for a measure whenever $\mu(D-\Lambda)>d\rho$. The certified rates are
$$
 \begin{aligned}
 D&=2.17577333,\qquad \Lambda=2.16742762,\qquad
 \eta=D-\Lambda=0.00834571,\\
 d&=56/63=8/9,\qquad \rho=4.58022,\qquad
 d\rho/\eta=1221392000/2503713 .
 \end{aligned}                                                     \tag{1}
$$
In the first line, $D$ is a lower bound and $\Lambda$ an upper bound, both rounded against the claim. The [rate replay](replay.py) verifies the strict inequalities by rational arithmetic. The clearing includes a factorial of log size $o(n^2)$ for integral coefficients. Dividing by coefficient content can only help.

**Shorter path to independence.** For the qualitative conclusion, the uncorrected trial decay $D_{\rm plain}=2.17360120$ and the weaker cost bound $\Lambda_0=2.17323776$ leave a gap $\eta_0=0.00036344$. The [unfiltered count](raw.md) proving this uses only §§1–2 of [the arithmetic argument](arithmetic.md) and the local formulas. One may skip the scalar variables used to encode filtered kernels, the common line argument (A5), the bilinear correction (S3a), the perturbation of the Taylor determinant and the separating curve. Retaining (S3a) with $\Lambda_0$ gives a gap of $0.00253557$. Both arithmetic bounds apply to the same minors. Either one is sufficient in the first paragraph of §4.

**Finite comparison.** The [primitive calculations](finite.md) at $\kappa=11/13$ give the following per $n^2$. For the undeleted rational determinant $D_0$ and primitive $P=fD_0$ with positive leading coefficient, the columns are $-\log|D_0(X_\kappa)|$, $\log|f|$, $-\log|P(X_\kappa)|$ in these units.

| $(n,b,q,g,h,r,k,\ell)$ | Degree | Raw decay | Primitive cost | Net |
| --- | ---: | ---: | ---: | ---: |
| $(16,2,1,2,1,2,-1,2)$ | 14 | 2.0231490 | 2.0679582 | −0.0448092 |
| $(32,5,1,4,1,4,-2,4)$ | 28 | 2.0768647 | 2.1036561 | −0.0267914 |
| $(63,9,2,7,2,7,-4,8)$ | 56 | 2.1113967 | 2.1237477 | −0.0123510 |

All three finite margins are negative. The first two use rounded proportions. No extrapolation enters (1). The positive asymptotic gap is the reason to pursue the proof.

**Closest predecessor.** The [polynomial two-group construction in #144][prior] treats $\kappa=\pm4/3$, using an extra saving at those two parameters. This design permits a pole of order $8N$ at $-1$ in one input. At unchanged growth at infinity it permits $8N$ extra zeros at $1$. The analytic estimate accounts for a fourth marked point and two determinant factors. An unfiltered count in the residue spaces and a trial rank certificate valid simultaneously for all real nonzero parameters remove the need for special parameter identities. For comparison, [Litsey’s Theorem 1.3(i)][moving] treats the slopes $\pm5/48,\pm13/144$ in $G-c\pi^2$ with stronger measures at those slopes. No priority claim is made.

## 2. Which minors are needed?

Work with $L=74N$, $H=83N$, $A=B=18N$, $h_P=-2N$, $h_D=6N$. Use the $2n$ rows
$$
 \begin{array}{ll}
 (P,D_*)=(t^i(1-t)^{6N}/(1+t)^{8N},0)&(18N\le i<85N),\\
 (P,D_*)=(0,t^i(1-t)^{6N})&(18N\le i<77N).
 \end{array}
$$
There are $67N$ first-component rows and $59N$ second-component rows. In the other notes $D_*$ is called $D$. For a sequence $f$ write $\Delta f_j=\sum_{i=0}^q(-1)^i\binom qi f_{b+j+i}$. We use this filter on each of the following two sequences, for $0\le j<n$ after filtering,
$$
 \begin{aligned}
 F_a(x)&=M^0(P,a)-\tfrac32 Z^0(D_*,a)+4x W_a(P),\\
 C_a&=[t^a]_0(tP/\sqrt{1-t^2}-D_*)+\kappa W_a(P),\qquad
 W_a(P)=[t^a]_\infty P/\sqrt{1-t^{-2}} .
 \end{aligned}
$$
Both square roots have constant coefficient one in the indicated variable. The rational arrays are defined in [the local formulas, §1](digits.md) and [the rank argument, (R1)](rank.md). In particular $M^0$ is evaluated on the principal part of the first input as well as its polynomial part.

Write $\mathcal A_\kappa(x)$ for these columns, moments $\Delta F_j$ followed by contacts $\Delta C_j$. A permitted minor $P_{I,J}(x)\in\mathbb Q[x]$ deletes $e\le6$ first-component rows $I$ and $e$ moment columns $J$. We use the full matrix convention throughout. Eliminating $n-r$ contacts by the triangular block in [§6 of the rank argument](rank.md) gives the same minors up to sign. Since the first $r$ filtered contacts are precisely $\kappa\Delta W_j$, subtracting $4x/\kappa$ times the corresponding contact from each retained moment column of index $j<r$ removes that slope. Thus every nonzero permitted determinant has degree at most $n-r=dn$.

## 3. Inputs to the criterion

* **Nonvanishing.** [The rank argument](rank.md) gives corank at most six at every complex $x$ and a nonzero permitted minor. Its Wronskian includes a change at the pole $-1$. The proof of nonvanishing also shows that the required second-component rows can be retained together with all contact columns. The minor may vary with $x$.
* **Clearing.** By [the arithmetic bound (A1)](arithmetic.md) using [the local formulas](digits.md), there exists $D_N\in\mathbb Z_{>0}$ common to all permitted minors at this $\kappa$, with
$$
   D_N P_{I,J}\in\mathbb Z[x],\qquad \log D_N\le(\Lambda+o(1))n^2 .
$$
  For the stronger bound the integral includes a common line of residue solutions in (A5). Its construction needs only dimensions, so specializations at primes dividing a parameter cause no unsupported rank assertion. The summation uses the prime number theorem.
* **Decay.** In a permitted minor, add $\pi^2/4$ times the matching contact to every retained moment column. By [identity (3)](digits.md) this gives, at $x=X_\kappa+\epsilon$, the finite-part physical moment plus $4\epsilon\Delta W_j$. By [the Taylor determinant estimate (M1)](matrix.md),
$$
      \sup_{|\epsilon|\le e^{-\rho n}}
           |P_{I,J}(X_\kappa+\epsilon)|
                       \le \exp((-D+o(1))n^2).
$$
  The [energy lemma](energy.md) bounds one square determinant with all its local conditions, and the [trial](surface.md) verifies the bound. The constant shear at $t=0$ accounts for $\epsilon$. At $\epsilon=0$ one can omit both the shear and the perturbation lemma. The Taylor determinant contains the factor $2^{80N^2}$, which is removed when bounding the physical determinant. The evaluations in (M8) and coefficient extraction make the error uniform in $I,J$.

All three estimates are proved in this directory, with fixed $\kappa\ne0$. In particular none uses the irrationality of $G$.

## 4. Irrationality, quantitative bound and independence

For the first assertion let $D_N$ be the multiplier with exponent $\Lambda_0$. Suppose $X_\kappa=a/b'$ were rational with $b'>0$. For each $N$ choose a permitted minor nonzero at this argument. Then
$$
  1\le (b')^{dn} D_N|P_{I,J}(X_\kappa)|
       \le \exp\big(dn\log b'-(\eta_0+o(1))n^2\big)\longrightarrow0 ,
$$
a contradiction.

For the quantitative result use the multiplier with exponent $\Lambda$ and take any $\mu>d\rho/\eta$. Choose $v$ with $d/\eta<v<\mu/\rho$. For an integer $b'\to\infty$ choose $N=\lceil v\log b'/63\rceil$, so $n/\log b'\to v$. If $|X_\kappa-a/b'|\le(b')^{-\mu}$ then $a/b'$ is in the disk for large $b'$. At this rational argument choose a permitted minor nonzero there. Just as above,
$$
  1\le(b')^{dn}D_N|P_{I,J}(a/b')|
         \le\exp((d/v-\eta+o(1))n^2)<1 .
$$
This proves the exponent assertion.

Finally consider $a+b\pi^2+cG=0$ with rational coefficients. For $c=0$ the irrationality of $\pi^2$ gives $a=b=0$. For completeness, if $\pi^2=u/v$ with $u,v$ positive integers, let $f(x)=v^j x^j(\pi-x)^j/j!$ for $j\ge1$. All even derivatives at $0,\pi$ are integers by expansion and symmetry. Repeated integration by parts then makes $\int_0^\pi f(x)\sin x\,dx$ an integer. This is positive and at most $2(u/4)^j/j!$, impossible for large $j$.

For $c\ne0$ the relation gives $G-\kappa\pi^2/16=-a/c$ with $\kappa=-16b/c$. If $b\ne0$ this contradicts the result just proved. If $b=0$ it contradicts [OpenAI’s released theorem `OAI.InternalCatalan.catalan_irrational`][m0] for exactly the alternating odd-square sum. This last use of M0 is separate from the all-nonzero-slope argument. See [scope and sources](scope.md) for the statement check and limits of review.

[m0]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/Catalan/Results/Conclusions.lean
[moving]: https://hexagonmath.org/pdf/2612.00901v1#page=2
[prior]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/proof.md
