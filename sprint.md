# Sprint and pause plan

**Status:** Paused as of 2026-11-09. No active sprint is in progress.

## Completed local work to review on resume

- Triangle-grid snapping and SVG comparison preview.
- A second font output with proportional advances and balanced side bearings.
- Updates to the FontForge build script and a working build plan.

This work was already present in the local working tree when the project was
paused. Review and preserve it before changing or cleaning the tree.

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
