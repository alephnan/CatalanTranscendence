# Exact controls for the two prescribed cutoffs

Run in this directory with Python 3.10+ and the standard library.
The author check used Python 3.14.7.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B replay.py --details | python3 -B verify_witness.py
~~~

[The transcript](output.txt) reports binary log floors.
$B=B_N$ is the exact prefix denominator. The lattice index
has log equal to $d(d+1)/2$ times $\log B$. $T$ and
$\epsilon$ are from (8). The last two numerical margins in
the table are the binary log floors of the ratios of the
allowed size and error to the respective certified worst-case
bounds. Even floor zero passes, by the exact comparisons.
[The script](replay.py) checks all $2\le n\le10$ for (22)
and four values of $h$ for (23).

| $d$ | $h$ | $N$ | $\log_2 B$ | $\log_2 T$ | $\log_2(1/\epsilon)$ | size margin | error margin |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 150 | 39 | 11 | 0 | 5 |
| 4 | 4 | 32 | 610 | 200 | 24 | 61 | 5 |
| 6 | 6 | 72 | 1348 | 483 | 38 | 185 | 5 |
| 8 | 8 | 128 | 2440 | 887 | 52 | 371 | 6 |
| 10 | 10 | 200 | 3788 | 1412 | 67 | 618 | 6 |
| 2 | 8 | 29 | 544 | 151 | 52 | 23 | 5 |
| 2 | 16 | 58 | 1087 | 309 | 110 | 63 | 5 |
| 2 | 32 | 116 | 2213 | 624 | 228 | 139 | 6 |
| 2 | 64 | 232 | 4344 | 1255 | 466 | 293 | 4 |

## What is checked

1. The rational recurrence is compared with the factorial
   expression for $F_j$ through 232. It checks divisibility
   by $B_{j-1}$ in the sense $B_{j-1}R_j\in\mathbb Z$, (3),
   the exact prime-power counts (5), the large-prime maxima
   (6) and the units needed for the descent.
2. The routine `basis` uses integer lattice reduction on
   rounded powers of $R_N$ to discover vectors $v_0,\ldots,v_d$.
   The proof of each finite result depends only on the next
   direct tests. For a basis matrix with those rows,
   `check_basis` verifies unimodularity by Euclidean integer
   elimination, then checks the two rational inequalities
   $$
     \left\lfloor q/2\right\rfloor\sum_j |v_{j,0}|\le T,\qquad
     \left\lfloor q/2\right\rfloor\max_{1\le i\le d}
        \sum_j|v_{j,i}-v_{j,0}R_N^i|\le\epsilon/2 .
   $$
   Here the $v_j$ are vectors of integral outputs, distinct
   from the rational generators in (9). Unimodularity gives
   any desired residue by taking centered combination
   coefficients modulo $q$. These inequalities certify
   **all** $q^{d+1}$ residues in (18) at once.
3. For $e_d$ the script also computes the actual combination,
   checks every centered remainder in (18), carries out the
   descending digit construction in (12), checks all the
   digit bounds and sums the rational rows forwards using
   one fixed common scale $B_N^i$ per coordinate. The output
   reports the bit length of $|b|$. The `--details` option
   emits one JSON object per case with the basis, the output
   $a$ and the full array of digits $z$ starting at $h$.

The [second verifier](verify_witness.py) recovers $R_N$
by moving first vertically and then horizontally, computes
determinants by fraction-free elimination, and checks the
integer outputs and the two basis bounds in all 13 cases.
Only the first script verifies the individual digit arrays.

For example, at $n=2$ in (22) the integer vector
$$
           (-132839360625,-121676283885,-111451289666)
$$
reduces to $(0,0,1)$ modulo three. Its first coordinate alone
witnesses (22), with $R_8$ and $\epsilon$ reproducible from
(2) and (8).

**Evidence label.** These are finite certificates for the
displayed instances. They exercise a construction of
approximants, with no search over candidate minimal
polynomials. None is needed as an input to the unbounded
theorems, and no inference from the trend of the margins
enters the proofs.
