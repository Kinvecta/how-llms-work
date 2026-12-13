"""Convert CFF-flavored OTF to TrueType-outline TTF (after fontTools Snippets/otf2ttf.py).

Keeps glyph advances, cmap, GSUB/GPOS and the PostScript name; sets the family
name to "<family> TT" so it can sit beside the system OTFs without clashing.
usage: python3 -I otf2ttf.py <in.otf> <out.ttf>
"""
import sys

from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable

MAX_ERR = 1.0  # font units (upm 2048)


def to_quadratic(glyph_set):
    out = {}
    for name in glyph_set:
        tt_pen = TTGlyphPen(None)
        glyph_set[name].draw(Cu2QuPen(tt_pen, MAX_ERR, reverse_direction=True))
        out[name] = tt_pen.glyph()
    return out


def convert(src, dst):
    f = TTFont(src)
    assert f.sfntVersion == "OTTO" and "CFF " in f
    order = f.getGlyphOrder()
    f["loca"] = newTable("loca")
    f["glyf"] = glyf = newTable("glyf")
    glyf.glyphOrder = order
    glyf.glyphs = to_quadratic(f.getGlyphSet())
    del f["CFF "]
    if "VORG" in f:
        del f["VORG"]
    glyf.compile(f)
    hmtx = f["hmtx"]
    for name, g in glyf.glyphs.items():
        if hasattr(g, "xMin"):
            hmtx[name] = (hmtx[name][0], g.xMin)
    f["maxp"] = maxp = newTable("maxp")
    maxp.tableVersion = 0x00010000
    for attr in ("maxZones",):
        setattr(maxp, attr, 1)
    for attr in ("maxTwilightPoints", "maxStorage", "maxFunctionDefs", "maxInstructionDefs",
                 "maxStackElements", "maxSizeOfInstructions", "maxComponentElements"):
        setattr(maxp, attr, 0)
    maxp.compile(f)
    post = f["post"]
    post.formatType = 2.0
    post.extraNames = []
    post.mapping = {}
    post.glyphOrder = order
    f.sfntVersion = "\000\001\000\000"
    # family rename (legacy 1/4 and typographic 16), PostScript name (6) unchanged
    name = f["name"]
    for rec in name.names:
        if rec.nameID in (1, 4, 16, 21):
            s = rec.toUnicode()
            if s.startswith("Inter") and not s.startswith("Inter TT"):
                rec.string = "Inter TT" + s[len("Inter"):]
    # quoteright is shared by U+2019 and U+02BC; keep only U+2019 so the PDF text layer reads a right single quote
    for sub in f["cmap"].tables:
        if sub.isUnicode() and 0x02BC in sub.cmap:
            del sub.cmap[0x02BC]
    f.save(dst)
    return dst


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]))
