import os
import sys

import fontforge


SVG_DIR = "/Users/troykyo/Github/TriforceFont/SVG"
OUTPUT_OTF = "TriforceOne-Regular.otf"


def build_font(svg_dir=SVG_DIR, output_path=OUTPUT_OTF):
    if not os.path.isdir(svg_dir):
        raise FileNotFoundError(f"SVG directory not found: {svg_dir}")

    f = fontforge.font()
    f.fontname = "TriforceOne"
    f.familyname = "TriforceOne"
    f.fullname = "TriforceOne Regular"
    f.weight = "Regular"
    f.em = 1000
    f.ascent = 800
    f.descent = 200

    # Source SVGs are stroke-based centerlines; expand them into closed outlines.
    stroke_width = 10

    imported = []
    missing = []

    def import_svg(codepoint, glyph_name, svg_filename):
        path = os.path.join(svg_dir, svg_filename)
        if not os.path.exists(path):
            missing.append(svg_filename)
            return False

        g = f.createChar(codepoint, glyph_name)
        g.importOutlines(path)

        # Convert open polylines/lines into glyph outlines.
        g.stroke("circular", stroke_width)
        g.correctDirection()
        try:
            g.removeOverlap()
        except Exception:
            # Some glyphs may trigger internal overlap warnings but still remain usable.
            pass
        g.simplify()
        g.round()

        imported.append((glyph_name, svg_filename, codepoint))
        return True

    # Space (no SVG)
    space = f.createChar(0x0020, "space")
    space.width = 350

    # Digits available in source (1-9). 0 is currently missing.
    digit_names = {
        "0.svg": ("zero", 0x0030),
        "1.svg": ("one", 0x0031),
        "2.svg": ("two", 0x0032),
        "3.svg": ("three", 0x0033),
        "4.svg": ("four", 0x0034),
        "5.svg": ("five", 0x0035),
        "6.svg": ("six", 0x0036),
        "7.svg": ("seven", 0x0037),
        "8.svg": ("eight", 0x0038),
        "9.svg": ("nine", 0x0039),
    }
    for svg_filename, (glyph_name, codepoint) in digit_names.items():
        import_svg(codepoint, glyph_name, svg_filename)

    # Uppercase A-Z (source files are named A.svg .. Z.svg)
    for cp in range(ord("A"), ord("Z") + 1):
        ch = chr(cp)
        import_svg(cp, ch, f"{ch}.svg")

    # Lowercase: reuse uppercase artwork when lowercase SVGs are not present.
    for cp in range(ord("a"), ord("z") + 1):
        ch = chr(cp)
        upper = ch.upper()
        import_svg(cp, ch, f"{upper}.svg")

    # Available punctuation/symbols with source filename aliases.
    symbol_map = {
        "exclamation.svg": ("exclam", 0x0021),
        "hash.svg": ("numbersign", 0x0023),
        "percentage.svg": ("percent", 0x0025),
        "and.svg": ("ampersand", 0x0026),
        "multiply.svg": ("asterisk", 0x002A),
        "plus.svg": ("plus", 0x002B),
        "minus.svg": ("hyphen", 0x002D),
        "divide.svg": ("slash", 0x002F),
        "equals.svg": ("equal", 0x003D),
        "question.svg": ("question", 0x003F),
        "at.svg": ("at", 0x0040),
        "leftbracket.svg": ("bracketleft", 0x005B),
        "pipe.svg": ("bar", 0x007C),
        "rightbracket.svg": ("bracketright", 0x005D),
        "carrot.svg": ("asciicircum", 0x005E),  # source filename typo; maps to '^'
    }
    for svg_filename, (glyph_name, codepoint) in symbol_map.items():
        import_svg(codepoint, glyph_name, svg_filename)

    # Auto-sidebearings across imported glyphs.
    try:
        f.autoWidth(50, 50)
    except Exception:
        pass
    space.width = 350

    output_abspath = os.path.abspath(output_path)
    f.generate(output_abspath)

    print(f"Generated: {output_abspath}")
    print(f"Imported glyphs: {len(imported)}")
    if missing:
        print("Missing source SVGs (not imported):")
        for name in sorted(set(missing)):
            print(f"  - {name}")


if __name__ == "__main__":
    svg_dir = sys.argv[1] if len(sys.argv) > 1 else SVG_DIR
    output_path = sys.argv[2] if len(sys.argv) > 2 else OUTPUT_OTF
    build_font(svg_dir=svg_dir, output_path=output_path)
