# Third-party sources and licenses

The [MIT license](LICENSE) applies to original project material. The sources below retain their own terms. See [contributors](CONTRIBUTORS.md) for mathematical roles and [the bibliography](BIBLIOGRAPHY.md) for related work.

## Material included here

**OpenAI.** The following excerpts and adaptations use the [Apache License 2.0](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/OPENAI-LICENSE.txt). Keep the license and the source notices with copies of either adaptation.

| File in this repository | Source and change |
| --- | --- |
| [PR 190, Statement.lean](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/lean/CatalanVelocityOAI/Statement.lean#L38) | Repeats the three fields and theorem statement from OpenAI’s [Velocity.lean, lines 82–92](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean#L82-L92) under local names, with narrower imports. [Upstream license](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/LICENSE) |
| [PR 198, Approximation.lean](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Approximation.lean#L14) | Adapts the one-variable and simultaneous proofs from OpenAI’s [ApproximationAndSubspace.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean) to the explicit Catalan series, real period field and coefficient height. [Upstream license](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/LICENSE) |

**Fonts.** The [font credits and sources](docs/proof/fonts/README.md) identify the designers, versions and notices for Instrument Sans, Source Sans 3 and JetBrains Mono. The editable project includes the unmodified font files and all three SIL Open Font License 1.1 notices. XeLaTeX embeds subsets in the PDF and obtains Latin Modern Math from TeX.

## Mathematical inputs downloaded for a build

- [Aravind Karthigeyan’s development](https://github.com/aravindkarthigeyan/catalan-transcendence/tree/875dbf5d0a8af928acdc4b7a1ef16be962d6f356) supplies the Catalan modules. The proof uses his matrices and displacement. In particular [Periods.lean](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/FixedLoop/Periods.lean#L68) reuses the setup and transfer steps of [his proof](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Comparison.lean#L135-L145). The build fetches his modules separately. The [license in his OAI subdirectory](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/OAI/LICENSE) covers the OpenAI material there.
- The build takes the general theorems directly from [OpenAI’s Lean library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean), licensed under [Apache 2.0](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/LICENSE). The [input check](approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/proof_inputs.py) compares overlapping files between the two repositories.
- [The mathlib Community, *The Lean Mathematical Library*, CPP 2020](https://doi.org/10.1145/3372885.3373824) provides the mathematical definitions and library theorems. See its [citation](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/CITATION.md) and [license](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/LICENSE). The source build also uses Aesop, Batteries, Qq, Plausible, ImportGraph, ProofWidgets and LeanSearchClient. The [manifest](approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/pins.json) identifies their repositories and revisions.

## Verification and typesetting

These projects supply tools. Their developers are credited for the tools, without any implication that they reviewed the paper.

| Project | Contribution |
| --- | --- |
| [Lean 4](https://github.com/leanprover/lean4/tree/5045d0056413266e57c625dcd7c365b10e377c52) | Leonardo de Moura, Sebastian Ullrich and the Lean team and contributors. The verification uses Kim Morrison’s [kernel replay implementation](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean). |
| [Lean4Lean](https://github.com/digama0/lean4lean/tree/0985461090fdbfc0d69aaf3454bbf9fc25679431) | Mario Carneiro and contributors. A second implementation of the kernel in Lean, derived from the C++ implementation. |
| [Comparator](https://github.com/leanprover/comparator/tree/d03acab154d269c06e60e4de7e4cc85deebff94b) and [lean4export](https://github.com/leanprover/lean4export/tree/076e8e57707e813375e8f9da8bf989799ace9680) | Henrik Böving, Lean FRO and contributors. Statement comparison and export of proof terms for checking. |
| [nanoda](https://github.com/ammkrn/nanoda_lib/tree/7aa17cf6d5aca6a298db935f5a317076db2d1e25) | Chris Bailey and contributors. Rust checker for the exported declarations. |
| [Landrun](https://github.com/Zouuup/landrun/tree/69e763080fda1da648f19f3c427fa9321f532e7b) | Armin Ranjbar and contributors. The [run record](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/comparator/receipt.txt) explains the host’s Landlock limitation and the separate Bubblewrap and seccomp restrictions. |
| XeLaTeX and PGF/TikZ | The LaTeX, XeTeX and TeX Live communities supply the typesetting system. Till Tantau and the PGF/TikZ contributors supply the drawing system. |
| [pypdf](https://github.com/py-pdf/pypdf) | Mathieu Fenniak and contributors. The [builder](docs/proof/build.py) uses pypdf to check metadata, text and links. |

The checkers and external libraries are separate downloads. See the [main replay](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md), [Rust build](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/rust/build.sh) and [Comparator build](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/comparator/build.sh) for the source pins and procedures.
