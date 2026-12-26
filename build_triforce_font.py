import os
import sys
import xml.etree.ElementTree as ET

import fontforge


SVG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SVG")
OUTPUT_OTF = "TriforceOne-Regular.otf"


def import_numeral(glyph, path, ascent):
    """Union the four stroked faces and their black interiors on the 1000-unit grid."""
    root = ET.parse(path).getroot()
    faces = root.findall("{http://www.w3.org/2000/svg}polygon")
    if len(faces) != 4 or root.get("viewBox") != "0 0 1000 1000":
        raise ValueError(f"Expected four triangular faces on the numeral grid in {path}")

    # Shared edges can confuse FontForge's overlap removal. The union is
    # the expanded outer triangle minus the inset of each unfilled face.
    def offset_triangle(points, distance):
        # Scaling about the centroid offsets all sides of an equilateral
        # triangle equally. Its inradius is one third of its height.
        cx = sum(x for x, y in points) / 3
        cy = sum(y for x, y in points) / 3
        height = max(y for x, y in points) - min(y for x, y in points)
        scale = 1 + 3 * distance / height
        contour = fontforge.contour()
        for x, y in points:
            contour += fontforge.point(cx + scale * (x - cx), ascent - cy - scale * (y - cy))
        contour.closed = True
        return contour

    vertices = set()
    outlines = fontforge.layer()
    half_width = float(faces[0].attrib["stroke-width"]) / 2
    for face in faces:
        points = [tuple(map(float, pair.split(","))) for pair in face.attrib["points"].split()]
        if (len(points) != 3 or face.get("fill") not in ("none", "#000000")
                or float(face.attrib["stroke-width"]) != 2 * half_width):
            raise ValueError(f"Invalid numeral face in {path}")
        vertices.update(points)
        if face.get("fill") == "none":
            outlines += offset_triangle(points, -half_width)

    apex = min(vertices, key=lambda point: point[1])
    outlines += offset_triangle([apex, min(vertices), max(vertices)], half_width)
    glyph.foreground = outlines
    glyph.round()
    glyph.correctDirection()
    glyph.width = 1000


def build_font(svg_dir=SVG_DIR, output_path=OUTPUT_OTF):
    if not os.path.isdir(svg_dir):
        raise FileNotFoundError(f"SVG directory not found: {svg_dir}")

    f = fontforge.font()
    f.fontname = "TriforceOne"
    f.familyname = "TriforceOne"
    f.fullname = "TriforceOne Regular"
    f.weight = "Regular"
    f.copyright = "Copyright (c) 2026 Arturo Nachtigall"
    f.appendSFNTName("English (US)", "License",
                     "Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)")
    f.appendSFNTName("English (US)", "License URL", "https://creativecommons.org/licenses/by-nc/4.0/")
    f.em = 1000
    f.ascent = 800
    f.descent = 200

    # Source SVGs are stroke-based centerlines; expand them into closed outlines.
    stroke_width = 10

    imported = []
    missing = []

    def import_svg(codepoint, glyph_name, svg_filename, numeral=False):
        path = os.path.join(svg_dir, svg_filename)
        if not os.path.exists(path):
            missing.append(svg_filename)
            return False

        g = f.createChar(codepoint, glyph_name)
        if numeral:
            import_numeral(g, path, f.ascent)
            imported.append((glyph_name, svg_filename, codepoint))
            return True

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

    # Unencoded fallback at glyph index zero.
    import_svg(-1, ".notdef", "notdef.svg")

    # Space (no SVG)
    space = f.createChar(0x0020, "space")
    space.width = 350

    # Filled numerals use a separate polygon importer.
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
        import_svg(codepoint, glyph_name, svg_filename, numeral=True)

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
        "command.svg": ("uni2318", 0x2318),  # ⌘ Command
        "euro.svg": ("Euro", 0x20AC),
        "quotedbl.svg": ("quotedbl", 0x0022),
        "dollar.svg": ("dollar", 0x0024),
        "quotesingle.svg": ("quotesingle", 0x0027),
        "parenleft.svg": ("parenleft", 0x0028),
        "parenright.svg": ("parenright", 0x0029),
        "comma.svg": ("comma", 0x002C),
        "period.svg": ("period", 0x002E),
        "colon.svg": ("colon", 0x003A),
        "semicolon.svg": ("semicolon", 0x003B),
        "less.svg": ("less", 0x003C),
        "greater.svg": ("greater", 0x003E),
        "backslash.svg": ("backslash", 0x005C),
        "underscore.svg": ("underscore", 0x005F),
        "grave.svg": ("grave", 0x0060),
        "braceleft.svg": ("braceleft", 0x007B),
        "braceright.svg": ("braceright", 0x007D),
        "asciitilde.svg": ("asciitilde", 0x007E),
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

    f[".notdef"].width = 1000
    for symbol in ("uni2318", "Euro"):
        if symbol in f:
            f[symbol].width = 1000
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
