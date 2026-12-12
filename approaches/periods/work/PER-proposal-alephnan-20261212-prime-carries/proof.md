# Prime-power corrections and a modular test for M2

## Rate check

Let $G=L(2,\chi_{-4})$ with the primitive odd character modulo four,
$X=G/2$ and $Y=\pi^2/16$. M2 asks for linear independence of
$1,X,Y$ over $\mathbb Q$. For the projected form at
$\theta_r=X+(r/2)Y$ with $r\in\mathbb Q$ the elementary test
would require nonzero integral forms tending to zero. We use
a different test on a full box of coefficients. Its threshold
is **unbounded residue coverage**. In particular a single
specified congruence [(20)](joint.md#2-the-coverage-test)
for unbounded $k$ would suffice for M2.

For the [filtered moments](analytic.md) let $A$ denote the
integral homogeneous coefficient. Before clearing, at every
fixed rational $r$ the two real exponents per degree are
$$
 \sigma=\tfrac34\log(3+2\sqrt2)+\tfrac18\log32
       =1.755277368\ldots,\qquad \gamma=\tfrac12\log 2=0.346573590\ldots
$$
for growth of $|A|$ and decay of the absolute value respectively.
For the rational constant in the normalized form the
[least prefix clearing](arithmetic.md#2-prefix-theorem) costs
$2$ for $r\ne\pm2$ and $3/2$ for $r=\pm2$. Thus applying the
same clearing to every member of the prefix overspends the
decay. This **does not** give a lower bound for the value
after individual content removal. We stop using that multiplier.

Instead, use one digit at each jump of the denominator.
[Positive correction (12)](residues.md) gives integral pairs,
strictly positive value $O_r(1)$ for large degrees, and
coefficient height at most $e^{(\sigma+o(1))N}$. A primitive
pair is obtained by dividing by the exact content $c$ and
orienting its leading coefficient positively. The respective
upper bounds become $O_r(1)/c$ and $e^{(\sigma+o(1))N}/c$.
The zero upper rate at $c=1$ is inconclusive. Here are
[finite controls](output.txt) for $r=1$. The last two value
columns are **unscaled** natural logs of absolute values.

| $N$ | $\log D_N/N$ | $\log\lvert A_N\rvert/N$ | $\log\lvert E_N\rvert/N$ | corrected | primitive | $\log H_{\rm prim}/N$ |
|---:|---:|---:|---:|---:|---:|---:|
|64|1.818073|1.670801|−0.368380|2.590450|2.590450|1.692193|
|144|1.892496|1.710027|−0.360046|2.371932|−2.727935|1.664794|
|256|1.921468|1.725873|−0.355826|2.888989|2.195842|1.732845|

For the joint question integrality imposes total index
$e^{(3+o(1))N}$ in the digit lattice. Yet every successive
quotient is cyclic of order at most $j^2$ at degree $j$.
Allowing signed digits of size at most $65536(j+1)^2$ gives
the exact coverage test. Here $L$ is the largest modulus
for which **all** residue triples occur, using the integral
coordinates before any content removal. The bounds come from
integer bases and interval arithmetic as explained in the
[controls](controls.md). A witness is also constructed at
the indicated $k$ in (20).

| $N$ | Lower bound on $\log L/N$ (rounded down) | Upper bound (rounded up) | $k$ |
|---:|---:|---:|---:|
|64|0.5560|0.8478|$2^{17}$|
|144|0.5681|0.7113|$2^{39}$|
|256|0.5753|0.6549|$2^{70}$|

The [exponents in (22)](joint.md#3-quantitative-transfer)
give a quantitative version of the threshold. For instance,
if the ordinary linear form exponent were two, both limits
would equal $\sigma/3=0.585092456\ldots$. The finite bounds
do not imply this or any unbounded coverage. Their purpose is
to test the encoding and the estimates at both ends. No degree
of $G$ is excluded.

## Main conclusions and proof order

1. **Proved here.** For the normalized rational parameter
   $r=u/v$, every scalar denominator jump is given by
   [(2)–(3)](arithmetic.md). The argument uses two unit
   calculations at $p^e$ and $2p^e$, including higher powers,
   exceptional slopes and $p\mid v$.
2. **Proved here.** [Equation (7)](analytic.md) gives both
   real rates without assuming that any period ratio is
   irrational. In particular a vanishing saddle coefficient
   at one frequency does not invalidate the estimate.
3. **Proved here.** The full congruence box contains an
   [integral strip (13)](residues.md) of exponential height
   and bounded width and fits inside a comparable strip.
   [Equation (16)](residues.md#4-exact-exponents) recovers the
   irrationality exponent in the irrational case. Unbounded
   coverage at **one** fixed box constant is equivalent to
   irrationality of that scalar.
4. **Proved here.** The [joint index and coverage theorem](joint.md)
   treats the three coordinates together, with [one explicit
   coefficient bound](uniform.md) for all degrees. A single
   sequence of congruences (20) is equivalent to M2, so no
   uniformity over projected slopes is needed.

The search for an unbounded witness must use the arithmetic
of the filtered rational coefficients. A construction that
first assumes a supply of good simultaneous approximants
would just use the reverse implication. The replay uses
real enclosures to **test** the representation, and supplies
no such asymptotic arithmetic construction.
