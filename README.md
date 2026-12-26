# TriforceOne

A geometric OpenType font by Arturo Nachtigall. The glyphs use six points on an equilateral triangle.

![TriforceOne Regular spelling TriforceOne in ivory outlines above green numerals 0–9](docs/specimen.png)

[Download TriforceOne Regular](TriforceOne-Regular.otf?raw=1) · [View the full-size glyph chart](docs/glyphs.png)

## License — CC BY-NC 4.0

Copyright © 2026 Arturo Nachtigall.

Except where otherwise noted, the original material in this repository is licensed under the [Creative Commons Attribution-NonCommercial 4.0 International License](https://creativecommons.org/licenses/by-nc/4.0/). This includes the font, SVG artwork, glyph atlas, documentation and project scripts. See [LICENSE](LICENSE) for the full terms.

You may share and adapt the work for noncommercial purposes. When sharing, credit the creator, link to the license and indicate any changes. Commercial use requires separate permission unless otherwise allowed by law.

Suggested credit for the original work

> [TriforceOne](https://github.com/troykyo/TriforceFont) by Arturo Nachtigall, licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## Character set

TriforceOne includes all 95 printable ASCII characters, the euro sign (€), the Command symbol (⌘) and a triangular fallback glyph. Lowercase letters share their uppercase forms.

[![All 98 TriforceOne glyphs labeled by character and grouped into letters, numerals and symbols](docs/glyphs.png)](docs/glyphs.png)

## Explore the project

- [TriforceOne Regular](TriforceOne-Regular.otf) is the compiled font.
- [SVG](SVG/) contains the editable source artwork.
- [Glyph atlas](UnusedGlyphs/README.md) covers the assigned artwork and unused designs. Download [index.html](UnusedGlyphs/index.html) and open it locally to browse the interactive guide.

## Build

From the repository root with FontForge installed, run `fontforge -lang=py -script build_triforce_font.py`.
