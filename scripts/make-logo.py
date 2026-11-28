# Builds the bodco logo set as outlined SVG (no font needed to render it).
# Wordmark: "bodco" in Inter Tight Black, tight broadsheet tracking, closed by an
# ultramarine square full stop. Symbol: the "b" with the square, on ink.
# Run: npm run logo  (needs: pip install fonttools brotli)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT = TTFont('public/fonts/InterTight-Black.woff2')
GS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UPM = FONT['head'].unitsPerEm
CAP = FONT['OS/2'].sCapHeight
XH = FONT['OS/2'].sxHeight
INK, ACC, ACC_D, PAPER = '#0B0B0C', '#2B2BF0', '#5552FF', '#FFFFFF'

TRACK = -0.028

def word(text, track=TRACK):
    x, parts = 0.0, []
    for ch in text:
        g = GS[CMAP[ord(ch)]]
        pen = SVGPathPen(GS)
        g.draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        parts.append(pen.getCommands())
        x += g.width + track * UPM
    return ' '.join(parts), x - track * UPM

def bounds(text):
    bp = BoundsPen(GS); x = 0
    for ch in text:
        g = GS[CMAP[ord(ch)]]; g.draw(TransformPen(bp, (1, 0, 0, 1, x, 0))); x += g.width + TRACK * UPM
    return bp.bounds

path, adv = word('bodco')
xmin, ymin, xmax, ymax = bounds('bodco')
sq = round(XH * 0.30)          # the full stop: a square, a third of the x-height
gap = round(UPM * 0.045)
sqx = xmax + gap
W = sqx + sq - xmin
H = ymax                        # baseline at y=ymax in the flipped space
pad = round(UPM * 0.0)

def wordmark(fill, acc, name):
    vb = f'{xmin} {-ymax} {W} {ymax - ymin}'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="bodco">'
           f'<path fill="{fill}" d="{path}"/>'
           f'<rect fill="{acc}" x="{sqx}" y="{-sq}" width="{sq}" height="{sq}"/></svg>\n')
    open(name, 'w').write(svg)

wordmark(INK, ACC, 'public/brand/bodco-wordmark-ink.svg')
wordmark('#EDEDEF', ACC_D, 'public/brand/bodco-wordmark-white.svg')
# current-color version for inline use: the letters follow the text colour, the stop uses --accent
vb = f'{xmin} {-ymax} {W} {ymax - ymin}'
open('src/components/wordmark-paths.json', 'w').write(
    '{"viewBox": "%s", "d": "%s", "sq": {"x": %d, "y": %d, "s": %d}}\n' % (vb, path, sqx, -sq, sq))

# Symbol: "b" on an ink square, the stop in ultramarine. 100 x 100 grid.
bp, badv = word('b')
bx0, by0, bx1, by1 = bounds('b')
S = 1000
scale = 700 / ymax            # ascender height of b = 70% of the tile
bw = (bx1 - bx0) * scale
ssq = sq * scale
total = bw + gap * scale + ssq
ox = (S - total) / 2 - bx0 * scale
base = S / 2 + (ymax * scale) / 2 - 10
def symbol(bg, fg, acc, name, r=0):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" role="img" aria-label="bodco">'
           f'<rect width="{S}" height="{S}" rx="{r}" fill="{bg}"/>'
           f'<g transform="translate({ox:.1f} {base:.1f}) scale({scale:.5f})"><path fill="{fg}" d="{bp}"/></g>'
           f'<rect fill="{acc}" x="{ox + (bx1 + gap) * scale:.1f}" y="{base - ssq:.1f}" width="{ssq:.1f}" height="{ssq:.1f}"/></svg>\n')
    open(name, 'w').write(svg)
symbol(INK, PAPER, ACC_D, 'public/brand/bodco-symbol-ink.svg')
symbol(PAPER, INK, ACC, 'public/brand/bodco-symbol-paper.svg')
symbol(INK, PAPER, ACC_D, 'public/favicon.svg')
print('ok', W, ymax, sq)
