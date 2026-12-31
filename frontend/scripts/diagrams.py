"""Draws the lesson figures in public/diagrams from exact coordinates.

Run from frontend/:  python scripts/diagrams.py   (needs: pip install fonttools brotli)
Text becomes outlines, because an SVG loaded as an image cannot use the page's fonts.
In labels, *x* is a maths variable, {12} is upright maths, and the rest is Funnel Sans.
² and ³ inside maths are drawn as raised digits.
Every figure is 640 x 360, which the lesson page relies on to reserve space.
"""
import math
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT.parent / 'node_modules'
OUT = ROOT / 'public' / 'diagrams'
INK, YELLOW, RED, GREY = '#182449', '#ffcb2e', '#cf2a1e', '#8a96ab'
RAISED = {'²': '2', '³': '3'}

FONTS = {
    'text': instantiateVariableFont(
        TTFont(MODULES / '@fontsource-variable/funnel-sans/files/funnel-sans-latin-wght-normal.woff2'), {'wght': 500}),
    'var': TTFont(MODULES / 'katex/dist/fonts/KaTeX_Math-Italic.ttf'),
    'math': TTFont(MODULES / 'katex/dist/fonts/KaTeX_Main-Regular.ttf'),
}


def label(x, y, markup, anchor='start', size=24, fill=INK):
    glyphs, width = [], 0.0
    for part in re.findall(r'\*[^*]+\*|\{[^}]+\}|[^*{]+', markup):
        kind = {'*': 'var', '{': 'math'}.get(part[0], 'text')
        font = FONTS[kind]
        scale = size * (1 if kind == 'text' else 1.12) / font['head'].unitsPerEm
        for char in part if kind == 'text' else part[1:-1]:
            name = font.getBestCmap()[ord(RAISED.get(char, char))]
            shrink, lift = (0.7, size * 0.4) if char in RAISED else (1, 0)
            glyphs.append((font, name, width, scale * shrink, lift))
            width += font['hmtx'][name][0] * scale * shrink
    left = x - {'start': 0, 'middle': width / 2, 'end': width}[anchor]
    assert left >= 0 and left + width <= 640, f'{markup!r} leaves the figure'
    outline = ''
    for font, name, offset, scale, lift in glyphs:
        glyph_set = font.getGlyphSet()
        pen = SVGPathPen(glyph_set, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        glyph_set[name].draw(TransformPen(pen, (scale, 0, 0, -scale, left + offset, y - lift)))
        outline += pen.getCommands()
    return f'<path fill="{fill}" d="{outline}"/>'


def line(*points, stroke=INK, width=3, dash='', fill='none', close=False):
    d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points) + ('Z' if close else '')
    extra = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def guide(*points):
    return line(*points, stroke=GREY, width=2, dash='2 7')


def area(*points):
    return line(*points, stroke='none', width=0, fill=YELLOW, close=True)


def at(center, radius, degrees):
    angle = math.radians(degrees)
    return center[0] + radius * math.cos(angle), center[1] - radius * math.sin(angle)


def arc(center, radius, start, end, stroke=RED, width=4, wedge=''):
    (x1, y1), (x2, y2) = at(center, radius, start), at(center, radius, end)
    d = f'M{x1:.1f} {y1:.1f}A{radius} {radius} 0 {int(end - start > 180)} 0 {x2:.1f} {y2:.1f}'
    if wedge:
        return f'<path d="{d}L{center[0]} {center[1]}Z" fill="{wedge}"/>'
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round"/>'


def circle(center, radius, fill='none', stroke=INK, width=3):
    return f'<circle cx="{center[0]:.1f}" cy="{center[1]:.1f}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def dot(point):
    return circle(point, 7, fill=RED, stroke='#fff', width=2)


def hole(point):
    return circle(point, 7, fill='#fff')


def arrow(start, end, stroke=RED):
    angle = math.degrees(math.atan2(start[1] - end[1], end[0] - start[0]))
    return line(start, end, stroke=stroke) + line(at(end, 12, angle + 150), end, at(end, 12, angle - 150), stroke=stroke)


def plane(origin, across, up):
    return lambda x, y: (origin[0] + across * x, origin[1] - up * y)


def curve(function, start, end, stroke=INK, width=4):
    return line(*((x, function(x)) for x in [start + (end - start) * i / 120 for i in range(121)]), stroke=stroke, width=width)


def axes(center, left, right, top, bottom):
    return line((left, center[1]), (right, center[1]), stroke=GREY, width=2) + line((center[0], top), (center[0], bottom), stroke=GREY, width=2)


def save(name, *shapes):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">{"".join(shapes)}</svg>\n'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8', newline='\n')


def radian():
    c, one = (290, 185), math.degrees(1)
    save('radian', arc(c, 145, 0, one, wedge=YELLOW), circle(c, 145),
         line(at(c, 145, one), c, at(c, 145, 0)), arc(c, 145, 0, one, width=8),
         label(362, 214, '*r*', 'middle'), label(318, 116, '*r*', 'end'),
         label(376, 162, '{1} rad', 'middle', 22), label(436, 108, 'panjang busur = *r*', size=22))


def right_triangle():
    a, b, c = (110, 295), (490, 295), (490, 75)
    angle = math.degrees(math.atan2(220, 380))
    save('segitiga-siku-siku', arc(a, 70, 0, angle, wedge=YELLOW), line((466, 295), (466, 271), (490, 271), width=2),
         line(a, b, c, close=True), arc(a, 70, 0, angle),
         label(202, 281, '*θ*', 'middle', 26), label(300, 332, 'sisi samping', 'middle'),
         label(506, 192, 'sisi depan'), label(286, 172, 'sisi miring', 'end'))


def tree():
    eye, foot, top = (120, 300), (500, 300), (500, 300 - 380 * math.tan(math.radians(35)))
    save('tinggi-pohon', f'<ellipse cx="500" cy="{top[1] + 82:.1f}" rx="58" ry="82" fill="{YELLOW}"/>',
         line((500, 329), (500, top[1] + 60), width=8), line((40, 329), (600, 329), stroke=GREY, width=2),
         guide(eye, foot), line(eye, top), line((120, 329), (120, 308), width=6), circle(eye, 8, fill=INK),
         arc(eye, 84, 0, 35), label(218, 284, '{35°}', size=22), label(330, 292, '{20} m', 'middle', 22),
         line((584, top[1]), (584, 300), width=2), line((576, top[1]), (592, top[1]), width=2), line((576, 300), (592, 300), width=2),
         label(596, (top[1] + 300) / 2 + 8, '*t*', size=26), label(100, 322, '{1,5} m', 'end', 20))


def unit_circle():
    c, r = (290, 185), 145
    p = at(c, r, 50)
    q = (p[0], c[1])
    save('lingkaran-satuan', axes(c, 110, 480, 20, 350), area(c, q, p), circle(c, r), guide(p, (c[0], p[1])),
         line(c, p), line(c, q, width=5), line(c, (c[0], p[1]), width=5), arc(c, 40, 0, 50), dot(p),
         label((c[0] + q[0]) / 2, 214, '{cos }*θ*', 'middle', 22), label(278, 136, '{sin }*θ*', 'end', 22),
         label(326, 122, '{1}', 'end', 22), label(345, 172, '*θ*', 'middle', 22),
         label(p[0] + 14, p[1] - 8, '{(cos }*θ*{, sin }*θ*{)}', size=22), label(444, 212, '{(1, 0)}', size=22))


def reference_angle():
    c, r = (330, 185), 145
    p = at(c, r, 150)
    save('sudut-acuan', arc(c, 88, 150, 180, wedge=YELLOW), axes(c, 150, 520, 20, 350), circle(c, r),
         guide(p, (p[0], c[1])), line(c, p), line(c, at(c, r, 0)), arc(c, 46, 0, 150), dot(p),
         label(368, 126, '{150°}', 'middle', 22), label(228, 176, '{30°}', 'middle', 20),
         label(p[0] - 14, p[1] - 6, '{(−√3/2, 1/2)}', 'end', 22))


def waves():
    x0, y0, span, high = 70, 170, 520, 115
    ticks = [(0.25, '*π*{/2}'), (0.5, '*π*'), (0.75, '{3}*π*{/2}'), (1, '{2}*π*')]
    wave = lambda f: lambda x: y0 - high * f((x - x0) / span * 2 * math.pi)
    save('grafik-sinus-kosinus', axes((x0, y0), x0, 610, 35, 305),
         *(guide((x0 + span * t, 45), (x0 + span * t, 305)) for t, _ in ticks),
         curve(wave(math.cos), x0, x0 + span, stroke=RED), curve(wave(math.sin), x0, x0 + span),
         label(x0, 338, '{0}', 'middle', 22), *(label(x0 + span * t, 338, text, 'middle', 22) for t, text in ticks),
         label(56, 63, '{1}', 'end', 22), label(56, 178, '{0}', 'end', 22), label(56, 293, '{−1}', 'end', 22),
         label(x0 + span / 4 + 10, 42, '{sin }*x*', size=22), label(82, 42, '{cos }*x*', size=22, fill=RED))


def ferris_wheel():
    x0, span = 80, 510
    height = lambda metres: 310 - 12 * metres
    ride = lambda x: height(12 + 10 * math.sin((x - x0) / span * 2 * math.pi))
    peak = x0 + span / 4
    save('grafik-bianglala', line((x0, 28), (x0, 310), (610, 310), stroke=GREY, width=2),
         guide((x0, height(12)), (x0 + span, height(12))), guide((x0, height(22)), (peak, height(22))),
         guide((x0, height(2)), (x0 + span * .75, height(2))), curve(ride, x0, x0 + span),
         line((peak, height(12)), (peak, height(22) + 6), stroke=RED), dot((peak, height(22))),
         label(peak + 12, 120, '{10} m', size=22, fill=RED),
         *(label(66, height(m) + 8, f'{{{m}}}', 'end', 22) for m in (2, 12, 22)),
         *(label(x0 + span * s / 60, 342, f'{{{s}}}', 'middle', 22) for s in (0, 15, 30, 45, 60)),
         label(94, 34, '*h* (m)', size=20), label(608, 300, '*t* (detik)', 'end', 20))


def sine_equation():
    x0, y0, span, high = 70, 180, 520, 125
    x = lambda degrees: x0 + span * degrees / 360
    level = y0 - high / 2
    save('sinus-setengah', axes((x0, y0), x0, 610, 35, 325),
         curve(lambda px: y0 - high * math.sin((px - x0) / span * 2 * math.pi), x0, x0 + span),
         line((x0, level), (610, level), stroke=RED, width=3), guide((x(30), level), (x(30), y0)), guide((x(150), level), (x(150), y0)),
         dot((x(30), level)), dot((x(150), level)),
         label(x(30), 208, '{30°}', 'middle', 22), label(x(150) - 4, 208, '{150°}', 'middle', 22),
         label(x(180) + 6, 170, '{180°}', size=22), label(x(360), 170, '{360°}', 'middle', 22),
         label(608, level - 12, '*y*{ = 1/2}', 'end', 22, RED), label(400, 330, '*y*{ = sin }*x*', 'end', 22),
         label(56, y0 - high + 8, '{1}', 'end', 22), label(56, y0 + high + 8, '{−1}', 'end', 22))


def labelled_triangle():
    a, b, c = (110, 290), (530, 290), (390, 70)
    slope = lambda p, q: math.degrees(math.atan2(p[1] - q[1], q[0] - p[0])) % 360
    save('segitiga-abc', arc(a, 62, 0, slope(a, c), wedge=YELLOW), arc(a, 62, 0, slope(a, c)),
         line(b, a, c), line(b, c, stroke=RED, width=5),
         label(92, 300, '*A*', 'end', 28, RED), label(546, 300, '*B*', size=28), label(394, 56, '*C*', 'middle', 28),
         label(474, 178, '*a*', size=28, fill=RED), label(234, 170, '*b*', 'end', 28), label(320, 326, '*c*', 'middle', 28))


def home_to_school():
    p, scale = (150, 295), 42
    home, school = at(p, 5 * scale, 60), at(p, 8 * scale, 0)
    save('rumah-sekolah', arc(p, 58, 0, 60, wedge=YELLOW), line(home, p, school),
         line(home, school, stroke=RED, dash='4 10', width=4),
         *(circle(q, 7, fill=INK, stroke='#fff', width=2) for q in (p, home, school)),
         label(212, 270, '{60°}', size=22), label(190, 200, '{5} km', 'end'), label(330, 330, '{8} km', 'middle'),
         label(378, 190, '{?}', size=30, fill=RED), label(150, 330, 'persimpangan', 'middle', 22),
         label(home[0], home[1] - 18, 'rumah', 'middle', 22), label(school[0], 330, 'sekolah', 'middle', 22))


def taxi_fare():
    o = (90, 310)
    p = plane(o, 68, 9.5)
    a, b, corner = p(2, 15), p(6, 25), p(6, 15)
    save('tarif-ojek', area(a, corner, b), axes(o, o[0], 610, 34, 310),
         guide((o[0], a[1]), a, (a[0], o[1])), guide((o[0], b[1]), b), guide(corner, (b[0], o[1])),
         line(p(0, 10), p(7.2, 28), width=4), line(a, corner, b, width=2), dot(a), dot(b),
         label((a[0] + b[0]) / 2, a[1] + 28, '{6 − 2 = 4}', 'middle', 22), label(b[0] + 12, 134, '{25 − 15 = 10}', size=20),
         *(label(78, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (10, 15, 25)),
         *(label(p(v, 0)[0], 340, f'{{{v}}}', 'middle', 22) for v in (2, 6)),
         label(104, 44, 'tarif (ribu rupiah)', size=20), label(608, 299, 'jarak (km)', 'end', 20))


def limit_hole():
    o = (170, 300)
    p = plane(o, 90, 50)
    target = p(2, 4)
    below = lambda x: (p(x, x + 2)[0] + 9, p(x, x + 2)[1] + 17)
    save('limit-lubang', axes(o, 60, 560, 24, 330), guide((o[0], target[1]), target, (target[0], o[1])),
         line(p(-1, 1), p(3.4, 5.4), width=4), arrow(below(0.9), below(1.75)), arrow(below(3.1), below(2.25)), hole(target),
         label(158, 108, '{4}', 'end', 22), label(target[0], 328, '{2}', 'middle', 22),
         label(552, 326, '*x*', 'end', 22), label(p(3.4, 0)[0] + 12, 40, '*f*{(}*x*{)}', size=22))


def parking_fee():
    o = (110, 300)
    p = plane(o, 215, 42)
    save('biaya-parkir', axes(o, o[0], 600, 30, 300), guide((o[0], p(0, 5)[1]), p(1, 5), p(1, 0)),
         line(p(0, 3), p(1, 3), width=4), line(p(1, 5), p(2.2, 5), width=4), circle(p(1, 3), 7, fill=INK), hole(p(1, 5)),
         label(98, p(0, 3)[1] + 8, '{3.000}', 'end', 22), label(98, p(0, 5)[1] + 8, '{5.000}', 'end', 22),
         label(p(1, 0)[0], 330, '{1}', 'middle', 22), label(p(.5, 0)[0], p(0, 3)[1] + 32, 'dari kiri', 'middle', 22, RED),
         label(p(1.6, 0)[0], p(0, 5)[1] + 32, 'dari kanan', 'middle', 22, RED),
         label(124, 44, 'biaya (Rp)', size=20), label(598, 289, 'durasi *t* (jam)', 'end', 20))


def secant_tangent():
    o = (90, 320)
    p = plane(o, 140, 30)
    touch = p(1, 1)
    secants = [line(p(1 - 1 / slope, 0), p(3.1, 1 + slope * 2.1), stroke=GREY) for slope in (4, 3)]
    save('garis-singgung', axes(o, 60, 600, 20, 345), *secants,
         curve(lambda x: o[1] - 30 * ((x - o[0]) / 140) ** 2, o[0], p(3.12, 0)[0]),
         line(p(.5, 0), p(3.3, 5.6), stroke=RED, width=4), hole(p(3, 9)), hole(p(2, 4)), dot(touch),
         label(478, 52, 'garis secan', 'end', 22), label(462, 236, 'garis singgung', size=22, fill=RED),
         label(300, 180, '*y*{ = }*f*{(}*x*{)}', 'end', 22), label(598, 346, '*x*', 'end', 22), label(78, 36, '*y*', 'end', 22))


def absolute_value():
    o = (320, 285)
    save('nilai-mutlak', axes(o, 60, 580, 30, 320), line((100, 65), o, (540, 65), width=4), dot(o),
         label(192, 200, 'kemiringan {−1}', 'end', 22), label(448, 200, 'kemiringan {1}', size=22),
         label(500, 60, '*y*{ = |}*x*{|}', 'end', 22), label(334, 312, '{0}', size=22), label(578, 312, '*x*', 'end', 22))


def peak_and_valley():
    o = (320, 180)
    p = plane(o, 110, 50)
    top, bottom = p(-1, 2), p(1, -2)
    save('puncak-lembah', axes(o, 60, 580, 20, 340), guide(top, p(-1, 0)), guide(bottom, p(1, 0)),
         curve(lambda x: o[1] - 50 * (((x - 320) / 110) ** 3 - 3 * (x - 320) / 110), p(-2.08, 0)[0], p(2.08, 0)[0]),
         *(line((x - 55, y), (x + 55, y), stroke=RED) for x, y in (top, bottom)), dot(top), dot(bottom),
         label(top[0] - 20, 58, 'maksimum lokal {(−1, 2)}', 'middle', 22), label(bottom[0] + 20, 316, 'minimum lokal {(1, −2)}', 'middle', 22),
         label(top[0], 206, '{−1}', 'middle', 22), label(bottom[0], 170, '{1}', 'middle', 22),
         label(112, 140, 'naik', 'end', 22), label(338, 150, 'turun', size=22), label(546, 140, 'naik', size=22))


def garden():
    save('kebun-tembok', area((170, 90), (470, 90), (470, 240), (170, 240)), line((90, 84), (550, 84), stroke=GREY, width=14),
         line((170, 93), (170, 240), (470, 240), (470, 93), stroke=RED, width=5),
         label(320, 60, 'tembok', 'middle'), label(150, 174, '*x*', 'end', 28), label(490, 174, '*x*', size=28),
         label(320, 280, '{40 − 2}*x*', 'middle', 28), label(320, 174, 'kebun', 'middle'))


def thin_rectangles():
    base, left, wide = 305, 130, 50
    height = lambda x: 120 + 100 * math.sin((x - 130) / 400 * 3.6 - 0.4)
    bars = [(left + wide * i, base - height(left + wide * (i + .5))) for i in range(8)]
    box = lambda x, y: ((x, base), (x, y), (x + wide, y), (x + wide, base))
    x, y = bars[3]
    save('luas-persegi-panjang', *(line(*box(*bar), width=1.5, fill=YELLOW, close=True) for bar in bars),
         line((70, base), (600, base), stroke=GREY, width=2), curve(lambda v: base - height(v), 90, 570),
         line(*box(x, y), stroke=RED, width=4, close=True), label(x + wide / 2, 210, '*f*{(}*x*{)}', 'middle', 18),
         label(x + wide / 2, 333, '{Δ}*x*', 'middle', 22, RED), label(left, 333, '*a*', 'middle', 24), label(left + 8 * wide, 333, '*b*', 'middle', 24))


def distance_area():
    o = (110, 310)
    p = plane(o, 130, 40)
    end = p(3, 6)
    save('luas-jarak', area(o, end, p(3, 0)), axes(o, o[0], 610, 30, 310), guide((o[0], end[1]), end), line(end, p(3, 0), width=2),
         line(o, p(3.3, 6.6), width=4), dot(end), label(p(2.1, 0)[0], 262, 'jarak = {9} m', 'middle'),
         label(98, end[1] + 8, '{6}', 'end', 22), label(end[0], 340, '{3}', 'middle', 22), label(384, 120, '*v*{ = 2}*t*', 'end', 22),
         label(124, 40, '*v* (m/detik)', size=20), label(608, 340, '*t* (detik)', 'end', 20))


def area_below():
    o = (150, 140)
    p = plane(o, 140, 80)
    save('luas-bawah-sumbu', area(o, p(2, 0), p(0, -2)), axes(o, 80, 600, 24, 335), line(p(0, -2), p(3.1, 1.1), width=4),
         label(p(.62, 0)[0], 196, 'luas = {2}', 'middle'), label(340, 270, 'integral = {−2}', fill=RED),
         label(138, 308, '{−2}', 'end', 22), label(p(2, 0)[0] + 4, 168, '{2}', size=22), label(598, 166, '*x*', 'end', 22),
         label(536, 62, '*y*{ = }*x*{ − 2}', 'end', 22))


def biased_and_random():
    spot = lambda left, i: (left + 24 * (i % 10), 40 + 24 * (i // 10))
    clump = {0, 1, 2, 3, 10, 11, 12, 13, 20, 21, 22, 23}
    spread = {4, 11, 18, 27, 32, 45, 49, 56, 63, 78, 81, 95}
    save('sampel-acak', *(circle(spot(left, i), 8, fill=RED if i in chosen else '#fff', stroke=RED if i in chosen else GREY, width=2)
                          for left, chosen in ((52, clump), (372, spread)) for i in range(100)),
         label(160, 306, 'bias', 'middle'), label(160, 336, 'dari satu kelompok saja', 'middle', 20),
         label(480, 306, 'acak', 'middle'), label(480, 336, 'dari seluruh populasi', 'middle', 20))


def travel_bars():
    left, unit = 160, 21
    rows = [('motor', 18, 45), ('jalan kaki', 10, 25), ('angkot', 8, 20), ('mobil', 4, 10)]
    shapes = []
    for i, (name, count, percent) in enumerate(rows):
        y, end = 42 + 72 * i, left + unit * count
        shapes += [area((left, y), (end, y), (end, y + 46), (left, y + 46)), label(left - 14, y + 31, name, 'end', 22),
                   label(end + 12, y + 31, f'{{{count}}}', size=22), label(left + 12, y + 31, f'{{{percent}%}}', size=22)]
    save('cara-berangkat', *shapes, line((left, 26), (left, 320), stroke=GREY, width=2))


def balance():
    x, beam = lambda value: 320 + 75 * (value - 13), 220
    save('rata-rata-seimbang', line((60, beam), (580, beam), width=6),
         line((320, beam + 5), (290, 282), (350, 282), width=3, fill=YELLOW, close=True),
         *(circle((x(value), beam - 20 - 34 * level), 15, fill=RED, stroke='#fff', width=2)
           for value, level in ((10, 0), (12, 0), (12, 1), (15, 0), (16, 0))),
         *(label(x(value), 254, f'{{{value}}}', 'middle', 22) for value in (10, 12, 15, 16)),
         label(320, 318, 'rata-rata {13}', 'middle'), label(320, 70, 'uang saku (ribu rupiah)', 'middle', 20))


def extreme_value():
    x, y = lambda value: 60 + 6 * value, 210
    small = lambda value, level=0: circle((x(value), y - 9 - 13 * level), 6, fill=RED, stroke='#fff', width=1)
    save('nilai-ekstrem', line((x(0), y), (x(90), y), stroke=GREY, width=2),
         *(line((x(v), y), (x(v), y + 8), stroke=GREY, width=2) + label(x(v), y + 34, f'{{{v}}}', 'middle', 20) for v in (0, 30, 60, 90)),
         *(small(*item) for item in ((10,), (12,), (12, 1), (15,), (16,), (85,))),
         line((x(13.5), 100), (x(13.5), y - 30)), label(x(13.5) - 4, 86, 'median {13,5}', 'middle', 22),
         line((x(25), 150), (x(25), y), stroke=RED), label(x(25) + 12, 160, 'rata-rata {25}', size=22, fill=RED),
         label(x(85), y - 30, 'teman baru', 'middle', 20), label(320, 300, 'uang saku (ribu rupiah)', 'middle', 20))


def waiting_times():
    x = lambda minutes: 90 + 42 * minutes
    shapes = []
    for name, base, data in (('A', 140, ((6, 0), (7, 0), (7, 1), (7, 2), (8, 0))), ('B', 270, ((3, 0), (5, 0), (7, 0), (9, 0), (11, 0)))):
        shapes += [line((x(0), base), (x(12), base), stroke=GREY, width=2), label(70, base + 6, f'Jalur {name}', 'end', 20),
                   *(circle((x(v), base - 14 - 25 * level), 11, fill=RED, stroke='#fff', width=2) for v, level in data)]
    save('menunggu-angkot', guide((x(7), 52), (x(7), 270)), *shapes, label(x(7), 40, 'rata-rata {7}', 'middle', 22),
         *(label(x(v), 300, f'{{{v}}}', 'middle', 22) for v in (0, 3, 5, 7, 9, 11)), label(x(6), 336, 'lama menunggu (menit)', 'middle', 20))


def quartiles():
    data, x, y = (2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 30), lambda i: 70 + 50 * i, 170
    marks = {2: 'Q1', 5: 'Q2', 8: 'Q3'}
    brace = lambda a, b: line((x(a) - 16, 204), (x(a) - 16, 214), (x(b) + 16, 214), (x(b) + 16, 204), width=2)
    save('kuartil', *(circle((x(i), y - 8), 22, fill=YELLOW, stroke='none', width=0) for i in marks),
         *(label(x(i), y, f'{{{value}}}', 'middle', 24) for i, value in enumerate(data)),
         *(line((x(i), 104), (x(i), 134), stroke=RED) + label(x(i) - 6, 92, f'*Q*', 'middle', 26, RED)
           + label(x(i) + 7, 98, f'{{{name[1]}}}', size=17, fill=RED) for i, name in marks.items()),
         label(x(5), 54, 'median', 'middle', 22), brace(0, 4), brace(6, 10),
         label(x(2), 246, 'setengah bawah', 'middle', 22), label(x(8), 246, 'setengah atas', 'middle', 22))


def box_plot():
    x, mid, axis = lambda value: 50 + 17 * value, 150, 250
    save('diagram-kotak-garis', line((x(0), axis), (x(32), axis), stroke=GREY, width=2),
         *(line((x(v), axis), (x(v), axis + 8), stroke=GREY, width=2) + label(x(v), axis + 34, f'{{{v}}}', 'middle', 20)
           for v in (2, 5, 8, 30)), label(x(12) + 5, axis + 34, '{12}', 'end', 20), label(x(13) - 2, axis + 34, '{13}', size=20),
         *(line((x(v), axis), (x(v), axis + 8), stroke=GREY, width=2) for v in (12, 13)),
         line((x(2), mid), (x(5), mid)), line((x(12), mid), (x(13), mid)),
         *(line((x(v), mid - 18), (x(v), mid + 18)) for v in (2, 13)),
         line((x(5), mid - 38), (x(12), mid - 38), (x(12), mid + 38), (x(5), mid + 38), fill=YELLOW, close=True),
         line((x(8), mid - 38), (x(8), mid + 38), width=5), dot((x(30), mid)), label(x(30), mid - 22, 'pencilan', 'middle', 22, RED),
         guide((x(22.5), 84), (x(22.5), axis)), label(x(22.5), 70, 'batas atas {22,5}', 'middle', 20),
         label(x(8), 96, 'median', 'middle', 20), label(320, 326, 'lama menunggu (menit)', 'middle', 20))


def dice_events():
    left, right = (255, 175), (385, 175)
    half = math.degrees(math.acos(65 / 115))
    (x1, y1), (x2, y2) = at(left, 115, half), at(left, 115, -half)
    save('genap-atau-lebih', line((60, 28), (580, 28), (580, 332), (60, 332), stroke=GREY, width=2, close=True),
         f'<path d="M{x1:.1f} {y1:.1f}A115 115 0 0 1 {x2:.1f} {y2:.1f}A115 115 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{YELLOW}"/>',
         circle(left, 115), circle(right, 115), label(196, 150, '{2}', 'middle', 30), label(196, 220, '{4}', 'middle', 30),
         label(320, 186, '{6}', 'middle', 30, RED), label(444, 186, '{5}', 'middle', 30),
         label(100, 300, '{1}', 'middle', 30), label(540, 300, '{3}', 'middle', 30),
         label(160, 58, 'genap', 'middle', 22), label(480, 58, 'lebih dari {4}', 'middle', 22))


def marble_tree():
    start, reds, blues = (50, 180), (240, 100), (240, 260)
    ends = [(430, 52), (430, 140), (430, 220), (430, 308)]
    ball = lambda p, red: circle(p, 14, fill=RED if red else '#fff', stroke=RED if red else INK)
    save('dua-bola', line(start, blues), line(reds, ends[1]), line(blues, ends[2]), line(blues, ends[3]),
         line(start, reds, ends[0], stroke=RED, width=5), circle(start, 6, fill=INK), ball(reds, True), ball(blues, False),
         *(ball(p, i in (0, 2)) for i, p in enumerate(ends)),
         label(134, 124, '{3/5}', 'end', 22, RED), label(134, 252, '{2/5}', 'end', 22),
         label(326, 62, '{2/4}', 'end', 22, RED), label(326, 150, '{2/4}', 'end', 22),
         label(326, 226, '{3/4}', 'end', 22), label(326, 312, '{1/4}', 'end', 22),
         label(456, 60, 'merah, merah', size=20, fill=RED), label(456, 147, 'merah, biru', size=20),
         label(456, 227, 'biru, merah', size=20), label(456, 315, 'biru, biru', size=20))


def scatter_line():
    o = (100, 300)
    p = lambda hours, score: (o[0] + 82 * hours, o[1] - 6.2 * (score - 50))
    fit = lambda hours: 52.5 + 6.5 * hours
    save('diagram-pencar', axes(o, o[0], 610, 40, 300), line(p(.6, fit(.6)), p(5.5, fit(5.5)), width=4),
         *(dot(p(*pair)) for pair in ((1, 60), (2, 65), (3, 70), (4, 80), (5, 85))),
         *(label(p(v, 50)[0], 328, f'{{{v}}}', 'middle', 22) for v in range(1, 6)),
         *(label(88, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (50, 60, 70, 80)),
         label(114, 50, 'nilai', size=20), label(608, 350, 'lama belajar (jam)', 'end', 20),
         label(330, 122, 'garis regresi', 'end', 22))


def correlation_patterns():
    xs = (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)
    wobble = (.12, -.14, .1, -.08, .13, -.12, .08, -.13, .1)
    panels = ((110, 'naik', 'dekat {1}', lambda x: .8 * x, wobble), (320, 'turun', 'dekat {−1}', lambda x: -.8 * x, wobble),
              (530, 'huruf U', 'dekat {0}', lambda x: 1.6 * x * x - .8, (0,) * 9))
    save('pola-korelasi', *(line((c - 84, 50), (c - 84, 230), (c + 84, 230), stroke=GREY, width=2)
                            + ''.join(circle((c + 68 * x, 140 - 74 * (f(x) + w)), 6, fill=RED, stroke='#fff', width=1) for x, w in zip(xs, noise))
                            + label(c, 272, name, 'middle', 22) + label(c, 306, '*r* ' + value, 'middle', 22) for c, name, value, f, noise in panels))


def box(x, y, wide, high, fill='#fff', width=3):
    return line((x, y), (x + wide, y), (x + wide, y + high), (x, y + high), fill=fill, width=width, close=True)


def two_brackets():
    x, y, side, three, two = 170, 70, 170, 102, 68
    save('luas-dua-kurung', box(x, y, side, side, YELLOW), box(x + side, y, three, side), box(x, y + side, side, two), box(x + side, y + side, three, two),
         label(x + side / 2, y + 95, '*x*{²}', 'middle', 30), label(x + side + three / 2, y + 95, '{3}*x*', 'middle', 28),
         label(x + side / 2, y + side + 43, '{2}*x*', 'middle', 28), label(x + side + three / 2, y + side + 43, '{6}', 'middle', 28),
         label(x + side / 2, 54, '*x*', 'middle', 26), label(x + side + three / 2, 54, '{3}', 'middle', 26),
         label(152, y + 93, '*x*', 'end', 26), label(152, y + side + 42, '{2}', 'end', 26))


def square_of_sum():
    x, y, a, b = 185, 66, 170, 90
    save('kuadrat-jumlah', box(x, y, a, a, YELLOW), box(x + a, y, b, a), box(x, y + a, a, b), box(x + a, y + a, b, b, YELLOW),
         label(x + a / 2, y + 95, '*a*{²}', 'middle', 30), label(x + a + b / 2, y + 95, '*ab*', 'middle', 28, RED),
         label(x + a / 2, y + a + 54, '*ab*', 'middle', 28, RED), label(x + a + b / 2, y + a + 54, '*b*{²}', 'middle', 28),
         label(x + a / 2, 50, '*a*', 'middle', 26), label(x + a + b / 2, 50, '*b*', 'middle', 26),
         label(167, y + 93, '*a*', 'end', 26), label(167, y + a + 53, '*b*', 'end', 26))


def scales():
    pan = lambda c: line((c, 92), (c - 95, 220), width=2) + line((c, 92), (c + 95, 220), width=2) + line((c - 110, 220), (c + 110, 220), width=6)
    save('timbangan', line((320, 92), (320, 310), width=6), line((240, 312), (400, 312), width=6), line((160, 92), (480, 92), width=6),
         circle((320, 92), 9, fill=INK), pan(160), pan(480),
         box(88, 169, 66, 48), box(160, 169, 78, 48, YELLOW), box(430, 169, 100, 48),
         label(121, 201, '{150}', 'middle', 24), label(199, 201, '{25}*x*', 'middle', 24), label(480, 201, '{400}', 'middle', 24),
         label(160, 260, 'ruas kiri', 'middle', 22), label(480, 260, 'ruas kanan', 'middle', 22))


def canteen_lines():
    o = (90, 285)
    p = plane(o, 26, 21)
    meet = p(12, 5)
    save('harga-kantin', axes(o, o[0], 615, 30, 285), guide((o[0], meet[1]), meet, (meet[0], o[1])),
         line(p(8.8, 11.4), p(14.5, 0), width=4), line(p(0, 9), p(19.5, 2.5), stroke=RED, width=4), circle(meet, 8, fill=INK, stroke='#fff', width=2),
         label(p(9.5, 10)[0] + 14, 82, '{2}*n*{ + }*t*{ = 29}', size=22), label(p(16, 0)[0], 190, '*n*{ + 3}*t*{ = 27}', size=22, fill=RED),
         label(meet[0] + 12, meet[1] - 14, '{(12, 5)}', size=22),
         label(meet[0], 314, '{12}', 'middle', 22), label(78, meet[1] + 8, '{5}', 'end', 22), label(78, p(0, 9)[1] + 8, '{9}', 'end', 22),
         label(104, 44, 'es teh, *t* (ribu rupiah)', size=20), label(612, 347, 'nasi goreng, *n* (ribu rupiah)', 'end', 20))


def line_pairs():
    shapes = []
    for c, name, count in ((110, 'berpotongan', 'satu penyelesaian'), (320, 'sejajar', 'tidak ada'), (530, 'berimpit', 'tak hingga banyak')):
        shapes += [line((c - 84, 50), (c - 84, 230), (c + 84, 230), stroke=GREY, width=2),
                   label(c, 272, name, 'middle', 22), label(c, 304, count, 'middle', 20)]
    save('letak-dua-garis', *shapes, line((40, 200), (184, 80), width=4), line((40, 90), (184, 190), stroke=RED, width=4),
         circle((112, 140), 7, fill=INK, stroke='#fff', width=2),
         line((250, 170), (370, 70), width=4), line((270, 210), (390, 110), stroke=RED, width=4),
         line((460, 200), (604, 80), width=11), line((460, 200), (604, 80), stroke=RED, width=4))


def difference_of_squares():
    x, y, side, cut = 70, 80, 180, 60
    rest, left = side - cut, 368
    save('selisih-kuadrat', area((x, y), (x + side, y), (x + side, y + rest), (x, y + rest)), box(x, y + rest, rest, cut, '#fff'),
         line((x, y), (x + side, y), (x + side, y + rest), (x + rest, y + rest), (x + rest, y + side), (x, y + side), close=True),
         line((x + side, y + rest), (x + side, y + side), (x + rest, y + side), stroke=GREY, width=2, dash='2 7'),
         label(x + side / 2, 64, '*x*', 'middle', 26), label(54, y + 97, '*x*', 'end', 26),
         label(x + rest + cut / 2, y + side + 28, '{3}', 'middle', 24), label(x + side + 12, y + rest + 38, '{3}', size=24),
         label(x + side / 2, 330, '*x*{² − 9}', 'middle', 28), arrow((282, 160), (330, 160)),
         box(left, y + 20, side, rest, YELLOW), box(left + side, y + 20, cut, rest),
         label(left + side / 2, 84, '*x*', 'middle', 26), label(left + side + cut / 2, 84, '{3}', 'middle', 24),
         label(left + (side + cut) / 2, 252, 'tinggi *x*{ − 3}', 'middle', 22), label(left + (side + cut) / 2, 330, '{(}*x*{ − 3)(}*x*{ + 3)}', 'middle', 28))


def park():
    x, y, unit = 180, 90, 37
    save('taman', box(x, y, 5 * unit, 5 * unit, YELLOW), box(x + 5 * unit, y, 3 * unit, 5 * unit, YELLOW),
         label(x + 2.5 * unit, 74, '*x*', 'middle', 28), label(x + 6.5 * unit, 74, '{3}', 'middle', 26),
         label(162, y + 2.5 * unit + 8, '*x*', 'end', 28), label(x + 4 * unit, 316, 'luas seluruhnya {40} m²', 'middle'))


def discriminant():
    shapes = []
    for c, sign, count, lift in ((110, '>', 'dua jawaban', -60), (320, '=', 'satu jawaban', 0), (530, '<', 'tidak ada', 40)):
        bottom = 170 - lift
        shapes += [line((c - 88, 170), (c + 88, 170), stroke=GREY, width=2),
                   curve(lambda x: bottom - .032 * (x - c) ** 2, c - math.sqrt((bottom - 40) / .032), c + math.sqrt((bottom - 40) / .032)),
                   label(c, 280, f'*D*{{ {sign} 0}}', 'middle', 24), label(c, 314, count, 'middle', 20)]
        if lift <= 0:
            reach = math.sqrt(-lift / .032)
            shapes += [dot((c + side, 170)) for side in ({-reach, reach} if lift else {0})]
    save('diskriminan', *shapes)


def flipped_order():
    x = lambda value: 320 + 48 * value
    row = lambda y, values, text: (line((x(-6), y), (x(6), y), stroke=GREY, width=2) + line((x(0), y - 7), (x(0), y + 7), stroke=GREY, width=2)
                                   + label(x(0), y + 34, '{0}', 'middle', 22) + ''.join(dot((x(v), y)) + label(x(v), y + 34, f'{{{v}}}'.replace('-', '−'), 'middle', 22) for v in values)
                                   + label(320, y - 34, text, 'middle', 26))
    save('tanda-berbalik', row(90, (2, 5), '{2 < 5}'), label(320, 182, 'dikali {−1}', 'middle', 22, RED), row(286, (-2, -5), '{−2 > −5}'))


def interval():
    x, y = lambda value: 320 + 62 * value, 175
    save('dua-batas', line((x(-4.5), y), (x(4.5), y), stroke=GREY, width=2),
         *(line((x(v), y - 7), (x(v), y + 7), stroke=GREY, width=2) + label(x(v), y + 42, f'{{{v}}}'.replace('-', '−'), 'middle', 22) for v in range(-4, 5)),
         line((x(-2), y), (x(3), y), stroke=RED, width=7), circle((x(-2), y), 10, fill=RED, stroke=RED), circle((x(3), y), 10, fill='#fff', stroke=RED, width=4),
         label(x(.5), 84, '{−2 ≤ }*x*{ < 3}', 'middle', 28), label(x(-2), 134, 'termasuk', 'middle', 20), label(x(3), 134, 'tidak termasuk', 'middle', 20))


def quadratic_sign():
    o = (300, 170)
    p = plane(o, 62, 20)
    f = lambda v: v * v - v - 6
    inside = [p(-2 + 5 * i / 60, f(-2 + 5 * i / 60)) for i in range(61)]
    save('tanda-kuadrat', area(*inside), axes(o, 60, 600, 24, 330), curve(lambda x: p(0, f((x - 300) / 62))[1], p(-3.2, 0)[0], p(4.2, 0)[0]),
         line(p(-2, 0), p(3, 0), stroke=RED, width=6), hole(p(-2, 0)), hole(p(3, 0)),
         label(p(-2, 0)[0] - 12, 200, '{−2}', 'end', 22), label(p(3, 0)[0] + 14, 200, '{3}', size=22),
         label(p(-3, 0)[0] - 26, 130, 'positif', 'end', 20), label(p(4, 0)[0] + 20, 130, 'positif', size=20), label(p(1, 0)[0] + 10, 236, 'negatif', 'middle', 22, RED),
         label(420, 316, '*y*{ = }*x*{² − }*x*{ − 6}', size=22), label(598, 160, '*x*', 'end', 22))


def ellipse(center, across, high, fill='#fff', width=3):
    return f'<ellipse cx="{center[0]:.1f}" cy="{center[1]:.1f}" rx="{across}" ry="{high}" fill="{fill}" stroke="{INK}" stroke-width="{width}"/>'


def direction(start, end):
    return math.degrees(math.atan2(start[1] - end[1], end[0] - start[0])) % 360


def crossing_lines():
    c = (320, 180)
    save('sudut-berpotongan', arc(c, 62, 0, 65, wedge=YELLOW), arc(c, 62, 180, 245, wedge=YELLOW),
         line((90, 180), (550, 180), width=4), line(at(c, 160, 65), at(c, 160, 245), width=4),
         label(388, 142, '{65°}', size=24), label(252, 236, '{65°}', 'end', 24),
         label(288, 126, '{115°}', 'end', 24, RED), label(352, 252, '{115°}', size=24, fill=RED))


def parallel_rails():
    top, bottom = (355, 115), (355 - 140 / math.tan(math.radians(65)), 255)
    save('rel-sejajar', *(arc(c, 46, a, a + 65, wedge=YELLOW) for c, a in ((top, 0), (top, 180), (bottom, 0))),
         line((80, 115), (560, 115), width=4), line((80, 255), (560, 255), width=4),
         line(at(top, 95, 65), at(bottom, 95, 245), stroke=RED, width=4),
         label(410, 98, '*A*{ = 65°}', size=22), label(298, 146, '*B*{ = 65°}', 'end', 22), label(372, 146, '*D*{ = 115°}', size=22),
         label(346, 238, '*C*{ = 65°}', size=22), label(90, 98, 'rel', size=20), label(90, 238, 'rel', size=20),
         label(at(top, 95, 65)[0] + 14, 40, 'jalan', size=20, fill=RED))


def angle_sum():
    a, b, c = (130, 290), (510, 290), (270, 90)
    left, right = direction(a, c), 180 - direction(b, c)
    save('jumlah-sudut-segitiga', arc(a, 58, 0, left, wedge=YELLOW), arc(c, 58, 180, 180 + left, wedge=YELLOW),
         arc(b, 70, 180 - right, 180), arc(c, 70, 360 - right, 360), line((60, 90), (580, 90), stroke=GREY, dash='10 8'), line(a, b, c, close=True, width=4),
         label(210, 272, '*α*', 'middle', 26), label(200, 128, '*α*', 'middle', 26), label(424, 276, '*β*', 'middle', 26, RED),
         label(356, 124, '*β*', 'middle', 26, RED), label(277, 150, '*γ*', 'middle', 26), label(578, 76, 'sejajar alas', 'end', 20))


def base_and_height():
    a, b, top, foot = (130, 280), (510, 280), (250, 80), (250, 280)
    save('alas-tinggi', line(a, b, top, fill=YELLOW, close=True, width=4), line(a, b, (510, 80), (130, 80), stroke=GREY, width=2, close=True),
         line(top, foot, stroke=RED, dash='10 8', width=4), line((250, 258), (272, 258), (272, 280), width=2), line(a, b, top, close=True, width=4),
         label(264, 200, 'tinggi', size=22, fill=RED), label(320, 316, 'alas', 'middle', 24))


def ladder():
    foot, top, corner = (333.5, 310), (400, 82), (400, 310)
    save('tangga-dinding', line((400, 40), (400, 310), stroke=GREY, width=10), line((180, 314), (520, 314), stroke=GREY, width=10),
         line((374, 308), (374, 288), (394, 288), width=2), line(foot, top, stroke=RED, width=6),
         label(352, 190, '{2,5} m', 'end', 24, RED), label(420, 200, '*t*', size=28), label(366, 348, '{0,7} m', 'middle', 22),
         label(414, 58, 'dinding', size=20))


def two_squares():
    a, b, y = 85, 155, 56
    side, l, r = a + b, 60, 340
    save('bukti-pythagoras', box(l, y, side, side), line((l + a, y), (l + side, y + a), (l + b, y + side), (l, y + b), fill=YELLOW, close=True),
         box(r, y, side, side), box(r, y, a, a, YELLOW), box(r + a, y + a, b, b, YELLOW),
         line((r + a, y + a), (r + side, y)), line((r, y + side), (r + a, y + a)),
         label(l + side / 2, y + side / 2 + 10, '*c*{²}', 'middle', 32), label(r + a / 2, y + a / 2 + 9, '*a*{²}', 'middle', 26),
         label(r + a + b / 2, y + a + b / 2 + 10, '*b*{²}', 'middle', 32),
         *(label(x + a / 2, 42, '*a*', 'middle', 24) + label(x + a + b / 2, 42, '*b*', 'middle', 24) for x in (l, r)),
         label(l - 14, y + b / 2 + 6, '*b*', 'end', 24), label(l - 14, y + b + a / 2 + 6, '*a*', 'end', 24),
         label(l + side / 2, 330, 'sisa: satu persegi', 'middle', 20), label(r + side / 2, 330, 'sisa: dua persegi', 'middle', 20))


def shadows():
    ground, pole, person = 290, (120, 50), (440, 242)
    tips = (300, ground), (476, ground)
    slope = direction(tips[0], pole)
    save('bayangan-tiang', *(arc(tip, size, slope, 180, wedge=YELLOW) for tip, size in zip(tips, (48, 20))),
         line((60, ground), (590, ground), stroke=GREY, width=2), line(pole, tips[0], stroke=RED, dash='10 8'), line(person, tips[1], stroke=RED, width=2),
         line((120, ground), pole, width=6), line((120, ground), tips[0], width=5), line((440, ground), (440, 254), width=5), circle((440, 249), 7, fill=INK, width=0),
         line((440, ground), tips[1], width=5), label(102, 178, '*t*', 'end', 28), label(210, 322, '{6} m', 'middle', 22),
         label(424, 272, '{1,6} m', 'end', 22), label(458, 322, '{1,2} m', 'middle', 22), label(232, 150, 'sinar matahari', size=20, fill=RED))


def nested_triangles():
    a, b, c = (300, 50), (110, 295), (520, 295)
    d, e = ((a[0] + 2 * (q[0] - a[0]) / 3, a[1] + 2 * (q[1] - a[1]) / 3) for q in (b, c))
    save('segitiga-bersarang', line(a, d, e, fill=YELLOW, close=True), line(a, b, c, close=True, width=4), line(d, e, stroke=RED, width=5),
         label(300, 38, '*A*', 'middle', 26), label(94, 306, '*B*', 'end', 26), label(536, 306, '*C*', size=26),
         label(d[0] - 14, d[1] + 4, '*D*', 'end', 26), label(e[0] + 14, e[1] + 4, '*E*', size=26),
         label(222, 132, '{4}', 'end', 26), label(150, 278, '{2}', 'middle', 26), label(310, d[1] - 14, '{6}', 'middle', 26, RED), label(315, 334, '{?}', 'middle', 28))


def scaled_area():
    unit, x, y = 72, 340, 50
    save('luas-skala', box(120, y + 2 * unit, unit, unit, YELLOW), *(box(x + unit * i, y + unit * j, unit, unit, YELLOW if (i, j) == (0, 2) else '#fff') for i in range(3) for j in range(3)),
         label(104, y + 2.5 * unit + 8, '{1}', 'end', 24), label(x - 16, y + 1.5 * unit + 8, '{3}', 'end', 24),
         label(156, 308, 'luas {1}', 'middle'), label(x + 1.5 * unit, 308, 'luas {9}', 'middle'))


def sliced_circle():
    c, r, y = (130, 165), 95, 118
    step, tall = 2 * r * math.sin(math.radians(15)), r * math.cos(math.radians(15))
    def slice_at(center, start, fill):
        (x1, y1), (x2, y2) = at(center, r, start), at(center, r, start + 30)
        return (f'<path d="M{center[0]:.1f} {center[1]:.1f}L{x1:.1f} {y1:.1f}A{r} {r} 0 0 0 {x2:.1f} {y2:.1f}Z" '
                f'fill="{fill}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    x = 285
    save('potongan-lingkaran', *(slice_at(c, 30 * i, '#fff' if i < 6 else YELLOW) for i in range(12)),
         *(slice_at((x + step * i, y), 255, YELLOW) for i in range(6)), *(slice_at((x + step * (i + .5), y + tall), 75, '#fff') for i in range(6)),
         line((x - step / 2, 238), (x + step * 5.5, 238), stroke=RED, width=3), label(x + step * 2.5, 270, 'alas = *πr*', 'middle', 24, RED),
         label(x + step * 5.5 + 30, 172, '*r*', size=26), label(130, 296, 'keliling = {2}*πr*', 'middle', 22))


def inscribed_angle():
    o, r = (320, 178), 145
    a, b, c = at(o, r, 215), at(o, r, 325), at(o, r, 100)
    save('sudut-keliling', arc(o, 40, 215, 325, wedge=YELLOW), arc(c, 52, direction(c, a), direction(c, b), wedge=YELLOW), circle(o, r),
         arc(o, r, 215, 325, width=6), line(a, o, b, width=4), line(a, c, b, stroke=RED, width=4), circle(o, 5, fill=INK),
         label(o[0], o[1] + 66, '{110°}', 'middle', 24), label(c[0] + 6, c[1] + 82, '{55°}', 'middle', 24, RED),
         label(a[0] - 14, a[1] + 18, '*A*', 'end', 26), label(b[0] + 14, b[1] + 18, '*B*', size=26))


def cylinder(x, top, radius, high, fill='#fff'):
    flat = radius * .28
    body = (f'<path d="M{x - radius} {top}V{top + high}A{radius} {flat:.1f} 0 0 0 {x + radius} {top + high}V{top}" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
    return body + ellipse((x, top), radius, round(flat, 1), fill)


def cylinder_net():
    r, high, x, y = 36, 123, 320, 118
    wide = 2 * math.pi * r
    save('jaring-tabung', cylinder(140, y, r, high, YELLOW), arrow((215, y + high / 2), (275, y + high / 2)), box(x, y, wide, high, YELLOW),
         circle((x + wide / 2, y - r - 1.5), r, fill=YELLOW), circle((x + wide / 2, y + high + r + 1.5), r, fill=YELLOW),
         line((x + wide / 2, y - r), (x + wide / 2 + r, y - r), width=2), label(x + wide / 2 + 46, y - r + 8, '*r*', size=26),
         line((x, y + 4), (x + wide, y + 4), stroke=RED, width=5), label(x + 6, y - 14, '{2}*πr*', size=26, fill=RED), label(x + wide + 16, y + high / 2 + 8, '*t*', size=28),
         label(90, y + high / 2 + 8, '*t*', 'end', 28))


def cones_fill_cylinder():
    r, high, top = 48, 150, 80
    cone = lambda x: (f'<path d="M{x - r} {top + high}L{x} {top}L{x + r} {top + high}A{r} 13.4 0 0 1 {x - r} {top + high}Z" fill="{YELLOW}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    save('kerucut-tabung', *(cone(x) for x in (80, 200, 320)), arrow((392, 165), (452, 165)), cylinder(530, top, r, high, YELLOW),
         label(200, 296, 'tiga kerucut', 'middle', 24), label(530, 296, 'satu tabung', 'middle', 24))


def paper_stacks():
    base, shapes = 290, []
    for i in range(5):
        x, sheets = 60 + 112 * i, 2 ** i
        shapes += [box(x, base - 13 * (j + 1), 72, 13, YELLOW, 2) for j in range(sheets)]
        shapes += [label(x + 36, base - 13 * sheets - 14, f'{{{sheets}}}', 'middle', 24), label(x + 36, 320, f'{{{i}}}', 'middle', 22)]
    save('lipat-kertas', *shapes, label(320, 348, 'banyak lipatan', 'middle', 20), label(60, 60, 'banyak lapis', size=20))


def falling_powers():
    shapes = []
    for i, (power, value) in enumerate((('3', '8'), ('2', '4'), ('1', '2'), ('0', '1'), ('−1', '1/2'), ('−2', '1/4'))):
        x = 65 + 102 * i
        shapes += [box(x - 38, 92, 76, 110, YELLOW if power == '0' else '#fff', 2), label(x - 6, 132, '{2}', 'middle', 28), label(x + 2, 118, f'{{{power}}}', size=17),
                   label(x, 184, f'{{{value}}}', 'middle', 28)]
        if i < 5:
            shapes += [arrow((x + 14, 226), (x + 88, 226)), label(x + 51, 258, '{: 2}', 'middle', 22, RED)]
    save('pangkat-turun', *shapes)


def square_of_fifty():
    c, h = (320, 180), 142
    top, right, bottom, left = (320, 180 - h), (320 + h, 180), (320, 180 + h), (320 - h, 180)
    save('persegi-lima-puluh', line(top, right, bottom, left, fill=YELLOW, close=True, width=4), line(top, bottom, width=2), line(left, right, width=2),
         line((320, 162), (338, 162), (338, 180), width=2), label(306, 112, '{5}', 'end', 24), label(252, 172, '{5}', 'middle', 24),
         label(364, 146, '{12,5}', 'middle', 22), label(408, 98, '{5√2}', size=28, fill=RED), line((449, 76.5), (466, 76.5), stroke=RED, width=1.6), label(470, 290, 'luas {50}', size=24))


def compound_interest():
    o = (90, 300)
    p = plane(o, 16, 43)
    save('bunga-majemuk', axes(o, o[0], 600, 34, 300), *(guide(p(0, v), p(30, v)) for v in (2, 4)),
         line(p(0, 1), p(30, 2.8), width=4), curve(lambda x: p(0, 1.06 ** ((x - 90) / 16))[1], 90, 570, stroke=RED), dot(p(30, 1.06 ** 30)), circle(p(30, 2.8), 7, fill=INK, stroke='#fff', width=2),
         *(label(76, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (0, 1, 2, 4)), *(label(p(v, 0)[0], 328, f'{{{v}}}', 'middle', 22) for v in (10, 20, 30)),
         label(556, 58, '{5,74}', 'end', 22, RED), label(586, p(0, 2.8)[1] + 8, '{2,8}', size=22),
         label(430, 108, 'bunga majemuk', 'end', 22, RED), label(480, 240, 'bunga tunggal', 'middle', 22),
         label(104, 44, 'tabungan (juta rupiah)', size=20), label(608, 352, 'tahun', 'end', 20))


def half_life():
    o = (90, 300)
    p = plane(o, 19, .6)
    points = [(6 * i, 400 / 2 ** i) for i in range(5)]
    save('waktu-paruh', axes(o, o[0], 600, 34, 300), *(guide((o[0], p(*q)[1]), p(*q), (p(*q)[0], o[1])) for q in points[1:4]),
         curve(lambda x: 300 - 240 * .5 ** ((x - 90) / 114), 90, 580), *(dot(p(*q)) for q in points),
         *(label(76, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (100, 200, 400)), *(label(p(v, 0)[0], 328, f'{{{v}}}', 'middle', 22) for v in (6, 12, 18, 24)),
         label(p(18, 0)[0] + 10, 254, '{50}', size=22), label(p(24, 0)[0] + 6, 268, '{25}', 'middle', 22),
         label(118, 44, 'sisa (mg)', size=20), label(608, 352, 'waktu (jam)', 'end', 20))


def log_round_trip():
    left, right = (150, 180), (490, 180)
    save('bolak-balik-log', circle(left, 46, fill='#fff'), circle(right, 46, fill=YELLOW), label(150, 193, '{3}', 'middle', 38), label(490, 193, '{8}', 'middle', 38),
         arrow((214, 156), (424, 156), stroke=INK), arrow((426, 206), (216, 206)),
         label(320, 98, 'pangkatkan {2}', 'middle', 22), label(320, 134, '{2³ = 8}', 'middle', 26),
         label(320, 248, '{log   8 = 3}', 'middle', 26, RED), label(299, 256, '{2}', 'middle', 17, RED), label(320, 286, 'cari pangkatnya', 'middle', 22, RED))


def mirrored_curves():
    o = (250, 225)
    p = plane(o, 37, 37)
    save('cermin-logaritma', axes(o, 80, 580, 22, 345), line(p(-3, -3), p(5.3, 5.3), stroke=GREY, dash='10 8', width=2),
         line(*(p(x / 20, 2 ** (x / 20)) for x in range(-88, 48)), width=4), line(*(p(2 ** (y / 20), y / 20) for y in range(-62, 63)), stroke=RED, width=4),
         line(p(2, 4), p(4, 2), stroke=GREY, width=2, dash='2 7'),
         *(circle(p(*q), 7, fill=INK, stroke='#fff', width=2) for q in ((0, 1), (2, 4))), dot(p(1, 0)), dot(p(4, 2)),
         label(p(2, 4)[0] - 14, 72, '{(2, 4)}', 'end', 22), label(p(4, 2)[0] + 12, 172, '{(4, 2)}', size=22, fill=RED),
         label(238, 180, '{1}', 'end', 22), label(p(1, 0)[0] + 6, 254, '{1}', size=22),
         label(196, 122, '*y*{ = 2}', 'end', 24), label(198, 110, '*x*', size=17),
         label(490, 190, '*y*{ = log   }*x*', size=24, fill=RED), label(577, 197, '{2}', 'middle', 16, RED), label(p(5.3, 0)[0] + 6, 42, '*y*{ = }*x*', size=20))


def doubling_time():
    o = (90, 300)
    p = plane(o, 30, 96)
    when = math.log(2) / math.log(1.06)
    save('dua-kali-lipat', axes(o, o[0], 600, 30, 300), line((o[0], p(0, 2)[1]), (590, p(0, 2)[1]), stroke=RED), guide(p(when, 2), p(when, 0)),
         curve(lambda x: 300 - 96 * 1.06 ** ((x - 90) / 30), 90, 555), dot(p(when, 2)),
         label(76, p(0, 1)[1] + 8, '{1}', 'end', 22), label(76, p(0, 2)[1] + 8, '{2}', 'end', 22), label(p(when, 0)[0], 330, '{11,9}', 'middle', 22),
         label(p(5, 0)[0], 330, '{5}', 'middle', 22), label(110, 94, '*y*{ = 2}', size=22, fill=RED),
         label(p(6, 0)[0], 208, '*y*{ = 1,06}', size=22), label(p(6, 0)[0] + 88, 196, '*x*', size=16),
         label(104, 40, 'kelipatan tabungan', size=20), label(608, 330, 'tahun', 'end', 20))


def two_scales():
    left, wide = 80, 480
    save('dua-skala', line((left, 110), (580, 110), stroke=GREY, width=2), line((left, 250), (580, 250), stroke=GREY, width=2),
         *(dot((left + wide * v / 1000, 110)) for v in (1000, 100, 10, 1)), *(dot((left + wide * i / 3, 250)) for i in range(4)),
         label(left + 2, 146, '{1, 10}', 'middle', 22), label(left + wide / 10 + 8, 146, '{100}', 'middle', 22), label(left + wide, 146, '{1000}', 'middle', 22),
         *(label(left + wide * i / 3, 288, f'{{{10 ** i}}}', 'middle', 22) for i in range(4)),
         *(label(left + wide * (i + .5) / 3, 234, '{× 10}', 'middle', 22, RED) for i in range(3)),
         label(320, 72, 'garis bilangan biasa', 'middle', 22), label(320, 196, 'skala logaritma', 'middle', 22))


def straightened_growth():
    base, high = 280, 210
    shapes = []
    for x0, name, ticks, rise in ((80, 'sumbu biasa', ((0, '0'), (.5, '500'), (1, '1000')), lambda t: 1000 ** (t - 1)),
                                  (400, 'sumbu logaritma', ((0, '1'), (1 / 3, '10'), (2 / 3, '100'), (1, '1000')), lambda t: t)):
        shapes += [axes((x0, base), x0, x0 + 215, 50, base), *(guide((x0, base - high * v), (x0 + 210, base - high * v)) for v, _ in ticks[1:]),
                   *(label(x0 - 10, base - high * v + 7, f'{{{text}}}', 'end', 20) for v, text in ticks),
                   curve(lambda x: base - high * rise((x - x0) / 200), x0, x0 + 200, stroke=RED), label(x0 + 105, 322, name, 'middle', 22)]
    save('grafik-skala-log', *shapes)


def matchsticks():
    side, tall, base, shapes = 84, 84 * math.sin(math.radians(60)), 220, []
    for x, count in ((50, 1), (190, 2), (390, 3)):
        spot = lambda i: (x + side / 2 * i, base if i % 2 == 0 else base - tall)
        sticks = [(spot(0), spot(1)), (spot(0), spot(2)), (spot(1), spot(2))] + [pair for i in range(1, count) for pair in ((spot(i), spot(i + 2)), (spot(i + 1), spot(i + 2)))]
        for a, b in sticks:
            near, far = [(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])) for t in (.1, .9)]
            shapes += [line(near, far, stroke=YELLOW, width=7), circle(far, 5.5, fill=RED, width=0)]
        shapes.append(label(x + side * (count + 1) / 4, 268, f'{{{2 * count + 1}}} batang', 'middle', 22))
    save('korek-api', *shapes)


def fibonacci_squares():
    u, x0, y0 = 26, 151, 52
    squares = ((0, 0, 8, YELLOW), (8, 0, 5, '#fff'), (10, 5, 3, YELLOW), (8, 6, 2, '#fff'), (8, 5, 1, YELLOW), (9, 5, 1, '#fff'))
    save('persegi-fibonacci', *(box(x0 + u * x, y0 + u * y, u * n, u * n, fill) + label(x0 + u * (x + n / 2), y0 + u * (y + n / 2) + min(12, 5 + n), f'{{{n}}}', 'middle', {8: 40, 5: 34, 3: 28, 2: 24, 1: 18}[n])
                                for x, y, n, fill in squares),
         label(x0 + 6.5 * u, 38, '{13}', 'middle', 24), label(x0 - 14, y0 + 4 * u + 8, '{8}', 'end', 24), label(320, 304, 'luas {13 × 8 = 104}', 'middle', 22))


def dots_on_line():
    o = (90, 300)
    p = plane(o, 80, 10.4)
    save('titik-aritmetika', axes(o, o[0], 610, 34, 300), line(p(.5, 1), p(6.3, 24.2), stroke=GREY, dash='10 8', width=2),
         line(p(3, 11), p(4, 11), p(4, 15), width=2), *(dot(p(n, 4 * n - 1)) for n in range(1, 7)),
         *(label(p(n, 0)[0], 328, f'{{{n}}}', 'middle', 22) for n in range(1, 7)), *(label(76, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (3, 11, 19)),
         label(p(4, 0)[0] + 12, 172, '{+ 4}', size=22, fill=RED), label(p(3.5, 0)[0], 208, '{1}', 'middle', 22),
         label(104, 44, 'nilai suku', size=20), label(608, 352, 'nomor suku, *n*', 'end', 20))


def double_staircase():
    u, x0, y0 = 42, 194, 60
    save('tangga-ganda', *(box(x0 + u * i, y0 + u * j, u, u, YELLOW if i <= j else '#fff', 2) for j in range(5) for i in range(6)),
         line(*(q for j in range(5) for q in ((x0 + u * (j + 1), y0 + u * j), (x0 + u * (j + 1), y0 + u * (j + 1)))), stroke=RED, width=5),
         label(x0 + 3 * u, 46, '{6}', 'middle', 26), label(x0 - 16, y0 + 2.5 * u + 9, '{5}', 'end', 26),
         label(320, 312, '{1 + 2 + 3 + 4 + 5 = 15}', 'middle', 24))


def odd_layers():
    u, x0, y0 = 48, 200, 40
    save('ganjil-persegi', *(box(x0 + u * i, y0 + u * j, u, u, YELLOW if max(i, 4 - j) % 2 == 0 else '#fff', 2) for i in range(5) for j in range(5)),
         *(label(x0 + u * (k + .5), y0 + u * (4 - k + .5) + 9, f'{{{2 * k + 1}}}', 'middle', 26, RED) for k in range(5)),
         label(320, 322, '{1 + 3 + 5 + 7 + 9 = 5²}', 'middle', 24))


def message_tree():
    start, first = (90, 170), [(300, 60), (300, 170), (300, 280)]
    second = [(510, y + d) for _, y in first for d in (-34, 0, 34)]
    save('pesan-berantai', *(line(start, q, width=2) for q in first), *(line(first[i // 3], q, width=2) for i, q in enumerate(second)),
         circle(start, 18, fill=INK), *(circle(q, 15, fill=YELLOW) for q in first), *(circle(q, 11, fill=RED, stroke='#fff', width=2) for q in second),
         label(90, 222, 'kamu', 'middle', 22), label(300, 344, '{3} orang', 'middle', 22), label(510, 350, '{9} orang', 'middle', 22))


def bouncing_ball():
    ground, unit, x, shapes = 290, 112, 90, []
    shapes.append(line((x, ground - 2 * unit), (x, ground), width=4))
    marks = [(x, 2)]
    for n in range(1, 5):
        high = 2 * .8 ** n
        half = 74 * math.sqrt(high / 2)
        peak = x + half
        shapes.append(curve(lambda v: ground - unit * high * (1 - ((v - peak) / half) ** 2), x, peak + half))
        if n < 4:
            marks.append((peak, high))
        x = peak + half
    save('bola-memantul', line((50, ground + 2), (610, ground + 2), stroke=GREY, width=3), *shapes, *(guide((x, ground - unit * h), (x, ground)) for x, h in marks[1:]),
         *(circle((x, ground - unit * h), 11, fill=RED, stroke='#fff', width=2) for x, h in marks),
         label(72, 74, '{2} m', 'end', 22), *(label(x, ground - unit * h - 20, text, 'middle', 22) for (x, h), text in zip(marks[1:], ('{1,6} m', '{1,28} m', '{1,02} m'))))


def chessboard():
    u, x0, y0 = 36, 60, 36
    save('papan-catur', *(box(x0 + u * i, y0 + u * j, u, u, YELLOW if (i + j) % 2 == 0 else '#fff', 1) for i in range(8) for j in range(8)), box(x0, y0, 8 * u, 8 * u, 'none'),
         *(label(x0 + u * (i + .5), y0 + 24, f'{{{2 ** i}}}', 'middle', 17 if i < 7 else 16) for i in range(8)), dot((x0 + 7.5 * u, y0 + 7.5 * u)),
         line((x0 + 7.5 * u + 10, y0 + 7.5 * u), (400, y0 + 7.5 * u), stroke=RED, width=2), label(412, y0 + 7.5 * u + 9, '{2}', size=30, fill=RED), label(429, y0 + 7.5 * u - 5, '{63}', size=18, fill=RED),
         label(456, y0 + 7.5 * u + 8, 'butir', size=22), label(412, y0 + 7.5 * u - 38, 'kotak ke-64', size=22), label(368, 60, 'setiap kotak dua kali', size=22), label(368, 90, 'kotak sebelumnya', size=22))


def halved_square():
    x, y, w, h, shapes = 180, 30, 280, 280, []
    for i in range(1, 8):
        if i % 2:
            shapes.append(box(x, y, w / 2, h, YELLOW if i == 1 else '#fff', 2))
            at_label, x, w = (x + w / 4, y + h / 2), x + w / 2, w / 2
        else:
            shapes.append(box(x, y, w, h / 2, '#fff' if i != 4 else YELLOW, 2))
            at_label, y, h = (x + w / 2, y + h / 4), y + h / 2, h / 2
        if i <= 4:
            shapes.append(label(at_label[0], at_label[1] + (10 if i < 4 else 6), f'{{1/{2 ** i}}}', 'middle', (34, 30, 26, 22)[i - 1]))
    save('persegi-setengah', *shapes, box(180, 30, 280, 280, 'none', 4), label(320, 344, 'luas seluruhnya {1}', 'middle', 22))


def partial_sums():
    o = (90, 300)
    p = plane(o, 72, 220)
    sums = [1 - .5 ** n for n in range(1, 8)]
    save('jumlah-sebagian', axes(o, o[0], 620, 34, 300), line(p(0, 1), p(7.3, 1), stroke=RED), *(line(p(n, 0), p(n, v), stroke=GREY, width=2) for n, v in enumerate(sums, 1)),
         *(circle(p(n, v), 7, fill=INK, stroke='#fff', width=2) for n, v in enumerate(sums, 1)), label(76, 88, '{1}', 'end', 24, RED),
         *(label(p(n, 0)[0] + 10, p(n, v)[1] + 24, text, size=20) for n, v, text in zip((1, 2, 3), sums, ('{1/2}', '{3/4}', '{7/8}'))),
         *(label(p(n, 0)[0], 328, f'{{{n}}}', 'middle', 22) for n in range(1, 8)), label(104, 44, 'jumlah sebagian', size=20), label(612, 352, 'banyak suku', 'end', 20))


def photocopy_cost():
    o = (90, 300)
    p = plane(o, 3.2, 8)
    save('biaya-fotokopi', axes(o, o[0], 610, 34, 300), guide((o[0], p(0, 20)[1]), p(100, 20), p(100, 0)), guide(p(80, 20), p(80, 0)),
         line(p(0, 0), p(100, 25)), line(p(100, 20), p(155, 31)), hole(p(100, 25)), dot(p(80, 20)), dot(p(100, 20)),
         *(label(p(n, 0)[0], 328, f'{{{n}}}', 'middle', 22) for n in (80, 100, 150)), label(76, p(0, 20)[1] + 8, '{20}', 'end', 22),
         label(104, 44, 'biaya (ribu rupiah)', size=20), label(608, 289, 'lembar', 'end', 20))


def vertical_line_test():
    left, ring = (165, 250), (475, 165)
    save('uji-garis-tegak', curve(lambda x: left[1] - .02 * (x - left[0]) ** 2, 65, 265), line((215, 30), (215, 280), stroke=RED), dot((215, 200)),
         circle(ring, 95, width=4), line((515, 30), (515, 280), stroke=RED), *(dot((515, ring[1] + s * math.sqrt(95 ** 2 - 40 ** 2))) for s in (-1, 1)),
         label(165, 326, 'fungsi', 'middle'), label(475, 326, 'bukan fungsi', 'middle'))


def graph_shadows():
    o = (120, 300)
    p = plane(o, 76, 48)
    f = lambda x: (x - 2) ** 2 / 4 + 1
    save('bayangan-grafik', axes(o, 80, 610, 34, 325), guide(p(1, 0), p(1, f(1))), guide(p(6, 0), p(6, 5)), guide(p(0, 5), p(6, 5)), guide(p(0, 1), p(2, 1)),
         line(p(1, 0), p(6, 0), stroke=YELLOW, width=12), line(p(0, 1), p(0, 5), stroke=YELLOW, width=12),
         line(*(p(1 + i / 20, f(1 + i / 20)) for i in range(101)), width=4), *(circle(p(*q), 7, fill=INK, stroke='#fff', width=2) for q in ((1, f(1)), (6, 5))), dot(p(2, 1)),
         *(label(p(v, 0)[0], 334, f'{{{v}}}', 'middle', 22) for v in (1, 2, 6)), *(label(104, p(0, v)[1] + 8, f'{{{v}}}', 'end', 22) for v in (1, 5)),
         label(p(3.5, 0)[0] + 20, 334, 'daerah asal', 'middle', 20), label(136, 164, 'daerah hasil', size=20))


def burning_candle():
    o = (90, 300)
    p = plane(o, 52, 10)
    save('lilin-terbakar', area(p(2, 18), p(2, 12), p(4, 12)), axes(o, o[0], 610, 34, 300), line(p(0, 24), p(8, 0), width=4), line(p(2, 18), p(2, 12), p(4, 12), width=2),
         dot(p(0, 24)), dot(p(8, 0)), label(p(2, 0)[0] - 12, 158, '{6}', 'end', 22), label(p(3, 0)[0], 206, '{2}', 'middle', 22),
         label(76, 68, '{24}', 'end', 22), label(p(8, 0)[0], 332, '{8}', 'middle', 22), label(106, 40, 'tinggi (cm)', size=20), label(632, 332, 'waktu (jam)', 'end', 20))


def perpendicular_lines():
    u, c = 58, (320, 190)
    p = plane(c, u, u)
    save('garis-tegak-lurus', area(p(0, 0), p(0, 2), p(1, 2)), area(p(0, 0), p(-2, 0), p(-2, 1)), line(p(0, 0), p(0, 2), p(1, 2), width=2), line(p(0, 0), p(-2, 0), p(-2, 1), width=2),
         line(p(-1.25, -2.5), p(1.4, 2.8), width=4), line(p(-4, 2), p(4, -2), stroke=RED, width=4),
         line(*(plane(c, 1, 1)(*q) for q in ((8, 16), (24, 8), (16, -8))), width=2),
         label(p(.5, 0)[0], 64, '{1}', 'middle', 22), label(310, 124, '{2}', 'end', 22), label(p(-1, 0)[0], 216, '{2}', 'middle', 22), label(p(-2, 0)[0] - 10, 169, '{1}', 'end', 22),
         label(416, 52, 'gradien {2}', size=22), label(545, 234, 'gradien {−1/2}', 'middle', 22, RED))


def fountain():
    o = (110, 300)
    p = plane(o, 105, 60)
    save('air-mancur', line((40, 300), (610, 300), stroke=GREY, width=2), line((110, 34), (110, 300), stroke=GREY, width=2),
         line(p(2, 0), p(2, 4.45), stroke=GREY, width=2, dash='10 8'), line(*(p(x / 25, x / 25 * (4 - x / 25)) for x in range(101)), width=4), guide(p(0, 4), p(2, 4)),
         dot(p(0, 0)), dot(p(4, 0)), dot(p(2, 4)), label(p(2, 4)[0] + 14, 52, '{(2, 4)}', size=22, fill=RED), label(96, 68, '{4}', 'end', 22),
         *(label(p(v, 0)[0], 332, f'{{{v}}}', 'middle', 22) for v in (0, 2, 4)), label(p(2, 0)[0] + 12, 190, '*x*{ = 2}', size=22), label(122, 32, 'tinggi (m)', size=20), label(632, 332, 'jarak (m)', 'end', 20))


def parabola_widths():
    o, tall = (320, 300), 255
    arch = lambda a: curve(lambda x: o[1] - a * 50 * ((x - o[0]) / 50) ** 2, o[0] - 50 * math.sqrt(tall / 50 / a), o[0] + 50 * math.sqrt(tall / 50 / a), stroke=RED if a == 1 else INK)
    save('lebar-parabola', axes(o, 60, 580, 30, 325), arch(2), arch(1), arch(.25), label(388, 38, '*y*{ = 2}*x*{²}', 'middle', 20), label(480, 86, '*y*{ = }*x*{²}', 'middle', 22, RED), label(520, 250, '*y*{ = }*x*{²/4}', 'middle', 22))


def tides():
    x0, y0 = 80, 175
    wave = lambda shift: lambda x: y0 - 85 * math.sin((x - x0 - shift) / 340 * 2 * math.pi)
    save('pasang-surut', line((x0, 34), (x0, 300), (610, 300), stroke=GREY, width=2), curve(wave(0), x0, 590), curve(wave(50), x0, 590, stroke=RED),
         guide((x0 + 85, 90), (x0 + 85, 62)), guide((x0 + 135, 90), (x0 + 135, 62)), arrow((x0 + 85, 62), (x0 + 135, 62)),
         label(x0 + 146, 68, '{50} menit', size=20, fill=RED), label(296, 292, 'hari ini', 'middle', 22), label(424, 254, 'besok', size=22, fill=RED),
         label(94, 42, 'tinggi air', size=20), label(608, 332, 'waktu', 'end', 20))


def shifted_parabola():
    o = (220, 290)
    p = plane(o, 52, 52)
    bowl = lambda a, b, color: line(*(p(a + i / 40, b + (i / 40) ** 2) for i in range(-86, 87) if b + (i / 40) ** 2 <= 4.65), stroke=color, width=4)
    save('geser-parabola', axes(o, 70, 590, 34, 330), bowl(0, 0, INK), bowl(3, 1, RED), guide(p(0, 0), p(3, 0), p(3, 1)), arrow(p(.2, .07), p(2.78, .93), stroke=GREY),
         circle(o, 7, fill=INK, stroke='#fff', width=2), dot(p(3, 1)), label(p(1.5, 0)[0], 320, '{3}', 'middle', 22), label(p(3, 0)[0] + 12, 272, '{1}', size=22),
         label(104, 40, '*y*{ = }*x*{²}', 'end', 22), label(p(3, 1)[0], 196, '{(3, 1)}', 'middle', 20, RED), label(400, 324, '*y*{ = (}*x*{ − 3)² + 1}', size=22, fill=RED))


def mirrored_root():
    o = (320, 180)
    p = plane(o, 30, 44)
    root = lambda sx, sy, color: line(*(p(sx * (i / 20) ** 2, sy * i / 20) for i in range(59)), stroke=color, width=4)
    save('cermin-akar', axes(o, 50, 590, 24, 336), guide(p(4, 2), p(4, -2)), guide(p(4, 2), p(-4, 2)), root(1, 1, INK), root(1, -1, RED), root(-1, 1, RED),
         circle(p(4, 2), 7, fill=INK, stroke='#fff', width=2), dot(p(4, -2)), dot(p(-4, 2)),
         label(510, 40, '*y*{ = √}*x*', 'middle', 22), label(510, 338, '*y*{ = −√}*x*', 'middle', 22, RED), label(130, 40, '*y*{ = √(−}*x*{)}', 'middle', 22, RED))


def machine_row(y, texts, colors, names):
    shapes = []
    for i, text in enumerate(texts):
        shapes.append(label(58 + 264 * i, y + 9, text, 'middle', 28, RED if i == 2 else INK))
    for i, (color, name) in enumerate(zip(colors, names)):
        x = 122 + 264 * i
        shapes += [box(x, y - 30, 136, 60, color), label(x + 68, y + 8, name, 'middle', 21), arrow((x - 34, y), (x - 7, y), stroke=INK), arrow((x + 143, y), (x + 170, y), stroke=INK)]
    return ''.join(shapes)


def two_orders():
    save('dua-urutan', label(320, 50, 'diskon dulu', 'middle', 22), machine_row(105, ('{200}', '{160}', '{130}'), (YELLOW, '#fff'), ('diskon {20%}', 'voucher')),
         label(320, 215, 'voucher dulu', 'middle', 22), machine_row(270, ('{200}', '{170}', '{136}'), ('#fff', YELLOW), ('voucher', 'diskon {20%}')),
         label(320, 340, 'dalam ribuan rupiah', 'middle', 20))


def chained_machines():
    shapes = [label(28, 189, '*x*', 'middle', 28), label(268, 189, '*f*{(}*x*{)}', 'middle', 26), label(564, 189, '*g*{(}*f*{(}*x*{))}', 'middle', 26, RED)]
    for x, color, name in ((90, YELLOW, '*f*'), (352, '#fff', '*g*')):
        shapes += [box(x, 130, 100, 100, color), label(x + 50, 192, name, 'middle', 40), arrow((x - 42, 180), (x - 8, 180), stroke=INK), arrow((x + 108, 180), (x + 140, 180), stroke=INK)]
    save('mesin-berantai', *shapes, label(140, 270, 'pertama', 'middle', 22), label(402, 270, 'kedua', 'middle', 22))


def mirrored_inverse():
    o = (250, 250)
    p = plane(o, 46, 46)
    save('cermin-invers', axes(o, 60, 590, 24, 340), line(p(-1.8, -1.8), p(4.7, 4.7), stroke=GREY, dash='10 8', width=2), line(p(.1, -1.8), p(3.4, 4.8), width=4), line(p(-3.6, -.8), p(6.6, 4.3), stroke=RED, width=4),
         line(p(3, 4), p(4, 3), stroke=GREY, width=2, dash='2 7'), circle(p(3, 4), 7, fill=INK, stroke='#fff', width=2), dot(p(4, 3)),
         label(p(3, 4)[0] - 14, 72, '{(3, 4)}', 'end', 22), label(p(4, 3)[0] + 12, 134, '{(4, 3)}', size=22, fill=RED),
         label(270, 322, '*y*{ = 2}*x*{ − 2}', size=22), label(118, 200, '*y*{ = }*x*{/2 + 1}', 'middle', 22, RED), label(478, 34, '*y*{ = }*x*', size=20))


def horizontal_line_test():
    base, scale = 270, .021
    full = lambda c, start: curve(lambda x: base - scale * (x - c) ** 2, c + start, c + 104)
    reach = math.sqrt(110 / scale)
    save('uji-garis-mendatar', line((40, base), (290, base), stroke=GREY, width=2), line((350, base), (600, base), stroke=GREY, width=2),
         full(165, -104), line((48, 160), (282, 160), stroke=RED), dot((165 - reach, 160)), dot((165 + reach, 160)),
         full(445, 0), line((358, 160), (592, 160), stroke=RED), dot((445 + reach, 160)), circle((445, base), 7, fill=INK, stroke='#fff', width=2),
         label(165, 312, 'semua *x*', 'middle', 22), label(475, 312, '*x*{ ≥ 0}', 'middle', 22), label(165, 344, 'tidak ada invers', 'middle', 20), label(475, 344, 'ada invers', 'middle', 20))


def menu_tree():
    start, mains = (56, 160), [(250, y) for y in (56, 160, 264)]
    shapes = []
    for (x, y), name in zip(mains, ('ayam', 'ikan', 'tempe')):
        shapes += [line(start, (x - 52, y), width=2), box(x - 52, y - 22, 104, 44, YELLOW), label(x, y + 8, name, 'middle', 22)]
        for d, side in ((-27, 'bayam'), (27, 'kol')):
            shapes += [line((x + 52, y), (442, y + d), width=2), label(456, y + d + 8, side, size=22)]
    save('pohon-menu', *shapes, circle(start, 8, fill=INK), label(250, 344, '{3} lauk', 'middle', 22), label(484, 344, '{2} sayur', 'middle', 22),
         line((556, 20), (570, 20), (570, 300), (556, 300), stroke=RED), label(604, 171, '{6}', 'middle', 34, RED))


def pin_slots():
    shapes = []
    for i, n in enumerate((10, 9, 8, 7)):
        x = 54 + 144 * i
        shapes += [box(x, 110, 100, 110, YELLOW), label(x + 50, 183, f'{{{n}}}', 'middle', 46), label(x + 50, 256, f'angka ke-{i + 1}', 'middle', 20)]
        if i:
            shapes.append(label(x - 22, 178, '{×}', 'middle', 30))
    save('empat-angka', label(320, 74, 'banyak pilihan', 'middle', 22), *shapes, label(320, 316, '{10 × 9 × 8 × 7 = 5040}', 'middle', 24, RED))


def podium():
    ground, shapes = 290, []
    for x, high, name, n, color in ((250, 180, 'emas', 8, YELLOW), (110, 130, 'perak', 7, '#fff'), (390, 95, 'perunggu', 6, '#fff')):
        shapes += [box(x, ground - high, 140, high, color), label(x + 70, ground - high + 62, f'{{{n}}}', 'middle', 44, RED), label(x + 70, 322, name, 'middle', 22)]
    save('podium', *shapes, label(320, 72, 'banyak kemungkinan', 'middle', 22))


def round_table():
    shapes = []
    for cx, names in ((148, 'ABCD'), (492, 'DABC')):
        c = (cx, 170)
        shapes.append(circle(c, 70, fill='#fff'))
        for i, name in enumerate(names):
            seat = at(c, 108, 90 - 90 * i)
            shapes += [circle(seat, 25, fill=YELLOW if name == 'A' else '#fff'), label(seat[0], seat[1] + 9, name, 'middle', 24)]
    save('meja-bundar', *shapes, label(320, 183, '{=}', 'middle', 40, RED), label(492, 178, 'diputar', 'middle', 20), label(320, 340, 'tetangga setiap orang tetap sama', 'middle', 22))


def one_team():
    shapes = []
    for i, order in enumerate(('ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA')):
        y = 48 + 49 * i
        shapes += [box(70, y - 19, 120, 38, '#fff', 2), label(130, y + 8, ' '.join(order), 'middle', 22), line((198, y), (388, 170), stroke=GREY, width=2)]
    save('satu-tim', *shapes, circle((480, 170), 88, fill=YELLOW), *(label(480 + dx, 180 + dy, n, 'middle', 30) for n, dx, dy in (('A', 0, -34), ('B', -34, 26), ('C', 34, 26))),
         label(130, 344, '{3! = 6} urutan', 'middle', 22), label(480, 300, '{1} tim', 'middle', 22, RED))


def handshakes():
    c = (240, 180)
    people = [at(c, 140, 90 + 60 * i) for i in range(6)]
    pairs = [(a, b) for i, a in enumerate(people) for b in people[i + 1:]]
    assert len(pairs) == 15
    save('jabat-tangan', *(line(a, b, width=2) for a, b in pairs), *(circle(p, 15, fill=YELLOW) for p in people),
         label(500, 166, '{6} orang', 'middle', 24), label(500, 206, '{15} jabat tangan', 'middle', 24, RED))


def city_routes():
    u, x0, y0 = 120, 130, 290
    p = lambda i, j: (x0 + u * i, y0 - 105 * j)
    count = lambda i, j: math.comb(i + j, j)
    save('rute-kota', *(line(p(0, j), p(3, j), stroke=GREY) for j in range(3)), *(line(p(i, 0), p(i, 2), stroke=GREY) for i in range(4)),
         line(p(0, 0), p(1, 0), p(1, 1), p(3, 1), p(3, 2), stroke=RED, width=6),
         *(circle(p(i, j), 23, fill=YELLOW if (i, j) in ((0, 0), (3, 2)) else '#fff') + label(p(i, j)[0], p(i, j)[1] + 9, f'{{{count(i, j)}}}', 'middle', 24) for i in range(4) for j in range(3)),
         label(p(0, 0)[0], 340, 'rumah', 'middle', 22), label(p(3, 2)[0], 44, 'sekolah', 'middle', 22))


def pascal_triangle():
    place = lambda n, r: (340 + 70 * (r - n / 2), 48 + 54 * n)
    pair, target = ((4, 1), (4, 2)), (5, 2)
    shapes = [line(place(*q), place(*target), stroke=RED, width=3) for q in pair]
    for n in range(6):
        for r in range(n + 1):
            x, y = place(n, r)
            marked = (n, r) in pair or (n, r) == target
            shapes.append((circle((x, y), 21, fill=YELLOW if marked else '#fff', width=2 if marked else 0, stroke=INK if marked else '#fff')) + label(x, y + 9, f'{{{math.comb(n, r)}}}', 'middle', 24))
        shapes.append(label(96, 56 + 54 * n, f'baris {{{n}}}', 'end', 18, GREY))
    save('segitiga-pascal', *shapes)


def five_coins():
    base, wide = 290, 74
    shapes = []
    for k in range(6):
        x, n = 74 + 84 * k, math.comb(5, k)
        shapes += [box(x, base - 21 * n, wide, 21 * n, YELLOW if k == 3 else '#fff'), label(x + wide / 2, base - 21 * n - 12, f'{{{n}}}', 'middle', 24, RED if k == 3 else INK), label(x + wide / 2, 320, f'{{{k}}}', 'middle', 22)]
    save('lima-koin', line((50, base), (600, base), stroke=GREY, width=2), *shapes, label(322, 350, 'banyak gambar', 'middle', 20), label(50, 44, 'banyak hasil', size=20))


def birthdays():
    o = (90, 300)
    p = plane(o, 8.2, 245)
    chance, points = 1.0, []
    for n in range(1, 61):
        chance *= (366 - n) / 365
        points.append(p(n, 1 - chance))
        if n == 23:
            half = 1 - chance
        if n == 50:
            most = 1 - chance
    assert round(half, 3) == .507 and round(most, 2) == .97
    save('ulang-tahun', axes(o, o[0], 610, 34, 300), guide((o[0], p(0, half)[1]), p(23, half), p(23, 0)), guide((o[0], p(0, most)[1]), p(50, most), p(50, 0)),
         line(*points, width=4), dot(p(23, half)), dot(p(50, most)), label(78, p(0, half)[1] + 8, '{51%}', 'end', 20, RED), label(78, p(0, most)[1] + 8, '{97%}', 'end', 20),
         *(label(p(n, 0)[0], 328, f'{{{n}}}', 'middle', 22) for n in (10, 23, 50)), label(104, 40, 'peluang ada yang sama', size=20), label(608, 352, 'banyak orang', 'end', 20))


def even_die():
    shapes = []
    for i in range(6):
        x, even = 38 + 96 * i, i % 2 == 1
        color = RED if i == 5 else INK if even else GREY
        shapes += [box(x, 120, 80, 80, YELLOW) if even else line((x, 120), (x + 80, 120), (x + 80, 200), (x, 200), stroke=GREY, width=2, close=True), label(x + 40, 174, f'{{{i + 1}}}', 'middle', 38, color)]
    save('dadu-genap', label(320, 72, 'diketahui: hasilnya genap', 'middle', 24), *shapes, label(320, 268, 'tersisa {3} kemungkinan, salah satunya {6}', 'middle', 22), label(320, 314, '{1/3}', 'middle', 32, RED))


def test_results():
    top, middle, bottom = 24, 134, 254
    node = lambda x, y, n, text, fill='#fff', color=INK: box(x - 62, y, 124, 68, fill) + label(x, y + 31, f'{{{n}}}', 'middle', 26, color) + label(x, y + 56, text, 'middle', 18, color)
    links = [((320, top + 68), (170, middle)), ((320, top + 68), (470, middle)), ((170, middle + 68), (90, bottom)), ((170, middle + 68), (240, bottom)), ((470, middle + 68), (400, bottom)), ((470, middle + 68), (550, bottom))]
    save('hasil-tes', *(line(a, b, width=2) for a, b in links), node(320, top, 1000, 'orang'), node(170, middle, 10, 'sakit'), node(470, middle, 990, 'sehat'),
         node(90, bottom, 9, 'positif', YELLOW, RED), node(240, bottom, 1, 'negatif'), node(400, bottom, 99, 'positif', YELLOW), node(550, bottom, 891, 'negatif'))


OUT.mkdir(parents=True, exist_ok=True)
for draw in (radian, right_triangle, tree, unit_circle, reference_angle, waves, ferris_wheel, sine_equation, labelled_triangle, home_to_school,
             taxi_fare, limit_hole, parking_fee, secant_tangent, absolute_value, peak_and_valley, garden, thin_rectangles,
             distance_area, area_below, biased_and_random, travel_bars, balance, extreme_value, waiting_times, quartiles, box_plot,
             dice_events, marble_tree, scatter_line, correlation_patterns, two_brackets, square_of_sum, scales,
             canteen_lines, line_pairs, difference_of_squares, park, discriminant, flipped_order, interval, quadratic_sign,
             crossing_lines, parallel_rails, angle_sum, base_and_height, ladder, two_squares, shadows, nested_triangles, scaled_area,
             sliced_circle, inscribed_angle, cylinder_net, cones_fill_cylinder,
             paper_stacks, falling_powers, square_of_fifty, compound_interest, half_life, log_round_trip, mirrored_curves, doubling_time,
             two_scales, straightened_growth,
             matchsticks, fibonacci_squares, dots_on_line, double_staircase, odd_layers, message_tree, bouncing_ball, chessboard,
             halved_square, partial_sums,
             photocopy_cost, vertical_line_test, graph_shadows, burning_candle, perpendicular_lines, fountain, parabola_widths, tides, shifted_parabola,
             mirrored_root, two_orders, chained_machines, mirrored_inverse, horizontal_line_test,
             menu_tree, pin_slots, podium, round_table, one_team, handshakes, city_routes, pascal_triangle, five_coins, birthdays, even_die, test_results):
    draw()
