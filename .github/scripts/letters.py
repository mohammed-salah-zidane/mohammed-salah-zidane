"""Words as outlines of the page's two open fonts, so a picture looks the same on every machine."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
FILES = {"bold": "Fraunces-Bold", "semi": "Fraunces-SemiBold", "body": "Fraunces-Regular", "mono": "JetBrainsMono-Regular", "monob": "JetBrainsMono-Bold"}
SAVED = HERE / "letters.json"
DATA = json.loads(SAVED.read_text()) if SAVED.exists() else {}
FONTS = {}


def glyph(face, c):
    """[width, outline] of one letter in thousandths; from letters.json when it is there, else from the font."""
    if c in DATA.get(face, {}):
        return DATA[face][c]
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if face not in FONTS:
        FONTS[face] = TTFont(HERE / "fonts" / f"{FILES[face]}.ttf")
    font = FONTS[face]
    k, name = 1000 / font["head"].unitsPerEm, font.getBestCmap()[ord(c)]
    pen = SVGPathPen(font.getGlyphSet(), ntos=lambda v: str(round(v)))
    font.getGlyphSet()[name].draw(TransformPen(pen, (k, 0, 0, k, 0, 0)))
    DATA.setdefault(face, {})[c] = [round(font["hmtx"][name][0] * k), pen.getCommands()]
    return DATA[face][c]


def width(face, words, size, track=0):
    return sum(glyph(face, c)[0] for c in words) * size / 1000 + track * max(0, len(words) - 1)


def wrap(face, words, size, wide):
    out = [""]
    for word in words.split():
        longer = f"{out[-1]} {word}".strip()
        if width(face, longer, size) <= wide:
            out[-1] = longer
        else:
            out.append(word)
    return out


class Sheet:
    """A theme without paper is drawn on nothing, so GitHub's own background shows; then only `clear` of it is kept,
    [left, top, right, bottom], because a picture without a card needs no margin."""

    def __init__(self, wide, high, t, title, clear=None):
        self.wide, self.high, self.t, self.title, self.clear = wide, high, t, title, clear
        self.used, self.body, self.defs = {}, [], []

    def text(self, face, words, size, x, y, fill, track=0, anchor="start"):
        k, at, out = size / 1000, 0, []
        x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(face, words, size, track)
        for c in words:
            step, shape = glyph(face, c)
            if shape:
                name = f"{list(FILES).index(face)}g{ord(c)}"
                name = f"f{name}"
                self.used[name] = shape
                out.append(f'<use href="#{name}" x="{round(at)}"/>')
            at += step + track / k
        self.body.append(f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})">{"".join(out)}</g>')
        return x + at * k

    def para(self, face, words, size, x, y, wide, lead, fill):
        for line in wrap(face, words, size, wide):
            self.text(face, line, size, x, y, fill)
            y += lead
        return y

    def rect(self, x, y, w, h, fill):
        self.body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"/>')

    def gaps(self, name, *holes):
        """A mask that leaves the holes out of a line, so nothing has to be painted over it."""
        self.defs.append(f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="{self.wide}" height="{self.high}">'
                         f'<rect width="{self.wide}" height="{self.high}" fill="#fff"/>{"".join(holes)}</mask>')

    def add(self, *raw):
        self.body.extend(raw)

    def svg(self):
        shapes = "".join(f'<path id="{n}" d="{d}"/>' for n, d in self.used.items())
        paper, box = "", [0, 0, self.wide, self.high]
        if self.t["paper"]:
            paper = f'<rect width="{self.wide}" height="{self.high}" fill="{self.t["paper"]}"/>'
        elif self.clear:
            left, top, right, bottom = self.clear
            box = [left, top, self.wide - left - right, self.high - top - bottom]
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, box))}" role="img" aria-label="{self.title}">'
                "<style>.still{display:none}@media (prefers-reduced-motion:reduce){.move{display:none}.still{display:inline}}</style>"
                f'<defs>{shapes}{"".join(self.defs)}</defs>{paper}' + "\n".join(self.body) + "</svg>\n")


if __name__ == "__main__":
    small = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ,.+#-"
    for face, keep in {"bold": "0123456789,.+ ", "body": small, "mono": small}.items():
        for c in keep:
            glyph(face, c)
    Path(sys.argv[1]).write_text(json.dumps({f: DATA[f] for f in ("bold", "body", "mono")}, separators=(",", ":")))
