# Finite certificates

In this directory run the following with Python 3.10 or later.
The self-checks used Python 3.14.7 and its standard library.

```sh
python3 -B replay.py
python3 -B pairing.py
```

The objects being certified are two rational rectangular
matrices and an integer pairing gcd. The calculations use
no polynomial specialization at an unknown period.

## 1. Small determinants and Smith powers

[replay.py](replay.py) first checks the finite part of the
[quotient determinant lemma](local.md). It builds the value
and derivative lists by exact rational recurrence. The formula
for $w'_i$ uses $(v'_{i+1}-2w_i)/(2i+2)$. It checks by trial
division that $1000003$ is prime, reduces each divided difference
in the field, and computes all $\det F_m$ for $2\le m<50$ and
all $\det K_m$ for $1\le m<50$ by pivoted elimination.
All residues are nonzero. The [transcript](output.txt) lists
them in order. This finite certificate is used in the proof.

For $n=16,32,64,96$ it builds $R,S$ in (1) over $\mathbb Q$.
At each odd prime $p\le2n$, take $a$ to be the valuation of
the common clearing denominator. Eliminate on the cleared
integer matrix modulo $p^{a+1}$. A unit pivot gives pole order
$a$ in the original matrix. When all remaining entries vanish
modulo $p$, divide them by $p$, reduce the working precision
and decrease $a$ by one. The diagonal blocks in (1) guarantee
that no negative order is needed. [The records](records.json)
give $[p,\text{orders}]$ for each matrix and prime. Taking
the first $k$ orders gives the exponent in the exact odd
denominator $D_k$.

The transcript checks the two larger bands and reports
exceptions to the small-band profile in (3) above $\sqrt{2n}$.
The asymptotic qualification in that profile matters. For
example $n=32,p=19$ includes a $K_2$ block singular modulo
$19$. We make no all-size assertion about primes in the
small band.

## 2. Pairing gcd

[pairing.py](pairing.py) uses the full rational input spaces
at $n=16,32,48,64$ and imposes all the conditions (4).
At each odd prime $p\le2n$ clear $M$ by its common denominator
$D'$ and let $a=\nu_p(D')$. For $X=D'M$ solve
$Xv=XDv=0$ modulo $p^a$, then do the same with $X^t$
for $u$. A unit coefficient in a congruence solves for a
parameter modulo $p^a$. Keep $p^a$ times its basis vector
as a free generator, substitute the solved value into the
remaining congruences and update their parameter basis.
If no unit coefficient occurs, divide all equations and
the modulus by $p$. Each step preserves the full solution
module, including the generators already set aside.

Take the minimum valuation of the pairings between the two
generator lists. Bilinearity gives the local gcd exponent.
It is at most $2a$ since both lattices contain $p^a\mathbb Z^n$.
Primes above $2n$ give zero. [The exact gcds](pairing.json)
list all the valuations and [the transcript](pairing.txt)
reports their normalized log products.

## 3. Numerical normalization

For any positive integer product $W$, use the exact value
$k=\lfloor\log_2 W\rfloor$ from its bit length. For the
large products in the first script round $W/2^k$ outwards
on a grid of mesh $2^{-50}$, and in the second script use
the exact fraction. For $1\le y\le2$ sum $2z^j/j$ at odd
$j=1,\ldots,29$ with $z=(y-1)/(y+1)$. The error for
$\log y$ is nonnegative and at most
$2z^{31}/(31(1-z^2))$. Use the same bounds for $\log2$.
Both interval endpoints give the printed rounding.
