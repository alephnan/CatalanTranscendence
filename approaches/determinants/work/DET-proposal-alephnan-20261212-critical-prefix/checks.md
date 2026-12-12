# Reproduction and checks

In this directory, using Python 3.10+ and the standard library,
run

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B replay.py --emit | diff -u examples.json -
```

The first command checks the [sample records](examples.json)
as well. The second displays the regenerated data for comparison.
Python 3.14.7 was used for the author checks. Keep assertions
enabled.

## Analytic constants and polynomial identities

[The rational bounds](bounds.py) take the square root in §3 of
[the real proof](real.md) by integer square root on a
$10^{-20}$ mesh. The expression used for $g$ there is
increasing in the argument $t$ after using the stationarity
identity. For $1\le x\le2$ write $u=(x-1)/(x+1)$ and sum
$2u^{2j+1}/(2j+1)$ over $0\le j<32$. The tail of
$\log x$ lies between zero and $2u^{65}/(65(1-u^2))$.
All interval roundings are outward. The prime sum in (8)
is rational. [The output](output.txt) certifies that the
right side of (1) minus the left exceeds $.000076301$.

[The bivariate certificate](telescope.py) is part of
[the recurrence proof](endpoint.md). It checks the 66 and 150
polynomial evaluations specified there. The other finite
controls illustrate or challenge the all-index proofs.

## Independent calculations at finite sizes

[The replay](replay.py) builds $M$ by propagating the values and
derivatives, with no period approximations in this step.
It checks the dimension and every element of the basis (12)
for all 91 prefixes with $1\le m\le n\le13$, and the endpoint
recurrence through $r=24$.

The odd test covers all $r=1,\ldots,39$, all active coordinates
and all odd primes in (20). Both indicators fire 219 times.
The predicted second power is sharp 176 times. For example,
at $(r,i,p)=(12,8,5)$ the common integer coordinates have
gcd $32175$ and reduce to $(0,4)$ modulo $5$ after division by
$25$. This tests the interpolation step that saves the second power.

For the real value, expand $1/(1+x^2)$ geometrically in
$(1-x^2)/2$ and integrate against $-\log x$ on $[0,1]$ to get
$$
 G=\sum_{k\ge0}
      \frac{\sum_{j=0}^k 1/(2j+1)}
                  {2^{k+1}(2k+1)c_k}.
$$
Indeed the integral of $(1-x^2)^k x^t$ is
$2^k k!/\prod_{j=0}^k(t+2j+1)$ by integration by parts.
Take its negative derivative at zero. After $N$ terms the
positive remainder is at most $2^{-N}$ by the integral.
Use $N=1664$ and round the polynomial values outward
on the $2^{-64}$ grid. Each JSON interval gives the two
integer endpoints after multiplication by $2^{64}$.
At two the direct Ramanujan sum for $2\eta$ is reduced
modulo $2^{1280}$ up to the first term with $w_k\ge1280$,
which suffices by strict increase of $w_k$.

At $r=24,60,96$, all active coordinates have verified signs
and dyadic valuations. For the common scaling of Theorem 2
the products of the two absolute errors are all less than
$2^{-17},2^{-31},2^{-43}$, respectively. The rates below
use the primitive polynomials $P$ at $i=2r/3$, with positive
leading coefficient and increasing powers in the JSON file.
Logs are divided by $r$ and truncated to six decimal places
after rational enclosure. The [full output](output.txt)
also gives the next and both extreme coordinates.

| $r$ | $\log H(P)/r$ | $\log\lvert P(G)\rvert/r$ | $-\log\lvert P(\eta)\rvert_2/r$ | $\log d_i/r$ |
| ---: | ---: | ---: | ---: | ---: |
| 24 | 7.981112 | 3.683886 | 5.805107 | .959066 |
| 60 | 8.054496 | 3.736735 | 5.845541 | 1.136686 |
| 96 | 8.302528 | 3.979568 | 5.956733 | 1.080086 |

These checks supply no effective threshold for (2).
