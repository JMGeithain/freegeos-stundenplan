#!/usr/bin/env python3
"""Symbole von Stundenplan in den 16 GEOS-Farben: Programm (Plan mit bunten
Stunden und Stift) und Dokument (Blatt mit Eselsohr). Erzeugt
Stundenplan/sicon.goh, icon/stundenplan-64x40.pcx und
icon/stundenplan-dokument-64x40.pcx zum Nachbearbeiten im Icon-Editor sowie
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, BLUE, GREEN, CYAN, RED, BROWN, LGRAY, DGRAY = 0, 1, 2, 3, 4, 6, 7, 8
LBLUE, LGREEN, LCYAN, LRED, PINK, YELLOW, WHITE = 9, 10, 11, 12, 13, 14, 15
# Farben der Stunden, je Zeile fuenf Tage; WHITE = frei
PLAN = [[LRED, LBLUE, YELLOW, LGREEN, LRED],
        [LBLUE, LBLUE, LGREEN, LRED, CYAN],
        [YELLOW, PINK, LRED, LBLUE, YELLOW],
        [LGREEN, WHITE, CYAN, WHITE, PINK]]


def grid(d, x, y, cw, ch, days, rows):
    """Tabelle: blaue Kopfzeile, darunter die Stunden"""
    w, h = days * (cw + 1) + 1, rows * (ch + 1) + 1
    d.rectangle([x, y, x + w - 1, y + ch + h], fill=DGRAY)
    d.rectangle([x, y, x + w - 1, y + ch], fill=BLUE)
    for r in range(rows):
        for c in range(days):
            px, py = x + 1 + c * (cw + 1), y + ch + 1 + r * (ch + 1)
            d.rectangle([px, py, px + cw - 1, py + ch - 1], fill=PLAN[r][c])


def pencil(d, x, y, n):
    """Stift schraeg, Spitze in x/y, n = Laenge"""
    d.polygon([(x, y), (x + 1, y - 5), (x + n, y - n - 4), (x + n + 4, y - n),
               (x + 5, y - 1)], fill=YELLOW, outline=BLACK)
    d.polygon([(x, y), (x + 1, y - 5), (x + 5, y - 1)], fill=WHITE, outline=BLACK)
    d.polygon([(x + n - 2, y - n - 2), (x + n, y - n - 4), (x + n + 4, y - n),
               (x + n + 2, y - n + 2)], fill=LRED, outline=BLACK)
    d.point([(x, y), (x + 1, y - 1)], fill=BLACK)


def app(W, H):
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    if W == 64:
        d.rectangle([8, 1, 52, 38], fill=WHITE, outline=BLACK)
        grid(d, 11, 4, 7, 5, 5, 4)
        d.line([(10, 39), (53, 39), (53, 3)], fill=DGRAY)
        pencil(d, 40, 37, 16)
    elif W == 48:
        d.rectangle([5, 0, 38, 28], fill=WHITE, outline=BLACK)
        grid(d, 7, 2, 5, 4, 5, 4)
        pencil(d, 29, 28, 11)
    elif W == 32:
        d.rectangle([3, 0, 26, 19], fill=WHITE, outline=BLACK)
        grid(d, 5, 2, 3, 2, 5, 4)
    else:                                   # 15x15 fuer Werkzeugleisten
        grid(d, 1, 0, 3, 2, 3, 4)
    return im


def doc(W, H):
    """Blatt mit Eselsohr und kleinem Plan"""
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    if W == 15:
        d.polygon([(1, 0), (9, 0), (13, 4), (13, 14), (1, 14)], fill=WHITE, outline=BLACK)
        grid(d, 3, 5, 2, 1, 3, 3)
        return im
    k = {64: (15, 0, 34, 39, 9), 48: (12, 0, 26, 29, 7), 32: (8, 0, 17, 19, 5)}[W]
    x, y, w, h, e = k
    d.polygon([(x, y), (x + w - e, y), (x + w, y + e), (x + w, y + h), (x, y + h)],
              fill=WHITE, outline=BLACK)
    d.polygon([(x + w - e, y), (x + w - e, y + e), (x + w, y + e)], fill=LGRAY, outline=BLACK)
    if W == 64:
        grid(d, x + 4, y + 11, 4, 4, 5, 4)
    elif W == 48:
        grid(d, x + 3, y + 8, 3, 3, 5, 4)
    else:
        grid(d, x + 3, y + 6, 2, 2, 4, 3)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


KINDS = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
SIZES = [('S%sIconMoniker' % n, a, b, app(w, h)) for n, a, b, w, h in KINDS] + \
        [('SDoc%sIconMoniker' % n, a, b, doc(w, h)) for n, a, b, w, h in KINDS]
txt = '/* Erzeugt von tools/make_icon.py - Symbole von Programm und Dokument */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'Stundenplan', 'sicon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


for im, name in ((SIZES[0][3], 'stundenplan'), (SIZES[4][3], 'stundenplan-dokument')):
    pcx = Image.new('P', im.size)
    pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
    pcx.putdata([15 if v == T else v for v in im.getdata()])
    pcx.save(os.path.join(here, '..', 'icon', name + '-64x40.pcx'))
prev = Image.new('RGB', (690, 350), (170, 170, 170))
for r in range(2):
    x = 10
    for _, _, _, im in SIZES[r * 4:r * 4 + 4]:
        prev.paste(rgb(im, (170, 170, 170), 4), (x, 10 + r * 170))
        x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
