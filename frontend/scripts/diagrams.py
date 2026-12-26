"""Draws the lesson figures in public/diagrams from exact coordinates.

Run from frontend/:  python scripts/diagrams.py   (needs: pip install fonttools brotli)
Text becomes outlines, because an SVG loaded as an image cannot use the page's fonts.
In labels, *x* is a maths variable, {12} is upright maths, and the rest is Funnel Sans.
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
            name = font.getBestCmap()[ord(char)]
            glyphs.append((font, name, width, scale))
            width += font['hmtx'][name][0] * scale
    left = x - {'start': 0, 'middle': width / 2, 'end': width}[anchor]
    assert left >= 0 and left + width <= 640, f'{markup!r} leaves the figure'
    outline = ''
    for font, name, offset, scale in glyphs:
        glyph_set = font.getGlyphSet()
        pen = SVGPathPen(glyph_set, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        glyph_set[name].draw(TransformPen(pen, (scale, 0, 0, -scale, left + offset, y)))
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


OUT.mkdir(parents=True, exist_ok=True)
for draw in (radian, right_triangle, tree, unit_circle, reference_angle, waves, ferris_wheel, sine_equation, labelled_triangle, home_to_school):
    draw()
