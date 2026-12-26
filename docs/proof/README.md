# The transcendence of Catalan's constant

[Open the paper](Catalan-transcendence.pdf) · [Manuscript](proof.tex) · [Author, date and version](edition.tex) · [Figures](figures.tex) · [Typography](layout.tex)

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

Pages 2–10 prove the theorem using polynomial transfer. Page 11 gives two dilogarithm identities. Pages 12–19 derive transfer from finite rigidity and outline the deeper estimates. Pages 20–22 treat approximation separately. Pages 23–25 identify the formal statements, checks and sources. The [Lean replay](https://github.com/alephnan/CatalanTranscendence/blob/c3e3f0c123f2e5ba6c215ac8fb819fdca48aa0b3/approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md) and [approximation checks](https://github.com/alephnan/CatalanTranscendence/blob/a52d0c84638d47e8d4e77162ba2ff784de14c533/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/replay.md) run separately and require repository access.
