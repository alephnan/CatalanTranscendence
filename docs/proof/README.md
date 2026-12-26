# The transcendence of Catalan's constant

[Open the 25-page proof](Catalan-transcendence.pdf) · [LaTeX source](proof.tex) · [Vector figures](figures.py) · [Lean declarations](../../approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/CatalanTranscendence.lean)

The main argument on pages 2–10 uses a polynomial transfer theorem for periods. The appendix deduces transfer from a finite rigidity theorem and outlines the underlying estimates. Those estimates are cited results with formal proofs in the pinned OpenAI sources. The paper explains the deduction for Catalan's constant. It does not rederive every upstream theorem.

Page 11 gives a consequence for the dilogarithm. Pages 12–19 explain the transfer theorem. Pages 20–22 apply a further theorem about curve periods to rational and polynomial approximation. Each of the eleven principal statements on page 23 and the six [approximation statements](../../approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Approximation.lean) on pages 21–22 links to its Lean declaration. Private links require repository access. Pages 24–25 describe the checks, limits and attribution. The [review record](../reviews/2026-12-25-catalan.md) identifies all three PRs by their reviewed and merged revisions.

## Build the note

The Linux build used Python 3.12.14, ReportLab 4.4.9, pypdf 6.21.4, pdfTeX 1.40.26 from TeX Live 2025/dev on Debian and DejaVu fonts in `/usr/share/fonts/truetype/dejavu`. The LaTeX preamble lists the packages, including Palatino, Helvetica, Latin Modern, microtype, mathtools, hyperref and bookmark. The [builder](build.py) generates both diagrams and runs pdfLaTeX twice with shell escape disabled. It checks the section destinations and internal links, counts the theorem links and rejects an unresolved proof revision.

From the repository root with these dependencies available, run

```sh
python3 -B docs/proof/build.py --check
```

This compares the new PDF byte for byte with the tracked file. Different fonts or TeX releases can change the bytes. To produce a separate copy for inspection, use a new file name.

```sh
python3 -B docs/proof/build.py --output /tmp/Catalan-reading-copy.pdf
```

The PDF builder also checks the example on page 20 with exact rational arithmetic on two consecutive partial sums. The [Lean illustration](../../approaches/periods/work/PER-proposal-alephnan-20261226-approximation/NearFraction.lean) proves the weaker displayed bounds with integer divisions. The [Lean reproduction procedure](../../approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md), [recorded proof checks](../../approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/receipt.txt) and [additional application](../../approaches/periods/work/PER-proposal-alephnan-20261226-approximation/replay.md) are separate. Rebuilding the note does not run Lean.
