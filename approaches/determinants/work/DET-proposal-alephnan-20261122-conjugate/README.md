# Three finite conjugate tests for the September determinant

**DET-proposal-alephnan-20261122-conjugate · Archival submission.** This package preserves three primitive polynomials for the mixed-moment determinant in OpenAI's September 24, 2026 manuscript. Its dimensions and shifts are $(n,b,q,g,h)=(48,7,4,4,2)N$. The later prime-index construction uses different parameters. The question here is whether any of these three polynomials can make the quadratic resultant test small for a reflected argument $r-G$.

## Finite certificate

For $N=1,2,3$, the coefficient archive stores the integers of $P_N$ in ascending powers, their positive leading sign, the signed rational multiplier taking the raw determinant to the primitive polynomial, the exact coefficient height, and the exact coefficient $\ell^1$ norm. The replay checks content one. Each triple $(l,u,e)$ in the table gives the rational interval $[l2^e,u2^e]$ for $P_N(G)$. All three upper endpoints are negative. [Coefficient archive](polynomials.json.gz) · [Signed intervals and trace certificates](certificate.json)

| $N$ | Degree | Height bits | $\ell^1$ bits | $(l,u,e)$ for $P_N(G)$ | $\lfloor\log_2(\lVert P_N\rVert_1\lvert P_N(G)\rvert)\rfloor$ |
| ---: | ---: | ---: | ---: | --- | ---: |
| 1 | 44 | 6,666 | 6,669 | $(-216711244719444,-216711244719443,-448)$ | 6,268 |
| 2 | 88 | 27,523 | 27,527 | $(-255887329718336,-255887329718335,-1085)$ | 26,489 |
| 3 | 132 | 62,886 | 62,890 | $(-265094848802570,-265094848802569,-1633)$ | 61,304 |

Write $r=h/d$ in lowest terms with $d>0$, and write $m=\deg P_N$. The interval and Farey checks in the replay cover all rational traces with $d\le 2^{512}$ for these three frozen polynomials. The unweighted product $\lvert P_N(G)P_N(r-G)\rvert$ exceeds one for $d\le 2^{64N}$. The second check gives $2^{64Nm}\lvert P_N(G)P_N(r-G)\rvert>1$ throughout the larger denominator range. Together they give
\[
d^m\lvert P_N(G)P_N(r-G)\rvert>1\qquad(1\le d\le 2^{512}).
\]
For a hypothetical quadratic minimal polynomial with positive leading coefficient $a$, the reduced trace denominator divides $a$. At $N=1$, a particular trace of denominator $2^{384}$ has an unweighted product of binary log floor $-801$, whereas its product weighted by $d^m$ has binary log floor $16{,}095$. [Trace cover](traces.py) · [Regression tests](test_conjugate.py)

## Source and checks

The manuscript gives the real moment recurrences in equations (9)–(17), the $48N$ construction, and a mod-101 check in Table 1. The replay recovers the three published pivot products $27,50,74$. For each index it independently evaluates the source matrix at $-3,1/2,2$ modulo $65537$ and $1000003$ and compares with the saved polynomial after applying its recorded multiplier. These 18 modular comparisons supplement the frozen coefficient data. [Pinned September manuscript](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) · [Matrix construction](pencil.py) · [Modular comparisons](checks.py)

ENC-0001 supplies the outward enclosure of the real alternating odd-square sum. DET-0001 supplies the nonzero integer resultant and its factor $a^m$ for a primitive quadratic. The original checkout was at 7d7efc9b1e7bb08e15e57c9d99a893047508739b. Later prime-index degree and conjugate estimates in #17, #28, #31 and #43 belong to their specified pencils. [ENC-0001](https://github.com/alephnan/CatalanTranscendence/blob/7d7efc9b1e7bb08e15e57c9d99a893047508739b/approaches/enclosures/README.md) · [DET-0001](https://github.com/alephnan/CatalanTranscendence/blob/7d7efc9b1e7bb08e15e57c9d99a893047508739b/approaches/determinants/README.md) · [Prime-index comparison](https://github.com/alephnan/CatalanTranscendence/pull/17)

Run the following commands from the repository root with Python 3.10 or later. The default replay recomputes the certificate from the frozen coefficient archive. Exact coefficient reconstruction is a separate optional operation described by the program's --rebuild option.

~~~sh
python -B scripts/verify.py
python -B -m unittest discover -s approaches/determinants/work/DET-proposal-alephnan-20261122-conjugate -p test_conjugate.py -v
python -B approaches/determinants/work/DET-proposal-alephnan-20261122-conjugate/replay.py
~~~

The archival check reproduced the three signed intervals, the bounded trace covers and the saved certificate. All ten package tests passed on Windows with Python 3.12.2. The default replay verifies several determinants modulo two primes at each index. Full coefficient reconstruction at all three indices and a formal proof audit fall outside this archival check.

## Provenance and remaining question

Rafael Guevara directed the project and requested recovery of the historical work. OpenAI Codex prepared the original computational files and assisted with the archival review. Exact model and effort were not exposed. The ten original files were untracked in their source checkout. Together they have Git tree **c3730ba4e0a8cc436827fc85b977ac95c40c32d9**, including the 1,600,248-byte coefficient blob **2001b484f84aad336c0e01be70dc8d19bf1deca7**. This provenance note is the addition made for archival submission.

**Open.** A quadratic exclusion would require control at the actual second conjugate along a suitable unbounded sequence, as well as nonzero evaluations with the right primitive normalization. The three finite tests leave that question open. The proposed registry entry is a finite certificate for the September design, with the original source and earlier determinant work credited separately.
