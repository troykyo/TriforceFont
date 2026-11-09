# Project state

**Status:** Paused as of 2026-11-09.

## Current project

TriforceFont builds OpenType fonts from stroke-based SVG glyph artwork using
FontForge and Python. The committed baseline contains the original glyph set
and a Regular font. The current working tree also contains a snapping script,
snapped SVGs, a comparison preview, an updated font builder, and a second
proportional-spacing font variant. These newer artifacts are present locally
but were not part of the last commit when this state was recorded.

The working tree had pre-existing edits and untracked files at pause time. See
`git status` before resuming so that existing local work is preserved.

## Implemented in the local working tree

- `snap_glyphs.py` copies SVG geometry into `SVG-snapped/`, snapping vertices
  to the six nodes of an equilateral-triangle grid, and creates a comparison
  SVG preview.
- `build_triforce_font.py` imports digit, Latin letter, and mapped symbol SVGs,
  expands strokes into outlines, and generates Regular and Kerned-named font
  variants. The Kerned variant uses balanced side bearings; it does not add
  pair kerning.
- The generator currently uses uppercase artwork for lowercase letters.
  It does not yet map accented characters or define OpenType contextual
  alternates (`calt`).

## Known verification

The earlier `plan.md` records successful FontForge validation of the two
snapped font outputs on 2026-10-13. That verification predates the present
pause and should be repeated after any further changes. No new build or
validation was run while preparing this state note.

## Resume point

Review the working tree, confirm the desired glyph coverage and artwork, then
run the documented snapping and FontForge build commands. Validate generated
fonts before treating them as a release. See `sprint.md` for the suggested
next work.
