"""The parts the card images are made of. Each is drawn around 0,0; at() puts it in place."""
from math import cos, pi, sin

INK, SHADOW, DEEP, VIOLET, BRIGHT, SOFT, PALE, PAPER = (
    "#17122B", "#120D24", "#5B36E8", "#6D4AFF", "#8568FF", "#A48FFF", "#DAD1FF", "#F5F3FF")
RED, PINK, GRADIENT, SLAB = "#C2183C", "#FF7D8F", "url(#v)", "url(#slab)"


def at(x, y, *parts, s=1, r=0):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{"".join(parts)}</g>\n'


def path(d, fill="none", more=""):
    return f'<path d="{d}" fill="{fill}" {more}/>'


def line(d, color="#fff", width=16, more=""):
    return path(d, "none", f'stroke="{color}" stroke-width="{width}" {more}')


def shape(d, fill=GRADIENT, more=""):
    """A filled outline with the hard shadow all images share."""
    return path(d, SHADOW, 'transform="translate(14 14)" opacity=".45"') + path(d, fill, more)


def box(x, y, w, h, r=0):
    return (f"M{x + r} {y} H{x + w - r} A{r} {r} 0 0 1 {x + w} {y + r} V{y + h - r} A{r} {r} 0 0 1 {x + w - r} {y + h} "
            f"H{x + r} A{r} {r} 0 0 1 {x} {y + h - r} V{y + r} A{r} {r} 0 0 1 {x + r} {y} Z")


def disc(x, y, r, fill="#fff", more=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {more}/>'


def coin(r, fill="#fff"):
    """A disc with the shadow."""
    return disc(r * .1, r * .1, r, SHADOW, 'opacity=".45"') + disc(0, 0, r, fill)


def bar(x, y, w, fill=SOFT, h=16):
    return path(box(x, y - h / 2, w, h, h / 2), fill)


def braces(s=1, color="#fff"):
    return (f'<g transform="scale({s})" fill="none" stroke="{color}" stroke-width="44"><path d="M-60 -140 H-130 V-50 L-180 0 L-130 50 V140 H-60"/>'
            '<path d="M60 -140 H130 V-50 L180 0 L130 50 V140 H60"/></g>')


def tag(s=1, color="#fff"):
    """</> for XML."""
    return f'<g transform="scale({s})" fill="none" stroke="{color}" stroke-width="30"><path d="M-70 -75 L-145 0 L-70 75 M70 -75 L145 0 L70 75 M28 -95 L-28 95"/></g>'


def arrow(x1, y1, x2, y2, color="#fff", width=16):
    """A line with a solid head at x2,y2."""
    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    dx, dy, head = (x2 - x1) / length, (y2 - y1) / length, width * 2.6
    bx, by = x2 - dx * head, y2 - dy * head
    half = head * .72
    return (line(f"M{x1} {y1} L{bx + dx:.1f} {by + dy:.1f}", color, width)
            + path(f"M{x2} {y2} L{bx - dy * half:.1f} {by + dx * half:.1f} L{bx + dy * half:.1f} {by - dx * half:.1f} Z", color))


def ok(r=60):
    return coin(r) + line(f"M{-.42 * r} {.02 * r} L{-.1 * r} {.34 * r} L{.46 * r} {-.3 * r}", VIOLET, r * .24)


def no(r=60):
    k = .36 * r
    return coin(r) + line(f"M{-k} {-k} L{k} {k} M{k} {-k} L{-k} {k}", RED, r * .24)


def window(w, h, *inside, fill=PAPER, top=PALE, dots=BRIGHT):
    x, y = -w / 2, -h / 2
    return (shape(box(x, y, w, h, 26), fill)
            + path(f"M{x} {y + 70} V{y + 26} A26 26 0 0 1 {x + 26} {y} H{x + w - 26} A26 26 0 0 1 {x + w} {y + 26} V{y + 70} Z", top)
            + "".join(disc(x + 42 + i * 36, y + 36, 11, dots) for i in range(3)) + "".join(inside))


def console(w, h, *inside):
    return window(w, h, *inside, fill=INK, top=DEEP, dots=PALE)


def page(w, h, *inside, fill=PAPER, fold=PALE):
    x, y, c = -w / 2, -h / 2, min(w, h) * .24
    return (shape(f"M{x + 20} {y} H{x + w - c} L{x + w} {y + c} V{y + h - 20} A20 20 0 0 1 {x + w - 20} {y + h} H{x + 20} A20 20 0 0 1 {x} {y + h - 20} V{y + 20} A20 20 0 0 1 {x + 20} {y} Z", fill)
            + path(f"M{x + w - c} {y} L{x + w} {y + c} H{x + w - c} Z", fold) + "".join(inside))


def rows(x, y, widths, gap=44, fill=SOFT, h=16):
    return "".join(bar(x, y + i * gap, w, fill, h) for i, w in enumerate(widths))


def envelope(w=320, fill=GRADIENT, flap="#fff", *inside):
    h = w * .66
    x, y = -w / 2, -h / 2
    return shape(box(x, y, w, h, w * .06), fill) + line(f"M{x + w * .04} {y + h * .06} L0 {h * .1} L{-x - w * .04} {y + h * .06}", flap, w * .045) + "".join(inside)


def letter(w=440, header=PINK, dashed=False):
    """An open envelope with its letter sticking out; the letter has a header block."""
    look = f'stroke="{header}" stroke-width="10" stroke-dasharray="26 16"' if dashed else ""
    return (shape(f"M{-w / 2} 0 L0 {-w * .42} L{w / 2} 0 V{w * .55} H{-w / 2} Z", DEEP)
            + path(box(-w * .4, -w * .72, w * .8, w, 18), PAPER)
            + path(box(-w * .33, -w * .64, w * .66, w * .2, 12), "none" if dashed else header, look)
            + bar(-w * .26, -w * .54, w * .34, header if dashed else "#fff")
            + rows(-w * .33, -w * .34, [w * .66, w * .5, w * .6], w * .1)
            + path(f"M{-w / 2} 0 L0 {w * .32} L{w / 2} 0 V{w * .53} A{w * .04} {w * .04} 0 0 1 {w * .46} {w * .57} H{-w * .46} A{w * .04} {w * .04} 0 0 1 {-w / 2} {w * .53} Z", GRADIENT))


def lock(body=GRADIENT, bow=BRIGHT, hole=PINK):
    return (line("M-94 14 V-76 A94 94 0 0 1 94 -76 V14", bow, 42) + shape(box(-165, 0, 330, 270, 34), body)
            + disc(0, 110, 36, hole) + path("M-16 124 H16 L26 200 H-26 Z", hole))


def key(color="#fff"):
    return (f'<g fill="none" stroke="{color}" stroke-width="38"><circle cx="-130" cy="0" r="72"/><path d="M-58 0 H210 M190 0 V76 M110 0 V60"/></g>')


def shield(*inside):
    return shape("M0 -210 L200 -140 V-40 C200 80 130 165 0 225 C-130 165 -200 80 -200 -40 V-140 Z") + "".join(inside)


def server(units=3, w=360, lamp="#fff"):
    h = units * 120 - 16
    return "".join(shape(box(-w / 2, -h / 2 + i * 120, w, 104, 18)) + bar(-w / 2 + 36, -h / 2 + i * 120 + 52, w * .42, INK, 18)
                   + disc(w / 2 - 46, -h / 2 + i * 120 + 52, 13, lamp) + disc(w / 2 - 90, -h / 2 + i * 120 + 52, 13, PALE) for i in range(units))


def database(fill=GRADIENT, top=PALE):
    return (shape("M-150 -130 A150 50 0 0 1 150 -130 V130 A150 50 0 0 1 -150 130 Z", fill)
            + f'<ellipse cx="0" cy="-130" rx="150" ry="50" fill="{top}"/>'
            + line("M-150 -44 A150 50 0 0 0 150 -44 M-150 42 A150 50 0 0 0 150 42", INK, 12, 'opacity=".4"'))


def gear(*inside, fill=GRADIENT, hole=True):
    points = []
    for i in range(10):
        for step, radius in ((-.30, 122), (-.20, 156), (.20, 156), (.30, 122)):
            angle = (i + step) * 2 * pi / 10 - pi / 2
            points.append(f"{radius * cos(angle):.0f} {radius * sin(angle):.0f}")
    return shape("M" + " L".join(points) + " Z", fill) + (disc(0, 0, 50, INK) if hole else "") + "".join(inside)


def clock(hand="#fff", face=INK, rim=GRADIENT):
    ticks = " ".join(f"M{128 * cos(a):.0f} {128 * sin(a):.0f} L{148 * cos(a):.0f} {148 * sin(a):.0f}" for a in (i * pi / 6 for i in range(12)))
    return coin(200, rim) + disc(0, 0, 165, face) + line(ticks, SOFT, 10) + line("M0 -105 V0 L72 48", hand, 20) + disc(0, 0, 18, hand)


def cube(front=GRADIENT):
    """A Java object."""
    return (path("M14 -126 L144 -56 V84 L14 154 L-116 84 V-56 Z", SHADOW, 'opacity=".45"') + path("M0 -140 L130 -70 L0 0 L-130 -70 Z", PINK)
            + path("M-130 -70 L0 0 V140 L-130 70 Z", BRIGHT) + path("M130 -70 L0 0 V140 L130 70 Z", DEEP))


def globe(tilt=-20):
    """The grid is tilted, so that it never lines up with what is drawn on top."""
    grid = " ".join(f"M{-200} {y} Q0 {y + 50} 200 {y}" for y in (-135, -75, -15, 45, 105))
    return (coin(200, GRADIENT) + f'<g transform="rotate({tilt})" clip-path="url(#ball)" fill="none" stroke="{INK}" stroke-opacity=".32" stroke-width="8">'
            f'<path d="{grid} M0 -200 V200"/><ellipse rx="75" ry="200"/><ellipse rx="146" ry="200"/></g>')


def bubble(*inside, fill=GRADIENT, flip=1):
    return shape(f"M-160 -120 H160 A30 30 0 0 1 190 -90 V70 A30 30 0 0 1 160 100 H{-20 * flip} L{-100 * flip} 175 V100 H-160 A30 30 0 0 1 -190 70 V-90 A30 30 0 0 1 -160 -120 Z", fill) + "".join(inside)


def smile(color="#fff", mouth=None):
    return disc(-55, -45, 17, color) + disc(55, -45, 17, color) + line("M-75 10 Q0 80 75 10", mouth or color, 20, 'stroke-linecap="round"')


def person(fill="#fff"):
    return disc(0, -48, 46, fill) + path("M-84 84 A84 78 0 0 1 84 84 Z", fill)


def idcard():
    return shape(box(-210, -135, 420, 270, 26), PAPER) + path(box(-180, -100, 150, 200, 16), PALE) + at(-105, 12, person(PINK), s=.78) + bar(0, -64, 170, DEEP, 20) + "".join(disc(12 + i * 36, 0, 11, DEEP) for i in range(5)) + bar(0, 64, 110)


def seal(mark=True):
    """A certificate's rosette."""
    points = " L".join(f"{r * cos(i * pi / 14):.0f} {r * sin(i * pi / 14):.0f}" for i in range(28) for r in [92 if i % 2 else 76])
    return (path("M-52 50 L-70 190 L-22 158 L0 60 L22 158 L70 190 L52 50 Z", PINK) + shape(f"M{points} Z") + disc(0, 0, 52, PAPER)
            + (line("M-24 2 L-6 20 L28 -18", VIOLET, 14) if mark else ""))


def pen():
    """The tip is at 0,0."""
    return shape("M0 0 L18 -66 L190 -238 L238 -190 L66 -18 Z") + path("M0 0 L18 -66 L66 -18 Z", PAPER) + path("M0 0 L8 -28 L28 -8 Z", INK) + path("M190 -238 L212 -260 A24 24 0 0 1 246 -260 L260 -246 A24 24 0 0 1 260 -212 L238 -190 Z", PINK)


def flask(*inside):
    glass = "M-60 -230 V-70 L-195 165 A40 40 0 0 0 -160 225 H160 A40 40 0 0 0 195 165 L60 -70 V-230"
    return (path(glass + " Z", PAPER, 'opacity=".2"')
            + path("M-126 45 H126 L195 165 A40 40 0 0 1 160 225 H-160 A40 40 0 0 1 -195 165 Z", GRADIENT) + "".join(inside) + line(glass, "#fff", 16) + bar(-90, -232, 180, "#fff", 26))


def glass():
    """A magnifying glass, to look through."""
    return line("M88 88 L190 190", SHADOW, 48, 'transform="translate(12 12)" opacity=".45"') + line("M84 84 L190 190", "#fff", 46) + '<circle r="118" fill="#8568FF" fill-opacity=".25" stroke="#fff" stroke-width="28"/>'


def cursor():
    return shape("M0 0 V150 L38 116 L66 178 L98 164 L70 104 H120 Z", "#fff", f'stroke="{INK}" stroke-width="8"')


def record(fill=GRADIENT, *inside):
    """One record of a Kafka log."""
    return shape(box(-70, -110, 140, 220, 18), fill) + "".join(inside)


def log(n, x=0, gap=160, last=PAPER):
    return "".join(at(x + i * gap, 0, record(last if i == n - 1 else GRADIENT)) for i in range(n))


def pipe(length, joint=True):
    ends = "".join(shape(box(x - 22, -78, 44, 156, 10), SOFT) for x in (0, length)) if joint else ""
    return shape(box(0, -55, length, 110), SLAB) + bar(20, -28, length - 40, BRIGHT, 10) + ends


def funnel(fill=GRADIENT):
    return shape("M-170 -150 H170 L45 20 V150 L-45 110 V20 Z", fill) + bar(-190, -150, 380, PINK, 34)


def package():
    return shape(box(-150, -120, 300, 250, 18)) + path("M-150 -40 V-102 A18 18 0 0 1 -132 -120 H132 A18 18 0 0 1 150 -102 V-40 Z", SOFT) + path("M-34 -120 H34 V20 L0 -8 L-34 20 Z", PINK)


def address(w, *inside):
    return shape(box(-w / 2, -55, w, 110, 55), PAPER) + "".join(inside)


def triangle(r, color):
    return path(f"M0 {-r} L{r} {r * .8} L{-r} {r * .8} Z", color)


def app(w=240, h=200):
    """An application: a page with lines of text."""
    x, y = -w / 2, -h / 2
    return shape(box(x, y, w, h, 20), PAPER) + bar(x + 28, y + 42, w * .42, DEEP, 22) + rows(x + 28, y + 90, [w * .62, w * .74, w * .5], 34)


def proxy(w=130, h=200, *inside):
    """A proxy of Istio, with the dashed outline it has in the videos."""
    return shape(box(-w / 2, -h / 2, w, h, 20), INK, f'stroke="{PINK}" stroke-width="10" stroke-dasharray="24 14"') + "".join(inside)


def pod(w, h, *inside):
    return shape(box(-w / 2, -h / 2, w, h, 36), SLAB, f'stroke="{SOFT}" stroke-width="8"') + "".join(inside)


def hull(w, h, fill=PAPER):
    """The hull of a boat; its deck is at y=0."""
    a = w / 2
    return shape(f"M{-a} 0 H{a} C{a * .94} {h * .62} {a * .78} {h} {a * .62} {h} H{-a * .66} C{-a * .84} {h} {-a * .95} {h * .6} {-a} 0 Z", fill)


def sail(w, h, fill=PAPER):
    """A sail full of wind; its mast is at x=0. A negative w is a sail to the left."""
    return shape(f"M0 {-h} C{w * .75} {-h * .82} {w * 1.12} {-h * .38} {w} 0 Q{w * .5} {-h * .1} 0 0 Z", fill)


def mug():
    """Coffee, for Java."""
    return (line("M110 -50 H150 A50 50 0 0 1 150 70 H110", BRIGHT, 34) + shape("M-130 -110 H130 V90 A50 50 0 0 1 80 140 H-80 A50 50 0 0 1 -130 90 Z")
            + path(box(-130, -128, 260, 40, 20), PALE) + line("M-50 -165 Q-80 -200 -50 -235 T-50 -305 M45 -165 Q15 -200 45 -235 T45 -305", "#fff", 18, 'stroke-linecap="round"'))
