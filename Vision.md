# Vision

TriforceFont is a distinctive, usable typeface built from the project's
equilateral-triangle glyph artwork. The source SVGs remain the editable source
of truth, and repeatable scripts turn that artwork into installable OpenType
fonts.

## Product direction

- Preserve the recognizable geometric character of the original alphabet.
- Make font builds reproducible from tracked source artwork.
- Offer useful spacing choices while keeping each font's metrics deliberate.
- Grow character coverage thoughtfully, including diacritics and language
  support when matching artwork is available.
- Use OpenType features, including contextual alternates, only where designed
  glyph variants improve real text setting and can be tested in applications.

## Current boundary

The current generator covers digits, A–Z, lowercase mapped to uppercase
artwork, and selected punctuation. Accented letters and contextual alternate
rules have been discussed as future possibilities, but are not implemented.
The existing "Kerned" variant uses proportional widths and balanced side
bearings; it currently has no pair-kerning data.

## Quality bar

Keep original artwork intact, document generated artifacts and build steps,
preserve intentional font metrics, and validate character coverage and output
font tables before publishing a release.
