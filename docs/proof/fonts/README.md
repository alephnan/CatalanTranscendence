# Fonts for the illustrated proof

The five font files are unchanged from the following revisions. Each family has its own SIL Open Font License 1.1 notice. The copies here preserve the license text and omit trailing whitespace.

| Family | Files in this edition | Source | License |
| --- | --- | --- | --- |
| Instrument Sans 1.000 | Semibold | [Instrument, OpenType](https://github.com/Instrument/instrument-sans/tree/7fa22308a3d0c94ee2b3cd537a1196b65db34a3e/fonts/otf) | [Instrument Sans license](InstrumentSans-OFL.txt) |
| Source Sans 3.052 | Regular, italic and semibold | [Adobe, OpenType](https://github.com/adobe-fonts/source-sans/tree/6ff242b93a9b863cbe55a27630e0d2d26bcc11de/OTF) | [Source Sans license](SourceSans3-OFL.txt) |
| JetBrains Mono 2.305 | Regular | [JetBrains, TrueType](https://github.com/JetBrains/JetBrainsMono/tree/19371302b95d218af43299bce79ddbddd0bc364d/fonts/ttf) | [JetBrains Mono license](JetBrainsMono-OFL.txt) |

## Design credits

- **Instrument Sans** was designed by Rodrigo Fuenzalida with direction from Jordan Egstad. [Instrument’s acknowledgements](https://github.com/Instrument/instrument-sans/blob/7fa22308a3d0c94ee2b3cd537a1196b65db34a3e/README.md#acknowledgements)
- **Source Sans** was designed by Paul D. Hunt for Adobe. [Adobe’s project](https://github.com/adobe-fonts/source-sans/tree/6ff242b93a9b863cbe55a27630e0d2d26bcc11de)
- **JetBrains Mono** was designed by Philipp Nurullin, with Konstantin Bulenkov as team lead. [JetBrains credits](https://github.com/JetBrains/JetBrainsMono/blob/19371302b95d218af43299bce79ddbddd0bc364d/README.md#credits)
- **Latin Modern Math** was developed by Bogusław Jackowski, Piotr Strzelczyk and Piotr Pianowski on behalf of TeX user groups. [GUST project and license](https://www.gust.org.pl/projects/e-foundry/lm-math)

XeLaTeX reads the five text fonts from this directory and finds Latin Modern Math in the TeX installation. The PDF embeds subsets of all six faces. Keep the five supplied files and their OFL notices with the LaTeX source.
