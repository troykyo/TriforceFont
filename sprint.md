# Sprint and pause plan

**Status:** Paused as of 2026-11-09. No active sprint is in progress.

## Pre-existing local work to review on resume

These changes were in the working tree when the project was paused and are
listed here for recovery and review. Their presence does not mean they have
been accepted as a release:

- `build_triforce_font.py` is modified to generate two font variants and use
  balanced 50-unit side bearings for the Kerned-named variant.
- `TriforceOne-Regular.otf` is modified, and
  `TriforceOneKerned-Regular.otf` is a new local output.
- `snap_glyphs.py` is a new script. It creates `SVG-snapped/` with 51 snapped
  glyph SVGs and generates the comparison preview.
- `glyph-grid-comparison.svg` and `glyph-grid-comparison.png` are local
  comparison previews.
- `plan.md` documents the snapping and font-build requirements.
- The original `SVG/carrot.svg` is deleted and `SVG/caret.svg` is added; check
  this symbol-file change before deciding whether to keep it.
- `TUe  PowerPoint Presentation.key` is a new local presentation file.
- `.DS_Store` is modified.

Review these items and preserve any wanted work before changing or cleaning the
working tree. Generated font files and previews should be checked against the
source artwork and build plan before release.

## Suggested next sprint

1. Review local changes and decide which generated assets belong in version
   control; retain the original SVGs as the artwork source.
2. Rebuild both font variants from the snapped SVGs and verify glyph coverage,
   space metrics, advances, and FontForge validation output.
3. Decide the target language and diacritic coverage, then create or approve
   matching accent and accented-letter artwork.
4. If contextual alternates remain desired, design specific alternate glyphs
   and substitution rules, implement an OpenType `calt` feature, and test it in
   representative text-layout applications.
5. Update the documentation and release artifacts after the scope is verified.

## Resume condition

The project remains on ice until work is deliberately resumed. There is no
deadline or active delivery commitment recorded here.
