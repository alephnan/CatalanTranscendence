# The transcendence of Catalan's constant

[Open the paper](Catalan-transcendence.pdf) · [Manuscript](proof.tex) · [Author, date and version](edition.tex) · [Figures](figures.tex) · [Typography](layout.tex)

For the maintained sources, see the [Lean file guide](../../lean/README.md) and [current proof guide](../fixed-loop.md). The paper’s pinned links and verification figures describe the edition cited in the manuscript. The maintained code now proves [transcendence of π](../lindemann.md), the [dilogarithm evaluations](../../lean/WeightTwo/Dilogarithm.lean) and the [derivation lemma](../../lean/WeightTwo/Derivation.lean) using Mathlib alone.

## How to cite the work

Cite Rafael Guevara, *The transcendence of Catalan’s constant*, with the version and date on the title page. For the mathematical argument, also credit [Aravind Karthigeyan](https://github.com/aravindkarthigeyan/catalan-transcendence/tree/875dbf5d0a8af928acdc4b7a1ef16be962d6f356) for the proof over the rationals, the period blocks and the parity argument, and [OpenAI](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) for the period and approximation theorems. Pages 25–26 describe the sources, other authors’ results, verification tools and AI assistance.

The optional [BibTeX file](references.bib) contains 19 references for reuse. It includes OpenAI’s preprint entries with pinned links and the mathlib Community’s citation. Use `hyperref` for the links. The paper itself uses direct links and compiles without a BibTeX pass.

## Revise the paper

Keep the four TeX files and the [fonts directory](fonts/README.md) together. Set **`proof.tex` as the main document** and **XeLaTeX as the compiler**. In Overleaf you can upload the source ZIP as a new project and select those settings. For a local build with a full TeX Live installation, run these commands from the directory containing the manuscript.

```sh
xelatex -no-shell-escape -halt-on-error proof.tex
xelatex -no-shell-escape -halt-on-error proof.tex
```

The second pass resolves page and equation references in `proof.pdf`. The four figures are native TikZ. You can edit them without an external drawing program. Regular editing requires only TeX.

For each revision, update `\PaperVersion` and `\PaperDate` in [edition.tex](edition.tex). Use a numeric version and a day, full English month and year. The title page, running text, final citation and PDF metadata share these fields. Each `\sectionpage` starts a new page. Check the page breaks after editing.

## Check or share a revision

The optional [builder](build.py) runs XeLaTeX twice in a temporary directory. It checks the edition on every page, PDF metadata, section positions, internal links, 98 pinned Lean files, 17 theorem links and the rational bounds in the example on page 20. Use new output names. The archive includes the compiled PDF, sources, fonts, licenses and build tool.

```sh
python3 -B build.py --check
python3 -B build.py --output revision.pdf --source-zip revision.zip
```

The first command compares the rebuild byte for byte with `Catalan-transcendence.pdf`. The reference environment used Python 3.12.14, pypdf 6.21.4, XeTeX 0.999996 and xdvipdfmx 20240305 from TeX Live 2025/dev on Debian. The builder sets the PDF timestamp to the paper date at midnight UTC. Other software versions can change the bytes.

## Scope

Pages 2–10 prove the theorem using polynomial transfer. Page 11 gives two dilogarithm identities. Pages 12–19 derive transfer from finite rigidity and outline the deeper estimates. Pages 20–22 treat approximation separately. Pages 23–24 identify the formal statements and checks. The [Lean replay](https://github.com/alephnan/CatalanTranscendence/blob/c3e3f0c123f2e5ba6c215ac8fb819fdca48aa0b3/approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md) and [approximation checks](https://github.com/alephnan/CatalanTranscendence/blob/a52d0c84638d47e8d4e77162ba2ff784de14c533/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/replay.md) run separately and require repository access.
