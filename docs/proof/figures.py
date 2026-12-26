"""Draw the proof's path and the two period blocks as vector PDFs."""
from pathlib import Path
import math
import sys

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

INK = "#152B3A"
TEAL = "#006B67"
OCHRE = "#A7411C"
GRAY = "#566B77"
RULE = "#C5D3D7"
PALE = "#E8F4F1"
WARM = "#FBECE4"
WHITE = "#FFFFFF"


def text(c, x, y, s, size=10, font="Sans", color=INK, align="mid"):
    c.setFillColor(HexColor(color))
    c.setFont(font, size)
    (c.drawCentredString if align == "mid" else c.drawString)(x, y, s)


def line(c, a, b, color, width=0.6):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(width)
    c.line(*a, *b)


def arrow(c, tip, direction, color, size):
    x, y = tip
    dx, dy = direction
    norm = math.hypot(dx, dy)
    dx, dy = dx / norm, dy / norm
    p = c.beginPath()
    p.moveTo(x, y)
    for side in (-1, 1):
        p.lineTo(x - size * (dx + side * 0.48 * dy), y - size * (dy - side * 0.48 * dx))
    p.close()
    c.setFillColor(HexColor(color))
    c.drawPath(p, fill=1, stroke=0)


def dot(c, x, y, radius, fill, stroke, width=0.8):
    c.setFillColor(HexColor(fill))
    c.setStrokeColor(HexColor(stroke))
    c.setLineWidth(width)
    c.circle(x, y, radius, fill=1, stroke=1)


def path_figure(out):
    c = Canvas(str(out / "arc.pdf"), pagesize=(190, 172), invariant=1, initialFontName="Sans")
    c.setTitle("The path from minus i to i")
    x, y, r = 87, 86, 67
    c.setDash(2.6, 2.5)
    dot(c, x, y, r, "#F6FAF9", RULE)
    c.setDash()
    line(c, (6, y), (177, y), "#92A8AE")
    line(c, (x, 4), (x, 168), "#92A8AE")
    arrow(c, (177, y), (1, 0), GRAY, 4)
    arrow(c, (x, 168), (0, 1), GRAY, 4)
    # The exact quadratic Bezier with control point (1,0) in complex coordinates.
    p = c.beginPath()
    p.moveTo(x, y - r)
    p.curveTo(x + 2*r/3, y - r/3, x + 2*r/3, y + r/3, x, y + r)
    c.setStrokeColor(HexColor(TEAL))
    c.setLineWidth(2.0)
    c.drawPath(p, fill=0, stroke=1)
    for u in (-0.48, 0.57):
        arrow(c, (x + r * (1-u*u)/2, y + r*u), (-u, 1), TEAL, 7)
    for sign in (-1, 1):
        dot(c, x, y + sign*r, 2.7, TEAL, TEAL)
    for offset in (0, r):
        dot(c, x + offset, y, 2.7, WHITE, OCHRE, 1.35)
    dot(c, x + r/2, y, 2.5, TEAL, TEAL)
    text(c, x-11, y+r+2, "i", 12, "Italic", TEAL)
    text(c, x-14, y-r-8, "−i", 11, "Italic", TEAL)
    text(c, x-8, y-13, "0", 9.5, color=OCHRE)
    text(c, x+r+5, y-13, "1", 9.5, color=OCHRE)
    text(c, x+r/2+12, y+5, "½", 11, color=TEAL)
    text(c, 173, y+6, "Re", 8, color=GRAY)
    text(c, x+11, 163, "Im", 8, color=GRAY)
    c.save()


def matrix_figure(out):
    c = Canvas(str(out / "matrix.pdf"), pagesize=(438, 246), invariant=1, initialFontName="Sans")
    c.setTitle("The nine coordinates of the period comparison")
    size, x0, top = 22, 31, 215
    labels = ["ℓ", "b", "∅", "α", "β", "αα", "αβ", "βα", "ββ"]
    for k, label in enumerate(labels):
        font = "Sans" if label in ("∅", "ℓ") else "Italic"
        text(c, x0 + size*(k+0.5), top+8, label, 9.5, font, GRAY)
        text(c, x0-17, top-size*(k+0.5)-3, label, 9.5, font, GRAY)
    # Each entry uses the row/column order printed above. Stars are unused values.
    for i in range(9):
        for j in range(9):
            x, y = x0+size*j, top-size*(i+1)
            val, bg, fg = "0", WHITE, "#8A9BA3"
            if i == j:
                val = "1" if i in (1, 2) else "τ" if i < 5 else "τ²"
                bg, fg = PALE, TEAL
            if i >= 5 and 2 <= j < 5:
                val, fg = "∗", GRAY
            if (i, j) in [(3, 2), (4, 2)]:
                val, bg, fg = ("τ/4" if i == 3 else "τ/2"), PALE, TEAL
            if (i, j) in [(0, 1), (7, 2)]:
                val, bg, fg = ("L" if i == 0 else "W"), WARM, OCHRE
            c.setFillColor(HexColor(bg))
            c.rect(x, y, size, size, stroke=0, fill=1)
            font = "Serif" if val in ("0", "1", "∗") else "Italic"
            text(c, x+size/2, y+size/2-3.3, val, 9 if val == "0" else 10, font, fg)
    low, right = top-9*size, x0+9*size
    for k in [2, 5]:
        color = GRAY if k == 2 else RULE
        line(c, (x0+size*k, low), (x0+size*k, top), color)
        line(c, (x0, top-size*k), (right, top-size*k), color)
    for x, sign in ((x0-1, 1), (right+1, -1)):
        line(c, (x, low), (x, top), INK, 1.0)
        for y in (top, low):
            line(c, (x, y), (x+4*sign, y), INK, 1.0)
    for y, title, color, lines in [
        (199, "Logarithm block", INK, ["ℓ records winding about 0.", "b labels the path to 1 + i."]),
        (137, "Path block", INK, ["∅ labels the reference path.", "The four two-letter words", "form the last four rows."]),
        (61, "Entries used in the proof", INK, []),
    ]:
        text(c, 255, y, title, 10.2, "Bold", color, "left")
        for k, row in enumerate(lines):
            text(c, 255, y-16-13*k, row, 9.1, "Sans", GRAY, "left")
    for y, color, key, val in [(43, TEAL, "τ", "fixed loop period"),
                               (28, OCHRE, "L, W", "correction terms"),
                               (13, GRAY, "∗", "unused entries")]:
        text(c, 255, y, key, 10, "Italic" if key != "∗" else "Serif", color, "left")
        text(c, 292, y, val, 9.1, "Sans", GRAY, "left")
    c.save()


def draw(out):
    fonts = Path("/usr/share/fonts/truetype/dejavu")
    for name, file in [("Sans", "DejaVuSans"), ("Bold", "DejaVuSans-Bold"),
                       ("Serif", "DejaVuSerif"), ("Italic", "DejaVuSerif-Italic")]:
        pdfmetrics.registerFont(TTFont(name, str(fonts / (file + ".ttf"))))
    path_figure(out)
    matrix_figure(out)


if __name__ == "__main__":
    draw(Path(sys.argv[1]))
