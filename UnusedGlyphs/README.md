# TriforceOne glyph atlas

© 2026 Arturo Nachtigall · [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) · [Full terms](../LICENSE)

Open **index.html** in a browser. The top section displays the assigned artwork, with both letter cases on one card. Select a drawing to download its original SVG. The filters below apply only to unused designs. It works offline and includes all candidate artwork. Choose **One per rotation / reflection group** for a first pass through 101 groups, then open a glyph to see its relatives. A code such as L012 links to an available design. A name such as period or E refers to a source file in the font. Use the SVG folder for individual editable files. Keep the ID when noting favorites.

## Scope

This snapshot uses the local artwork including the mirrored comma, revised 3 and 5, diamond plus, exchanged brackets, new question mark, Command, Euro and triangular fallback. Lowercase repeats uppercase and space has no drawing.

| Construction | Possible | Assigned | Available |
|---|---:|---:|---:|
| Nonempty subsets of nine edges | 511 | 61 | 450 |
| Nonempty fills inside the full frame | 15 | 10 | 5 |
| Total | 526 | 71 | 455 |

Every line drawing uses the six fixed nodes with 10-unit strokes. Collinear edges are joined. Fill designs retain the full outlined frame. An empty frame with all internal edges is Command. Mixed arbitrary fills and partial frames, new nodes and different weights are outside the current system.

## Matching

The 12 visual families use connected components, branches and enclosed regions. Within each family, a group contains available rotations in 120-degree steps and reflections of the same construction. A group ID is the smallest numeric mask across all six transformations, which can itself be assigned. The symmetry filter tests the upright vertical axis.

Gold dots flag 11 candidates that repeat an assigned line shape after translation. The other 444 have no such match to assigned artwork. Some candidates resemble one another. Test at the target size before assigning a character. This is a geometric comparison, not a font validation report.

## Regeneration

The catalog.json file lists the grid, assignments, families, related artwork and candidate SVGs. Run python3 generate.py using a clean copy of this folder beside the project’s SVG directory and build_triforce_font.py. Keep template.html next to the script. It expects the current SVG line and numeral polygon formats. Generated files may be overwritten, so keep edits separately and start with an empty output SVG subfolder when refreshing.

The atlas uses green #54D5A0, gold #B99F65 and ivory #FAF7DC from [Nintendo’s Tears of the Kingdom site](https://www.nintendo.com/jp/zelda/totk/) with darker green shades for contrast. The downloadable outlines retain their original colors.
