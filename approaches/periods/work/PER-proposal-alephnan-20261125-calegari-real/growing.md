# A growing truncation with exponential accuracy at both places

Put $F(s)={}_2F_1(1/2,1/2;1;s)=\sum_{j\ge0}f_js^j$ as in [the real connection](real.md). For $n,N\ge1$ define positive rationals
$$
 B_{n,j}=\int_0^1s^{j+1/2}(1-s)^{n-1}\,ds,\qquad
 M_{n,N}=\sum_{j=0}^{N-1}f_j B_{n,j},\qquad
 \theta_{n,N}=M_{n+1,N}/M_{n,N}.
$$
Apply the same rational weight to adjacent recurrence terms and denote the resulting ratio by
$$
 x_{n,N}=\frac{u_{n+1}+16\theta_{n,N}u_n}
               {v_{n+1}+16\theta_{n,N}v_n}.
 \tag{17}
$$
For every fixed real $\alpha>0$ and every sequence of positive integers $N/n\to\alpha$, the denominator in (17) is eventually nonzero and
$$
       x_{n,N}>G,\qquad
       \lim_{n\to\infty}-\frac1n\log(x_{n,N}-G)
          = I(\alpha)=(1+\alpha)\log(1+\alpha)-\alpha\log\alpha .
 \tag{18}
$$
More precisely,
$$
 x_{n,N}-G\ \sim\ \frac{\pi^2\sqrt2}{4}\frac{\alpha}{1+\alpha}\,n\,
                        \frac{n^n N^N}{(n+N)^{n+N}} .
 \tag{18a}
$$
For **every** $n,N\ge1$ the denominator in (17) is nonzero and
$$
       v_2(x_{n,N}-\eta)=8n-4s_2(n)-v_2(n)+2v_2(n+1).              \tag{19}
$$
In particular this is exactly $8n-a-4$ when $n=2^a$ with $a\ge1$.
For fixed $N$ the beta recurrence makes $\theta_{n,N}$ a rational function of $n$. Letting $N$ grow in (18) is what allows the construction to pass the [fixed-operator bound](shifts.md).

## A positive moment for the actual error

Write $z=-16x$, $t=1-z$ and $h_n=-(-16)^{-n}(u_n-Gv_n)$. For every $n\ge1$,
$$
 h_n=\frac{\pi}{16}\int_0^1s^{1/2}(1-s)^{n-1} F(s)\,ds
     =\frac{\pi}{16}\sum_{j\ge0}f_j B_{n,j}.                        \tag{20}
$$
To see this, apply Cauchy's coefficient formula to $R=B+GA/2=D+(\pi^2/16)C$ of (4). Its branch regular at zero is analytic on the $z$-plane slit along $[1,\infty)$, since this is a simply connected cut with the other finite regular singularity at zero removable for that solution. At $z=1$ the solution is bounded. At infinity it is $O(1+\log^2 |z|)$ on each side of this slit. Indeed in $w=1/t$ the differential equation for $R$ becomes
$$
 w^2(1-w)R''+w(1-2w)R'-(w/4)R=1/16 .
$$
The indicial polynomial is $s^2$. Frobenius expansion gives two homogeneous germs of at most logarithmic growth and a particular germ of at most squared-logarithmic growth. Equivalently, variation of parameters against the constant right side adds at most a second logarithm. Thus the outer contour contributes zero for $n\ge1$.

Along real $z=x_0>1$ the function $D$ has zero jump because its double integral defining the geometric series continues to $t<0$. The jump of $C=\sqrt{1-z}F(1-z)$, upper bank minus lower bank, is $-2i\sqrt{x_0-1}F(1-x_0)$. Consequently
$$
 [z^n]R=-\frac{\pi}{16}\int_1^\infty
            \sqrt{x_0-1}F(1-x_0)x_0^{-n-1}\,dx_0.
$$
Set $s=(x_0-1)/x_0$ and use Pfaff's transformation $F(-s/(1-s))=\sqrt{1-s}\,F(s)$. This gives the first equality in (20). The second follows by monotone convergence. [DLMF (15.8.1), Pfaff's transformation](https://dlmf.nist.gov/15.8.E1)

Let $\theta=h_{n+1}/h_n$. The rational numbers $q_j=B_{n+1,j}/B_{n,j}=n/(n+j+3/2)$ strictly decrease in $j$. In $\theta_{n,N}$ they are averaged with the first $N$ weights $f_jB_{n,j}$, whereas in $\theta$ all weights occur. Thus $\Delta=\theta_{n,N}-\theta>0$. Both averages tend to one when $N/n\to\alpha>0$, since $q_0\to1$ and $\theta\to1$ by (7). For $j\ge N$, $q_j\le q_N\to1/(1+\alpha)<1$. Hence $\Delta$ is bounded above and below by positive constant multiples of the discarded weight divided by the total weight. For $n\ge2$ the discarded weight satisfies
$$
 f_N B_{n,N}\ \le\ \sum_{j\ge N} f_j B_{n,j}
                   \ \le\ \sum_{j\ge N}B_{n,j}=B_{n-1,N}.
$$
The upper sum is the geometric integral, and $0<f_j\le1$. Stirling's formula for the beta integral and $f_N\sim1/(\pi N)$ show that both endpoints have logarithm $-I(\alpha)n+o(n)$. The total weight is asymptotic to a positive constant times $n^{-3/2}$ by (7) and (20), giving the same exponential law for $\Delta$.

Set $e_n=u_n-Gv_n$ and $W=u_{n+1}v_n-u_nv_{n+1}<0$. At the exact weight, $16\theta=-e_{n+1}/e_n$ and $v_{n+1}+16\theta v_n=-W/e_n$. The relative change in this denominator at $\theta_{n,N}$ has absolute value $16\Delta |v_n e_n/W|=e^{-I(\alpha)n+o(n)}$ by (2), (7) and (8). Also
$$
 x_{n,N}-G=\frac{16\Delta e_n}{-W/e_n+16\Delta v_n}
       \sim \frac{16\Delta e_n^2}{-W}.
$$
The factor multiplying $\Delta$ is positive with logarithm $O(\log n)$ by (7)–(8). This proves (18).

For the leading constant, write $b_j=f_jB_{n,j}$ and $a_n=N/n$. Stirling gives
$$
 b_N\sim\frac{\sqrt{2/\pi}}{1+\alpha}n^{-3/2}e^{-nI(a_n)} .
$$
For each fixed $j\ge0$, $b_{N+j}/b_N\to(\alpha/(1+\alpha))^j$. Since the $f_j$ decrease, the entire tail is at most $f_NB_{n-1,N}$, whose ratio to $b_N$ tends to $1+\alpha$ by the beta recurrence. The partial geometric limits approach the same upper bound. This proves that the tail is asymptotic to $(1+\alpha)b_N$ and that its weighted mean of $q_j$ tends to $1/(1+\alpha)$. From (7) and (20) the total weight is asymptotic to $(\sqrt\pi/2)n^{-3/2}$. Thus $\Delta\sim(2\sqrt2/\pi)(\alpha/(1+\alpha))e^{-nI(a_n)}$. Finally $16e_n^2/(-W)\sim\pi^3n/8$ by (7)–(8), giving (18a).

## Dyadic precision and primitive height

The exact beta integral has the form
$$
 B_{n,j}=\frac{2^n(n-1)!}
 {(2j+3)(2j+5)\cdots(2j+2n+1)}.
$$
Its dyadic valuation $n+v_2((n-1)!)$ is independent of $j$. Since $f_j=\binom{2j}{j}^2/16^j$ has valuation $2s_2(j)-4j$, the summand valuations strictly decrease by $2+2v_2(j+1)$ at each step. The last included term determines $v_2(M_{n,N})$. In particular $v_2(\theta_{n,N})=1+v_2(n)$ for every $N$. Set $d=s_2(n)$, $r=v_2(n)$ and $s=v_2(n+1)$. The two terms in $v_{n+1}+16\theta_{n,N}v_n$ have valuations $2d+1-2s$ and $2d+r+4$. The terms in $\delta_{n+1}+16\theta_{n,N}\delta_n$ have valuations $8n+2-2d$ and $8n+1-2d-r$ for $\delta_j=u_j-\eta v_j$, by the original precision in [the shift proof](shifts.md). In each pair the smaller valuation is strict. Subtracting the first minimum from the second gives (19).

For $N/n\to\alpha>0$, write (17) in lowest terms as $p/q$, $q>0$. Write $b$ for the positive reduced denominator of $\theta_{n,N}$. Then
$$
 4\log2-2\ \le\ \liminf_{n\to\infty}\frac{\log(q/b)}n
 \ \le\ \limsup_{n\to\infty}\frac{\log(q/b)}n
 \ \le\ 4\log2+2 .                                                  \tag{20a}
$$
In particular
$$
   4\log2-2\ \le\ \liminf_{n\to\infty}\frac{\log q}{n}
     \ \le\ \limsup_{n\to\infty}\frac{\log q}{n}
     \ \le\ H(\alpha)=4+2\log2+(2+4\log2)\alpha.                    \tag{21}
$$
For (20a), write $\theta_{n,N}=a'/b$ in lowest terms, so $b$ is odd, and let $D$ be the odd part of $\operatorname{lcm}(1,\ldots,n+1)^2$. This clears both $u_n,u_{n+1}$ by the published denominator bound and their dyadic integrality proved in [the shift note](shifts.md). An integer numerator and denominator pair for (17) is given by
$$
 \binom{P}{Q}=D\begin{pmatrix}u_{n+1}&16 u_n\\ v_{n+1}&16 v_n\end{pmatrix}
                    \binom{b}{a'}.
$$
Its gcd divides the absolute determinant $|16D^2W|$ by the adjugate identity and primitivity of $(b,a')$. The odd part of that determinant is at most $D^2$ by (8). Also $v_2(Q)=2s_2(n+1)-1=O(\log n)$ from the denominator calculation for (19), so $\gcd(P,Q)\le n^{O(1)}D^2$. The denominator asymptotic above (18a) gives $|Q|=Db\,16^n\exp(O(\log n))$. Using $q=|Q|/\gcd(P,Q)$ and $\log D\le(2+o(1))n$ proves (20a).

For the remaining upper bound, let $L$ be the odd part of $\operatorname{lcm}(1,\ldots,2(n+N)+1)$. For any odd prime power $\ell^s$, the $n$ odd factors of the displayed beta denominator contain at most $\lfloor(n-1)/\ell^s\rfloor+1$ multiples of $\ell^s$. The factorial in the numerator supplies $\lfloor(n-1)/\ell^s\rfloor$. Thus $L$ clears the reduced odd denominator of every beta term at $n$ and $n+1$, $j<N$, and $f_j$ has dyadic denominator. The minimum dyadic valuation of $M_{n,N},M_{n+1,N}$ is $d=2n-4N+O(\log(n+N))$. The integers $2^{-d}L M_{n,N}$ and $2^{-d}L M_{n+1,N}$ represent $\theta_{n,N}$. Both moments are bounded by the full positive integral (20). By the prime number theorem their projective height has logarithm at most
$$
        \big(2(1+\alpha)+(4\alpha-2)\log2+o(1)\big)n.
$$
Combining this with the upper half of (20a) gives the last inequality of (21).

This identifies the remaining arithmetic question. If for some fixed $\alpha>0$ the primitive height satisfies
$$
 \liminf_{n\to\infty}n^{-1}\log q < I(\alpha)/2 ,
 \tag{22}
$$
then $G$ is transcendental. Indeed $q\to\infty$ by (21) and (18) yields $|G-p/q|<q^{-2-\epsilon}$ on a subsequence. Irrationality follows already from this strict, nonzero error and the inequality, since distinct rationals differ by at least the reciprocal of their denominator product. Roth excludes algebraic irrationals. In particular (21) rules out (22) whenever $I(\alpha)\le8\log2-4$. The explicit upper estimate $H(\alpha)$ always exceeds $I(\alpha)/2$, since $I(\alpha)\le(1+\alpha)\log2$. A primitive-height estimate sharper than this clearing calculation is necessary to apply (22). The finite denominator data in [the replay](output.txt) do not settle (22) at any remaining parameter. [Roth, *Rational approximations to algebraic numbers*](https://doi.org/10.1112/S0025579300000644)

There is also an unconditional restriction on where sufficiently small primitive heights can occur. At the same $n$, distinct lengths $N_1,N_2$ give distinct rational slopes because the positive truncated means $\theta_{n,N}$ strictly decrease in $N$, and the fractional linear map (17) has nonzero determinant. If $N_i/n\to\alpha_i>0$, the integer cross determinant of their primitive pairs is divisible by $2^{8n-O(\log n)}$ by (19), and has ordinary size at most $q_1q_2 e^{-(\min_i I(\alpha_i)+o(1))n}$ by (18). Therefore
$$
 \liminf_{n\to\infty}\frac{\log(q_1q_2)}n
                   \ge 8\log2+\min_i I(\alpha_i).
$$
For the canonical lengths $N=\lfloor\alpha n\rfloor$ the same comparison applies at selected consecutive indices $n<m$ when $m/n$ stays bounded. The [joint-place note](joint.md) shows from (18a) that these slopes are eventually strictly decreasing. Consequently, if both denominators are at most $e^{(I(\alpha)/2+o(1))j}$ at their respective indices $j=n,m$, then
$$
                         m/n\ \ge\ 1+16\log2/I(\alpha)-o(1).
$$
Thus any subsequence of these canonical lengths meeting the strict height target in (22) has multiplicative gaps at least this large in the limit. This gap condition leaves an arbitrarily sparse subsequence possible.
