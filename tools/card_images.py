"""Draw the card images in assets/img/tutorials/, all in one style.

A repo gets one symbol with the braces of the logo on it. An article gets a scene of its own, built from the
parts in card_parts.py; without one it uses the image of its repo. Every image has one pink accent, on the part
that matters most. The background comes from custom.css, as it differs between light and dark mode. Usage: python tools/card_images.py
"""
from pathlib import Path

from card_parts import *

OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "tutorials"

FRAME = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" width="1200" height="800">
<defs>
<linearGradient id="v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A48FFF"/><stop offset="1" stop-color="#5B36E8"/></linearGradient>
<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B3A94"/><stop offset="1" stop-color="#271C57"/></linearGradient>
<clipPath id="right"><rect x="600" width="600" height="800"/></clipPath>
<clipPath id="ball"><circle r="200"/></clipPath>
</defs>
%s
</svg>
"""
BRACES = """<g transform="translate(600 %d) scale(%s)" fill="none" stroke="#fff" stroke-width="44"><path d="M-60 -140 H-130 V-50 L-180 0 L-130 50 V140 H-60"/><path d="M60 -140 H130 V-50 L180 0 L130 50 V140 H60"/></g>"""


GEAR = "M" + " L".join(
    f"{600 + radius * cos(angle):.0f} {390 + radius * sin(angle):.0f}" for i in range(10)
    for step, radius in ((-.30, 262), (-.20, 322), (.20, 322), (.30, 262)) for angle in [(i + step) * pi / 5 - pi / 2]) + " Z"

BOTTLE = "M250 190 H760 C850 190 880 300 960 310 H1060 V470 H960 C880 480 850 590 760 590 H250 A110 110 0 0 1 140 480 V300 A110 110 0 0 1 250 190 Z"

# repo: (outline of the symbol, details on top of it, centre and size of the braces)
REPOS = {
    "spring-security": ("M600 80 L900 180 V310 C900 480 800 600 600 686 C400 600 300 480 300 310 V180 Z",  # a shield
        disc(600, 350, 34, PINK) + path("M584 364 H616 L626 440 H574 Z", PINK), 375, 1),
    "spring-kafka": (  # a log: records behind each other
        "M330 270 H870 A30 30 0 0 1 900 300 V650 A30 30 0 0 1 870 680 H330 A30 30 0 0 1 300 650 V300 A30 30 0 0 1 330 270 Z",
        '<path d="M345 185 H855 A24 24 0 0 1 879 209 V240 H321 V209 A24 24 0 0 1 345 185 Z" fill="#FF7D8F"/>'
        '<path d="M370 108 H830 A20 20 0 0 1 850 128 V155 H350 V128 A20 20 0 0 1 370 108 Z" fill="#5B36E8"/>', 475, .95),
    "spring-ws": (  # a globe; its grid is tilted, so that it doesn't line up with the braces
        "M600 90 A300 300 0 0 1 600 690 A300 300 0 0 1 600 90 Z",
        '<g transform="translate(600 390) rotate(-20) scale(1.5)" clip-path="url(#ball)" fill="none" stroke="#17122B" stroke-opacity=".28" stroke-width="6">'
        '<path d="M0 -200 V200 M-200 -150 Q0 -100 200 -150 M-200 -90 Q0 -40 200 -90 M-200 -30 Q0 20 200 -30 M-200 30 Q0 80 200 30 M-200 90 Q0 140 200 90"/>'
        '<ellipse rx="70" ry="200"/><ellipse rx="140" ry="200"/></g>'
        + at(855, 190, shape("M0 95 C-22 45 -62 18 -62 -22 A62 62 0 0 1 62 -22 C62 18 22 45 0 95 Z", PINK), disc(0, -22, 23)), 390, 1),
    "spring-jms": (  # an envelope
        "M250 130 H950 A30 30 0 0 1 980 160 V640 A30 30 0 0 1 950 670 H250 A30 30 0 0 1 220 640 V160 A30 30 0 0 1 250 130 Z",
        path("M220 160 A30 30 0 0 1 250 130 H950 A30 30 0 0 1 980 160 L600 250 Z", "#C0B0FF") + at(600, 238, coin(36, PINK)), 450, .9),
    "spring-batch": (GEAR, at(885, 630, gear(fill=PINK), s=.72), 390, .95),
    "jms": (  # a message
        "M290 110 H910 A50 50 0 0 1 960 160 V510 A50 50 0 0 1 910 560 H560 L410 700 V560 H290 A50 50 0 0 1 240 510 V160 A50 50 0 0 1 290 110 Z",
        at(945, 125, shape(box(-62, -62, 124, 124, 62), PINK), line("M0 -34 V8", "#fff", 18), disc(0, 32, 10)), 335, 1),
    "cxf-jaxws": (  # a plug
        "M385 210 V70 H475 V210 H725 V70 H815 V210 H900 A30 30 0 0 1 930 240 V430 A210 210 0 0 1 720 640 H650 V800 H550 V640 H480 A210 210 0 0 1 270 430 V240 A30 30 0 0 1 300 210 Z",
        path("M385 70 H475 V210 H385 Z M725 70 H815 V210 H725 Z", PINK), 415, .95),
    "jaxb": (  # a document
        "M370 80 H720 L880 240 V670 A30 30 0 0 1 850 700 H370 A30 30 0 0 1 340 670 V110 A30 30 0 0 1 370 80 Z",
        '<path d="M720 80 L880 240 H720 Z" fill="#FF7D8F"/>', 440, .95),
    "jsf-primefaces": (  # a browser window
        "M260 110 H940 A40 40 0 0 1 980 150 V630 A40 40 0 0 1 940 670 H260 A40 40 0 0 1 220 630 V150 A40 40 0 0 1 260 110 Z",
        '<path d="M220 210 V150 A40 40 0 0 1 260 110 H940 A40 40 0 0 1 980 150 V210 Z" fill="#DAD1FF"/>'
        '<g fill="#5B36E8"><circle cx="275" cy="160" r="15" fill="#FF7D8F"/><circle cx="325" cy="160" r="15"/><circle cx="375" cy="160" r="15"/></g>', 440, 1),
    "grpc-java": (  # a call and its answer
        "M110 390 L360 110 V195 H840 V110 L1090 390 L840 670 V585 H360 V670 Z", path("M1015 306 L1090 390 L1015 474 Z", PINK), 390, .95),
    "spring-graphql": (  # a graph: a node and its neighbours; not a hexagon, as that is the logo of GraphQL
        "M600 150 A240 240 0 0 1 600 630 A240 240 0 0 1 600 150 Z M905 95 A85 85 0 0 1 905 265 A85 85 0 0 1 905 95 Z M260 185 A70 70 0 0 1 260 325 A70 70 0 0 1 260 185 Z M890 560 A70 70 0 0 1 890 700 A70 70 0 0 1 890 560 Z"
        " M722 247 L858 157 L888 203 L752 293 Z M273 229 L413 279 L395 331 L255 281 Z M752 510 L892 605 L862 651 L722 556 Z",
        disc(905, 180, 85, PINK), 390, .82),
    "service-mesh-istio": (  # a sailboat; its sails are round, as the logo of Istio is a boat with straight ones
        "M418 130 C768 180 888 400 828 580 Q628 530 418 580 Z",
        line("M398 60 V610", PALE, 24) + path("M410 44 L520 76 L410 108 Z", PINK)
        + shape("M376 190 C328 320 268 450 198 560 Q288 540 376 575 Z", SOFT) + at(518, 615, hull(720, 120)), 400, .72),
}

LOGIN = """<rect x="224" y="134" width="800" height="560" rx="28" fill="#120D24" opacity=".45"/>
<rect x="200" y="110" width="800" height="560" rx="28" fill="#F5F3FF"/>
<path d="M200 190 V138 A28 28 0 0 1 228 110 H972 A28 28 0 0 1 1000 138 V190 Z" fill="#DAD1FF"/>
<g fill="#8568FF"><circle cx="246" cy="150" r="13"/><circle cx="288" cy="150" r="13"/><circle cx="330" cy="150" r="13"/></g>
<g fill="#fff" stroke="#C0B0FF" stroke-width="5"><rect x="290" y="270" width="440" height="78" rx="14"/><rect x="290" y="378" width="440" height="78" rx="14"/></g>
<rect x="320" y="301" width="150" height="16" rx="8" fill="#5B36E8"/>
<g fill="#5B36E8"><circle cx="330" cy="417" r="10"/><circle cx="362" cy="417" r="10"/><circle cx="394" cy="417" r="10"/><circle cx="426" cy="417" r="10"/><circle cx="458" cy="417" r="10"/></g>
<rect x="290" y="500" width="440" height="84" rx="14" fill="#6D4AFF"/><rect x="445" y="533" width="130" height="18" rx="9" fill="#fff"/>
<g transform="translate(915 490) scale(.68) translate(-900 -540)"><path d="M806 420 V330 A94 94 0 0 1 994 330 V420" fill="none" stroke="#8568FF" stroke-width="42"/>
<rect x="751" y="426" width="330" height="270" rx="34" fill="#120D24" opacity=".4"/>
<rect x="735" y="406" width="330" height="270" rx="34" fill="url(#v)"/>
<circle cx="900" cy="516" r="36" fill="#FF7D8F"/><path d="M884 530 H916 L926 606 H874 Z" fill="#FF7D8F"/></g>"""


def chain():
    slabs = ""
    for i in range(7):
        front, side = ("#FF7D8F", "#C2183C") if i == 5 else ("url(#slab)", "#17122B")
        slabs += (f'<g transform="translate({120 + i * 145} 0)"><path d="M16 184 L112 144 V664 L32 704 Z" fill="#120D24" opacity=".4"/>'
                  f'<path d="M0 170 L80 130 V650 L0 690 Z" fill="{front}"/><path d="M80 130 L98 138 V658 L80 650 Z" fill="{side}"/></g>\n')
    return slabs + """<path d="M-400 410 H870" stroke="#A48FFF" stroke-width="40" opacity=".3"/><path d="M-400 410 H870" stroke="#fff" stroke-width="12"/>
<circle cx="865" cy="410" r="74" fill="#fff"/><path d="M838 383 L892 437 M892 383 L838 437" stroke="#C2183C" stroke-width="18"/>"""


def wire(*points, color="#fff", width=14, more=""):
    return line("M" + " L".join(f"{x} {y}" for x, y in points), color, width, more)


def table(widths=(120, 90, 140)):
    """Rows and columns, for a window of 640 wide."""
    head = path(box(-270, -110, 540, 62, 10), VIOLET) + "".join(bar(-245 + i * 180, -79, 80, "#fff", 14) + path(f"M{-140 + i * 180} -72 h28 l-14 -18 Z", "#fff" if i else PINK) for i in range(3))
    return head + "".join(path(box(-270, -36 + r * 62, 540, 52, 8), PALE if r % 2 else "#fff") + "".join(bar(-245 + i * 180, -10 + r * 62, widths[(i + r) % 3], SOFT, 14) for i in range(3)) for r in range(4))


def pages():
    return "".join(disc(-60 + i * 40, 238, 13, PINK if i == 1 else SOFT) for i in range(4))


def form(w=360):
    """The fields and the button of a login page."""
    return "".join(path(box(-w / 2, y, w, 66, 12), "#fff", 'stroke="#C0B0FF" stroke-width="5"') for y in (-90, 0)) + bar(-w / 2 + 26, -57, 130, DEEP) + "".join(
        disc(-w / 2 + 34 + i * 30, 33, 9, DEEP) for i in range(5)) + path(box(-w / 2, 92, w, 70, 12), VIOLET) + bar(-50, 127, 100, "#fff")


def cat():
    return (shape("M-130 -150 L-60 -96 H60 L130 -150 V30 A130 110 0 0 1 -130 30 Z") + path("M-112 -118 L-74 -88 L-112 -56 Z M112 -118 L74 -88 L112 -56 Z", PINK) + disc(-55, -10, 17) + disc(55, -10, 17) + path("M-22 30 H22 L0 56 Z", PINK)
            + line("M-90 46 L-175 34 M-90 68 L-170 84 M90 46 L175 34 M90 68 L170 84", PALE, 9))


ARTICLES = {
    "spring-security-hello-world": LOGIN,
    "spring-security-filter-chain": chain(),

    # Spring Kafka: records in a log
    "spring-kafka-hello-world": at(280, 400, log(5, last=PINK)) + arrow(20, 400, 190, 400) + arrow(1010, 400, 1180, 400),
    "spring-kafka-unit-test-classrule": at(600, 400, flask("".join(at(x, 135, record(f), s=.62) for x, f in ((-105, PALE), (0, SOFT), (105, PINK)))), s=1.3) + at(850, 210, ok(80)),
    "spring-kafka-test-single-embedded": wire((600, 400), (240, 220)) + wire((600, 400), (240, 580)) + wire((600, 400), (960, 220)) + wire((600, 400), (960, 580))
        + "".join(at(x, y, window(270, 210, at(0, 34, ok(48)))) for x in (220, 980) for y in (210, 590)) + at(600, 400, "".join(at(0, y, shape(box(-130, -45, 260, 90, 16), f)) for y, f in ((-110, BRIGHT), (0, PINK), (110, DEEP)))),
    "spring-kafka-json": at(600, 400, shape(box(-370, -260, 740, 520, 40))) + at(600, 400, braces(1.2)) + at(600, 400, bar(-105, -75, 75, PALE, 26), bar(0, -75, 105, "#fff", 26), bar(-105, 0, 95, PALE, 26), bar(20, 0, 85, PINK, 26), bar(-105, 75, 60, PALE, 26), bar(-15, 75, 120, "#fff", 26)),
    "spring-kafka-avro": at(330, 400, page(330, 440, at(0, -70, braces(.55, VIOLET)), bar(-110, 70, 220), bar(-110, 114, 160, PINK), bar(-110, 158, 200))) + arrow(530, 400, 675, 400)
        + at(880, 400, shape(box(-170, -220, 340, 440, 26))) + "".join(at(775 + c * 70, 250 + r * 75, path(box(-20, -26, 40, 52, 8), PINK if r == 2 else "#fff" if (c * 3 + r * 5 + c * r) % 4 < 2 else INK)) for c in range(4) for r in range(5)),
    "spring-kafka-multiple-topics": "".join(at(170, y, "".join(at(i * 125, 0, record(f), s=.72) for i in range(4)), at(375, 0, m)) for y, f, m in (
        (190, GRADIENT, disc(0, 0, 28)), (400, SOFT, path(box(-27, -27, 54, 54, 6), INK)), (610, DEEP, triangle(32, PINK))))
        + wire((620, 190), (720, 190), (800, 370)) + wire((620, 400), (800, 400)) + wire((620, 610), (720, 610), (800, 430)) + at(945, 400, window(330, 300, disc(-90, 35, 30, VIOLET), path(box(-28, 7, 56, 56, 6), INK), at(90, 38, triangle(33, PINK)))),
    "spring-kafka-batch-listener": at(150, 400, record(), s=.9) + at(310, 400, record(), s=.9)
        + shape(box(430, 210, 560, 380, 34), SLAB) + line(box(430, 210, 560, 380, 34), PINK, 14, 'stroke-dasharray="40 22"') + "".join(at(530 + i * 120, 400, record(PAPER if i % 2 else PALE), s=.75) for i in range(4)) + arrow(1025, 400, 1165, 400, width=26),
    "spring-kafka-spring-integration-helloworld": at(170, 400, record()) + at(320, 400, pipe(560), s=1) + at(600, 400, gear(), s=1.1) + at(1030, 400, record(PINK)),

    # Spring WS: SOAP over the web
    "spring-ws-hello-world": at(480, 440, globe(), s=1.35) + at(850, 240, bubble(smile(VIOLET, PINK), fill=PAPER), s=1.05),
    "spring-ws-wsdl-url-redirect": at(520, 210, address(780, bar(-330, 0, 330, SOFT, 26), at(210, 0, path(box(-125, -38, 250, 76, 38), PINK), at(-3, -1, line("M-18 -12 A19 19 0 1 1 6 8 V16", "#fff", 11), disc(6, 28, 7), s=.8))), s=1.15)
        + line("M761 290 V400 Q761 520 660 520", "#fff", 20) + path("M610 520 L668 484 V556 Z", "#fff") + at(440, 520, page(300, 350, at(0, 20, tag(.75, VIOLET)))),
    "spring-ws-soapaction-header": wire((400, 400), (620, 400), color=SOFT) + wire((620, 400), (620, 180), (775, 180), color=SOFT) + wire((620, 400), (620, 620), (775, 620), color=SOFT) + arrow(400, 400, 772, 400, width=22)
        + at(270, 400, envelope(360), at(110, -95, shape("M-90 -42 H70 L110 0 L70 42 H-90 Z", PINK), disc(66, 0, 12, INK))) + "".join(at(930, y, shape(box(-140, -75, 280, 150, 22), f), braces(.32, c)) for y, f, c in ((180, SLAB, SOFT), (400, PINK, INK), (620, SLAB, SOFT))),
    "spring-ws-soap-header": "".join(at(600, y, shape("M0 -150 L380 0 L0 150 L-380 0 Z", f)) for y, f in ((560, SLAB), (410, GRADIENT), (240, PAPER)))
        + at(600, 240, path("M-190 -6 L-40 -65 L-6 -52 L-156 7 Z", SOFT), path("M-110 26 L110 -61 L144 -48 L-76 39 Z", PINK)),
    "spring-ws-unit-test": at(430, 430, globe(), s=1.2) + at(800, 400, page(360, 480, "".join(at(-105, -100 + i * 110, path(box(-32, -32, 64, 64, 12), PINK), line("M-16 0 L-4 13 L18 -13", "#fff", 11)) + bar(-45, -100 + i * 110, 160 - i * 25, SOFT, 20) for i in range(3)))),
    "spring-ws-log-http-headers": at(550, 380, console(780, 500, "".join(bar(-330, -120 + i * 72, a, PINK, 22) + bar(-310 + a, -120 + i * 72, b, "#fff", 22) for i, (a, b) in enumerate(((120, 300), (180, 200), (90, 280), (150, 260), (210, 160)))))) + at(840, 480, glass(), s=1.15),
    "spring-ws-client-timeout": at(230, 400, window(300, 250, at(0, 35, braces(.45, VIOLET)))) + wire((400, 400), (580, 400), more='stroke-dasharray="34 20"') + at(860, 400, clock(PINK), path("M0 0 L0 -165 A165 165 0 0 1 143 82 Z", PINK, 'opacity=".28"'), s=1.3) + at(600, 400, no(66)),
    "spring-ws-tolerant-reader": at(600, 400, page(520, 620, rows(-200, -220, [280], h=22, fill=PALE), rows(-200, -160, [400, 340], 50, PALE, 22), rows(-200, 90, [380, 400, 300], 50, PALE, 22), rows(-200, 240, [220], fill=PALE, h=22)))
        + at(600, 400, "".join(f'<circle cx="{x}" r="128" fill="#8568FF" fill-opacity=".35" stroke="{INK}" stroke-width="26"/>' + bar(x - 72, -18, 144, PINK, 26) + bar(x - 72, 32, 96, VIOLET, 26) for x in (-165, 165)), line("M-40 -20 Q0 -56 40 -20 M-290 -20 L-400 -80 M290 -20 L400 -80", INK, 26)),
    "spring-ws-basic-authentication": at(740, 370, globe(), s=1.4) + at(400, 500, idcard(), s=1.1),
    "spring-ws-https": at(600, 330, globe(), s=1.3) + at(600, 560, address(820, at(-335, -6.7, lock(PINK, PINK, "#fff"), s=.17), bar(-280, 0, 170, VIOLET, 26), bar(-90, 0, 330, SOFT, 26)), s=1.1),
    "spring-ws-mutual-authentication": arrow(430, 330, 770, 330) + arrow(770, 470, 430, 470) + "".join(at(x, 390, page(340, 460, rows(-120, -150, [150, 220], fill=SOFT, h=20), at(0, 60, seal(), s=1.05))) for x in (230, 970)),
    "spring-ws-digital-signature": at(560, 400, envelope(680), s=1) + at(560, 430, seal(), s=1.25) + at(790, 560, pen(), s=1.2),
    "spring-ws-encryption": at(600, 400, envelope(800, SLAB, SOFT)) + "".join(disc(280 + c * 58, 545 + r * 48, 10, PINK) for c in range(12) for r in range(2)) + at(600, 360, lock(), s=.95),

    # Spring JMS: envelopes
    "spring-jms-activemq-hello-world": line("M60 610 Q330 660 520 450", SOFT, 14, 'stroke-dasharray="36 22"') + at(730, 330, shape("M-240 40 L290 -190 L110 230 L10 100 Z", PAPER), path("M290 -190 L10 100 L-10 220 L-70 74 Z", PINK), path("M290 -190 L10 100 L110 230 Z", "#fff")) + at(280, 240, envelope(300)),
    "spring-jms-artemis-hello-world": line("M430 110 Q820 400 430 690", BRIGHT, 40) + line("M430 110 L250 400 L430 690", "#fff", 10) + arrow(250, 400, 1095, 400, width=24) + line("M250 400 l-60 -50 M310 400 l-60 -50 M250 400 l-60 50 M310 400 l-60 50", PINK, 18) + at(835, 400, envelope(280)),
    "spring-jms-jmstemplate": at(400, 250, envelope(400), at(150, -110, disc(0, 0, 62, PINK), line("M-22 -30 L-30 30 M22 -30 L14 30 M-40 -14 H38 M-44 14 H34", "#fff", 11))) + at(800, 550, envelope(400, PAPER, VIOLET), at(150, -110, disc(0, 0, 62, PINK), line("M-22 -30 L-30 30 M22 -30 L14 30 M-40 -14 H38 M-44 14 H34", "#fff", 11)))
        + line("M660 220 H810 Q870 220 870 280 V310", "#fff", 18) + path("M870 350 L836 296 H904 Z", "#fff") + line("M540 580 H390 Q330 580 330 520 V490", "#fff", 18) + path("M330 450 L296 504 H364 Z", "#fff"),
    "spring-jms-listener": at(600, 460, envelope(440)) + line("M290 440 V390 A310 290 0 0 1 910 390 V440", "#fff", 40) + at(290, 490, shape(box(-60, -120, 120, 240, 50), PINK)) + at(910, 490, shape(box(-60, -120, 120, 240, 50), PINK)),
    "spring-jms-annotations": at(520, 380, line("M105 -95 V50 A62 62 0 0 0 229 50 V0 A229 229 0 1 0 130 188", "#fff", 48), '<circle r="105" fill="none" stroke="#fff" stroke-width="48"/>', s=1.2) + at(880, 560, envelope(360), at(165, -105, coin(46, PINK))),
    "spring-jms-message-converter": at(260, 400, cube(), s=1.25) + arrow(452, 355, 630, 355) + arrow(630, 445, 452, 445, SOFT) + at(880, 400, envelope(440, GRADIENT, SOFT), at(0, 40, shape(box(-130, -85, 260, 170, 18), PAPER), braces(.4, VIOLET))),
    "spring-jms-message-selector": "".join(at(160, y, envelope(190), at(70, -48, m)) for y, m in ((170, disc(0, 0, 34, PINK)), (400, path(box(-30, -30, 60, 60, 8), PALE)), (630, triangle(38, INK) + triangle(28, "#fff"))))
        + arrow(295, 170, 745, 170) + arrow(295, 400, 745, 400) + wire((295, 630), (560, 630), more='stroke-dasharray="30 18"') + at(600, 400, shape(box(-60, -320, 120, 640, 24), SLAB), disc(0, -230, 38, PINK), path(box(-34, -34, 68, 68, 8), PALE)) + at(600, 630, no(62))
        + at(910, 170, window(270, 200, disc(0, 32, 40, PINK))) + at(910, 400, window(270, 200, path(box(-36, -4, 72, 72, 8), VIOLET))),
    "spring-jms-topic": at(300, 400, shape("M-160 -60 H-40 L150 -190 V190 L-40 60 H-160 A30 30 0 0 1 -190 30 V-30 A30 30 0 0 1 -160 -60 Z"), shape("M-120 60 H-40 L-10 190 H-90 Z", DEEP), path(box(128, -205, 48, 410, 24), PINK), s=1.05) + "".join(wire((530, 400 + d * .35), (700, 400 + d), color=SOFT) for d in (-230, 0, 230)) + "".join(at(880, y, envelope(270, f, c)) for y, f, c in ((160, GRADIENT, "#fff"), (400, GRADIENT, "#fff"), (640, PAPER, VIOLET))),
    "spring-jms-integration": at(170, 400, pipe(860, joint=False)) + at(170, 400, envelope(200)) + at(449, 400, funnel(), s=.75) + at(762, 400, gear(), s=.85) + at(1031, 400, envelope(200, PAPER, VIOLET)),
    "spring-jms-integration-gateway": at(600, 400, shape("M-250 300 V-60 A250 250 0 0 1 250 -60 V300 H150 V-50 A150 150 0 0 0 -150 -50 V300 Z")) + arrow(110, 355, 1090, 355, width=20) + arrow(1090, 570, 110, 570, SOFT, 20) + at(600, 355, envelope(210)) + at(600, 570, envelope(210, PINK)),

    # Spring Batch: files through a gear
    "spring-batch-hello-world": at(190, 400, page(270, 350, rows(-95, -50, [170, 130, 180, 110], 50))) + arrow(345, 400, 420, 400) + at(600, 400, gear(), s=1.05) + arrow(784, 400, 859, 400) + at(1010, 400, page(270, 350, at(0, 25, smile(PINK), s=1.1))),
    "spring-batch-capitalize-names": at(280, 420, page(330, 420, '<circle cx="-8" cy="45" r="62" fill="none" stroke="#8568FF" stroke-width="34"/>', line("M62 -30 V122", BRIGHT, 34))) + arrow(480, 420, 675, 420, width=24) + at(910, 400, page(400, 520, line("M-120 165 L0 -125 L120 165 M-74 70 H74", PINK, 46), fill="#fff")),
    "spring-batch-itemreader": at(340, 400, page(420, 560, rows(-160, -140, [320], fill=PALE, h=30), rows(-160, 80, [300, 330, 260], 65, PALE, 30)), path(box(-240, -75, 480, 90, 16), VIOLET), bar(-190, -30, 100, "#fff", 26), bar(-60, -30, 150, PALE, 26), bar(120, -30, 80, PINK, 26))
        + arrow(605, 370, 745, 370) + at(930, 400, shape(box(-160, -210, 320, 420, 26)), bar(-110, -120, 150, "#fff", 40), bar(-110, 0, 220, PALE, 40), bar(-110, 120, 120, PINK, 40)),
    "spring-batch-itemwriter": at(250, 400, shape(box(-150, -200, 300, 400, 26)), bar(-100, -115, 140, "#fff", 38), bar(-100, 0, 200, PALE, 38), bar(-100, 115, 110, PINK, 38)) + arrow(430, 400, 570, 400)
        + at(810, 400, page(420, 560, rows(-160, -130, [320, 280], 65, PALE, 30), bar(-160, 10, 90, VIOLET, 30), bar(-50, 10, 130, BRIGHT, 30))) + at(885, 420, pen(), s=.9),
    "spring-batch-tasklet": "".join(at(250 + i * 70, 330 + i * 50, page(270, 350, rows(-90, -40, [160, 120, 170], 50), fill=f)) for i, f in enumerate((SOFT, PALE, PAPER))) + arrow(560, 420, 700, 420)
        + at(900, 430, shape("M-130 -130 H130 L105 210 A24 24 0 0 1 80 232 H-80 A24 24 0 0 1 -105 210 Z"), shape(box(-165, -180, 330, 50, 16), PINK), line("M-50 -180 V-215 H50 V-180", PINK, 24), line("M-55 -80 L-45 170 M0 -80 V170 M55 -80 L45 170", INK, 18, 'opacity=".5"')),
    "spring-batch-embedded-database": at(600, 400, gear(disc(0, 0, 94, INK), at(0, 0, database(PAPER, PINK), s=.36), hole=False), s=2.1),
    "spring-batch-scheduler": at(805, 505, gear(), s=1.3) + at(410, 380, clock(), s=1.3) + at(865, 190, shape(box(-130, -65, 260, 130, 65), PAPER), disc(62, 0, 50, PINK)),
    "spring-batch-task": at(370, 400, gear(disc(0, 0, 84, INK), path("M-28 -48 L52 0 L-28 48 Z", PINK), hole=False), s=1.5) + at(880, 400, database(), s=1.5) + "".join(at(880, 330 + i * 125, bar(-105, 0, 120, "#fff", 24), at(80, 0, ok(36))) for i in range(3)),

    # JMS: messages
    "jms-activemq-helloworld": at(400, 300, bubble(smile()), s=1.25) + at(820, 510, bubble(smile(VIOLET, PINK), fill=PAPER, flip=-1), s=1.1),
    "jms-activemq-point-to-point": at(90, 400, shape(box(0, -130, 640, 260, 34), SLAB), "".join(at(115 + i * 205, 0, envelope(170)) for i in range(3))) + arrow(755, 350, 874, 282, width=20) + at(1000, 210, disc(0, 0, 120, PINK), at(0, -4, person(), s=.85)) + at(1000, 590, disc(0, 0, 120, SLAB), at(0, -4, person(SOFT), s=.85)) + wire((755, 450), (882, 523), color=SOFT, more='stroke-dasharray="26 18"'),
    "jms-activemq-publish-subscribe": at(270, 400, envelope(380), disc(0, 38, 42, PINK)) + "".join(arrow(490, 400 + d * .3, 688, 400 + d * .92) for d in (-235, 0, 235)) + "".join(at(800, 400 + d, envelope(170)) + at(1010, 400 + d, disc(0, 0, 95, VIOLET), at(0, -2, person(), s=.68)) for d in (-245, 0, 245)),
    "jms-activemq-message-types": "".join(at(x, y, bubble(inside, fill=f), s=1.0) for x, y, f, inside in (
        (330, 230, GRADIENT, at(0, -8, cube(), s=.62)), (880, 235, PAPER, "".join(bar(-130, -65 + i * 52, 80, VIOLET, 24) + bar(-25, -65 + i * 52, 150, SOFT, 24) for i in range(3))), (520, 580, DEEP, at(0, -10, braces(.52))))),
    "jms-activemq-priority": at(100, 500, shape(box(0, -120, 820, 240, 34), SLAB), "".join(at(120 + i * 195, 0, envelope(165)) for i in range(4))) + line("M230 330 Q230 200 420 200 H830", SOFT, 14, 'stroke-dasharray="32 20"') + at(890, 210, envelope(300, PINK, INK), at(125, -90, disc(0, 0, 56), line("M-26 6 L0 -20 L26 6 M-26 32 L0 6 L26 32", RED, 13))) + arrow(950, 500, 1140, 500, width=22),

    # Apache CXF: plugs, contracts and servers
    "cxf-jaxws-spring-boot": at(0, 400, shape("M-400 -28 H190 V28 H-400 Z", SLAB), shape("M190 -110 A40 40 0 0 1 230 -150 H400 V150 H230 A40 40 0 0 1 190 110 Z"), shape("M400 -95 H530 V-45 H400 Z", PINK), shape("M400 45 H530 V95 H400 Z", PINK))
        + at(850, 400, shape(box(-250, -270, 500, 540, 50)), path(box(-215, -95, 80, 50, 8), INK), path(box(-215, 45, 80, 50, 8), INK), line("M-15 -75 A105 105 0 1 0 105 -75 M45 -125 V10", "#fff", 34, 'stroke-linecap="round"')),
    "cxf-jaxws-jetty-xml-config": at(340, 400, page(400, 520, at(0, -30, tag(.95, PINK)), rows(-130, 130, [260, 180], 50, h=22))) + arrow(570, 400, 692, 400, width=20) + at(920, 400, server(), s=1.1),
    "cxf-jaxws-soap-header": at(600, 420, letter(540, dashed=True)),
    "cxf-jaxws-soap-header-explicit": at(330, 400, page(400, 540, at(0, -150, tag(.55, VIOLET)), path(box(-160, -60, 320, 70, 12), PINK), bar(-130, -25, 170, "#fff", 20), rows(-160, 70, [320, 260, 290], 55, h=22))) + wire((490, 375), (600, 375), (600, 188), (735, 188), color=PINK) + at(870, 420, letter(430)),
    "cxf-jaxws-logging-logback": at(600, 400, console(860, 560, "".join(
        at(-330, y, m) + bar(-250, y - 20, a, "#fff" if m[0] != "R" else PINK, 22) + bar(-250, y + 26, b, c, 22) for y, a, b, c, m in (
            (-125, 420, 540, SOFT, arrow(-45, 0, 45, 0, SOFT, 18)), (30, 340, 500, SOFT, arrow(45, 0, -45, 0, "#fff", 18)), (185, 480, 300, PINK, no(44)))))),
    "cxf-jaxws-jetty-logging-logback": at(600, 190, server(2, 620)) + at(600, 520, shape("M-230 -190 H230 V190 L172 150 L115 190 L57 150 L0 190 L-57 150 L-115 190 L-172 150 L-230 190 Z", PAPER), rows(-180, -110, [300, 360, 240, 330], 62, h=24), bar(-180, 14, 240, PINK, 24)) + bar(330, 326, 540, INK, 22),
    "cxf-jaxws-jetty-logging-log4j2": at(300, 400, server(3, 330)) + arrow(495, 400, 610, 400) + at(880, 400, console(480, 560, "".join(path(box(-200, -165 + i * 82, 90, 50, 12), f) + bar(-85, -140 + i * 82, w, SOFT, 22) for i, (f, w) in enumerate(((DEEP, 270), (BRIGHT, 200), (PALE, 250), ("#FFB3BD", 170), (PINK, 230)))))),
    "cxf-jaxws-basic-authentication": at(380, 370, idcard(), s=1.2) + at(880, 420, lock(), s=1.25) + at(370, 630, key(), s=.85),
    "cxf-jaxws-https": at(270, 400, window(360, 300, at(0, 36, braces(.5, VIOLET)))) + at(940, 400, server(3, 340)) + line("M450 400 H770", "#fff", 16) + at(610, 370, lock(), s=.72),
    "cxf-jaxws-digital-signature": at(560, 400, page(560, 620, rows(-210, -190, [260, 380, 420, 340], 58, h=24), line("M-200 160 C-150 40 -120 60 -140 160 C-150 220 -80 90 -50 130 C-30 170 0 90 30 130 S70 150 110 125", PINK, 16, 'stroke-linecap="round"'), bar(-210, 215, 330, PALE, 10))) + at(690, 520, pen(), s=1.35) + at(285, 665, ok(75)),

    # JAXB: XML and Java objects
    "jaxb-unmarshal-string": at(320, 400, shape(box(-220, -130, 440, 260, 30), PAPER), tag(1.05, VIOLET)) + arrow(570, 400, 715, 400, width=24) + at(920, 400, cube(), s=1.35),
    "jaxb-missing-rootelement": wire((600, 210), (600, 380), color=SOFT) + wire((290, 500), (290, 380), (910, 380), (910, 500), color=SOFT) + wire((600, 380), (600, 500), color=SOFT)
        + at(600, 180, path(box(-160, -90, 320, 180, 26), INK), line(box(-160, -90, 320, 180, 26), PINK, 14, 'stroke-dasharray="36 22"'), at(-4, -4, line("M-34 -26 A34 34 0 1 1 10 12 V24", PINK, 20), disc(10, 54, 13, PINK), s=.85)) + "".join(at(x, 570, shape(box(-130, -80, 260, 160, 24)), tag(.5)) for x in (290, 600, 910)),

    # PrimeFaces: browser windows
    "jsf-primefaces-hello-world": at(560, 390, window(760, 540, at(-130, 0, bubble(smile()), s=.95), path(box(110, 90, 210, 90, 16), PINK), bar(165, 135, 100, "#fff", 18), rows(110, -70, [220, 160], 50, h=20))) + at(845, 540, cursor(), s=1.1),
    "jsf-primefaces-welcome-page-redirect": at(595, 400, window(760, 540, at(30, 5, path("M0 -120 L170 20 H120 V180 H40 V80 H-40 V180 H-120 V20 H-170 Z", VIOLET)))) + line("M130 560 V400 Q130 330 200 330 H300", PINK, 26) + path("M362 330 L290 284 V376 Z", PINK) + at(130, 600, disc(0, 0, 60), line("M22 -34 L-22 34", VIOLET, 18)),
    "jsf-primefaces-themes": "".join(at(x, y, window(480, 380, path(box(-200, -80, 180, 220, 14), c), bar(20, -60, 180, c, 24), bar(20, 0, 130, a, 24), path(box(20, 70, 180, 70, 14), c), fill=f, top=t, dots=d), r=r) for x, y, r, f, t, d, c, a in (
        (360, 330, -9, INK, DEEP, PALE, BRIGHT, SOFT), (840, 330, 9, "#FFE9EC", PINK, "#fff", RED, PINK), (600, 440, 0, PAPER, PALE, BRIGHT, VIOLET, SOFT))),
    "jsf-primefaces-datatable": at(600, 400, window(640, 560, at(0, -30, table(), pages())), s=1.12),
    "jsf-primefaces-datatable-mysql": at(420, 370, window(640, 560, at(0, -30, table(), pages())), s=.92) + at(860, 490, database(top=PINK), s=1.1),
    "jsf-primefaces-spring-security": at(480, 390, window(640, 560, at(-60, 0, form())), s=1.05) + at(860, 460, shield(line("M-80 5 L-20 65 L90 -60", PINK, 40)), s=1.05),
    "jsf-login-servlet-filter": wire((-400, 400), (420, 400)) + at(880, 400, window(520, 440, at(0, 30, form(300), s=.95))) + at(400, 400, shape("M-70 -250 L90 -310 V250 L-70 310 Z"), path("M90 -310 L122 -296 V264 L90 250 Z", DEEP), disc(8, -30, 44, PINK), path("M-12 -14 H28 L42 90 H-26 Z", PINK)) + arrow(538, 400, 604, 400),
    "jsf-primefaces-unit-testing-selenium": at(600, 400, window(620, 420, path(box(-250, -90, 220, 100, 14), PALE), path(box(30, -90, 220, 100, 14), PALE), path(box(-250, 60, 220, 90, 14), PINK), bar(-200, 105, 120, "#fff", 20))) + line("M170 240 V110 H300 M900 110 H1030 V240 M1030 560 V690 H900 M300 690 H170 V560", "#fff", 24) + at(860, 540, ok(95)) + at(480, 510, cursor(), s=.9),
    "jsf-primefaces-standalone-tomcat": at(330, 400, package(), s=1.45) + arrow(577, 400, 702, 400, width=24) + at(930, 400, server(), s=1.1),
    "jsf-primefaces-apache-tomcat": at(600, 390, window(760, 560, at(0, 40, cat(), s=1.25))),
    "jsf-primefaces-jetty": at(600, 270, window(520, 340, at(0, 34, braces(.6, VIOLET)))) + "".join(at(x, 610, shape(box(-24, -110, 48, 230, 8), DEEP)) for x in (300, 500, 700, 900)) + shape(box(200, 470, 800, 60, 12), PINK) + line("M330 470 V530 M460 470 V530 M590 470 V530 M720 470 V530 M850 470 V530", RED, 8)
        + line("M-420 680 q50 -50 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0", SOFT, 20),
    "jsf-primefaces-wildfly": at(600, 390, window(760, 560, at(0, 45, "".join(f'<g transform="scale({k} 1)">' + path("M10 -30 C70 -180 260 -190 280 -105 C290 -35 140 30 10 -30 Z", BRIGHT) + path("M10 -10 C120 0 220 50 190 105 C160 150 50 90 10 -10 Z", SOFT) + "</g>" for k in (1, -1)),
        path("M-48 -30 A48 48 0 0 1 48 -30 V80 A48 90 0 0 1 -48 80 Z", INK), line("M-46 15 H46 M-46 60 H46 M-40 105 H40", PINK, 18), disc(0, -92, 44, DEEP), disc(-20, -100, 11), disc(20, -100, 11), line("M-18 -130 L-50 -165 M18 -130 L50 -165", INK, 11)))),
    "jsf-primefaces-open-liberty": at(600, 390, window(760, 560, at(0, 30, path("M0 -190 C70 -120 95 -70 60 -10 H-60 C-95 -70 -40 -90 0 -190 Z", PINK), path("M0 -110 C34 -70 40 -40 26 -10 H-26 C-44 -44 -14 -60 0 -110 Z", "#fff"), path("M-95 -10 H95 L70 40 H-70 Z", DEEP), path("M-42 40 H42 L22 200 H-22 Z", VIOLET)),
        at(0, -10, line("M-190 -70 A235 235 0 0 0 -150 180 M190 170 A235 235 0 0 0 150 -90", BRIGHT, 26), path("M-105 215 L-190 205 L-140 130 Z", BRIGHT), path("M105 -125 L190 -115 L140 -40 Z", BRIGHT)))),

    # gRPC: calls
    "grpc-java-hello-world": arrow(410, 330, 790, 330, width=20) + arrow(790, 500, 410, 500, SOFT, 20) + "".join(at(488 + i * 75, 248, path(box(-26, -22, 52, 44, 10), c)) for i, c in enumerate(("#fff", BRIGHT, "#fff", PINK))) + at(600, 605, bubble(smile(), fill=PINK), s=.5) + at(220, 400, window(330, 380, at(0, 36, braces(.6, VIOLET)))) + at(980, 400, server(3, 330)),

    # Spring GraphQL: fields that a client picks
    "spring-graphql-hello-world": at(340, 400, shape(box(-210, -270, 420, 540, 34)), "".join(path(box(-165, -215 + i * 112, 330, 84, 16), PINK if i == 1 else SLAB) + bar(-130, -173 + i * 112, w, "#fff" if i == 1 else SOFT, 22) for i, w in enumerate((150, 210, 110, 180))))
        + arrow(585, 339, 720, 339, width=22) + at(930, 304, window(360, 250, path(box(-140, -7, 280, 84, 16), PINK), bar(-105, 35, 210, "#fff", 22))),

    # Istio: two applications, and the proxies between them
    "istio-local-setup": shape(BOTTLE, SLAB)
        + path("M140 480 H928 C870 510 837 590 760 590 H250 A110 110 0 0 1 140 480 Z", VIOLET) + line(BOTTLE, PALE)  # the glass goes over the edge of the water
        + shape(box(1068, 322, 62, 136, 14), PINK)
        + at(470, 400, line("M0 -185 V70", PALE, 14), at(14, 30, sail(165, 190)), at(-14, 30, sail(-100, 140, PALE)), at(10, 48, hull(330, 76, SOFT)))
        + line("M190 492" + " q48 -26 96 0 q48 26 96 0" * 3 + " q48 -26 96 0", SOFT, 14, 'stroke-linecap="round"') + line("M250 238 H560", "#fff", 14, 'stroke-linecap="round" opacity=".5"'),
    "istio-metrics": shape(box(140, 505, 920, 110)) + "".join(at(x, 560, shape(box(-22, -78, 44, 156, 10), SOFT)) for x in (140, 1060)) + "".join(at(x, 560, coin(26)) for x in (235, 345, 855, 965)) + at(600, 560, shape(box(-95, -120, 190, 200, 24), SOFT))  # a meter on a pipe
        + at(600, 330, coin(235), disc(0, 0, 190, INK), line(" ".join(f"M{150 * cos(a):.0f} {150 * sin(a):.0f} L{176 * cos(a):.0f} {176 * sin(a):.0f}" for a in (pi * (.8 + i * .2) for i in range(8))), SOFT, 14)
             + line("M0 0 L88 -98", PINK, 24, 'stroke-linecap="round"') + disc(0, 0, 28) + bar(-50, 104, 100, SOFT, 22)),
    "istio-tracing": line("M160 215 V345 H300 M320 345 V475 H460 M480 475 V605 H620", PINK, 18)  # the spans of one call, tied together by the header
        + "".join(at(x, y, shape(box(0, -45, w, 90, 22), c), bar(34, 0, k, d, 22)) for x, y, w, c, k, d in (
            (110, 170, 980, PAPER, 250, DEEP), (270, 310, 800, GRADIENT, 210, "#fff"), (430, 450, 620, GRADIENT, 170, "#fff"), (590, 590, 440, GRADIENT, 130, "#fff"))),
    "istio-access-logs": at(540, 380, console(800, 560, "".join(disc(-335, -140 + i * 78, 15, PINK if i == 2 else BRIGHT) + bar(-295, -140 + i * 78, a, PINK if i == 2 else SOFT, 24) + bar(-265 + a, -140 + i * 78, b, PINK if i == 2 else DEEP, 24)
        for i, (a, b) in enumerate(((150, 330), (150, 250), (150, 400), (150, 290), (150, 200)))))) + at(800, 400, glass(), s=1.35),
    "istio-sidecar-hello-world": "".join(at(x, 400, pod(470, 330), at(-78 * k, 0, app(230, 220)), at(140 * k, 0, proxy(130, 220, bar(-34, -26, 68, BRIGHT, 26), bar(-34, 26, 68, BRIGHT, 26)))) for x, k in ((275, 1), (925, -1)))
        + arrow(530, 400, 672, 400, width=20),
    "istio-ambient-hello-world": line("M290 380 V560 M910 380 V560", SOFT, 20) + "".join(at(x, 265, pod(330, 300), app(240, 210)) for x in (290, 910))
        + at(600, 600, proxy(860, 130, bar(-390, 0, 380, BRIGHT, 34), bar(10, 0, 380, BRIGHT, 34))),
    "istio-sidecar-traffic-flow": at(460, 400, pod(720, 500))  # the call is turned off its own way, into the proxy
        + at(290, 310, app(280, 250)) + at(640, 515, proxy(220, 190, bar(-66, -28, 132, BRIGHT, 30), bar(-66, 28, 132, BRIGHT, 30)))
        + line("M712 285 H1100", SOFT, 14, 'stroke-dasharray="1 34" stroke-linecap="round"')
        + line("M430 285 H570 Q640 285 640 355 V372", "#fff", 20) + arrow(640, 350, 640, 410, width=20) + arrow(755, 515, 1113, 515, width=20),
    "istio-ambient-traffic-flow": at(365, 270, pod(550, 320))  # the same call, but the proxy is outside the pod
        + at(245, 270, app(250, 220)) + at(480, 600, proxy(780, 130, bar(-350, 0, 340, BRIGHT, 34), bar(10, 0, 340, BRIGHT, 34)))
        + line("M660 225 H1100", SOFT, 14, 'stroke-dasharray="1 34" stroke-linecap="round"')
        + line("M370 225 H460 Q530 225 530 295 V480", "#fff", 20) + arrow(530, 450, 530, 522, width=20) + arrow(875, 600, 1108, 600, width=20),

    # Articles in content/blog/. Guides of one kind share an image: their featureimage names it
    "java-install": at(400, 390, window(540, 480, line("M0 -100 V40", PINK, 44) + path("M0 110 L-82 14 H82 Z", PINK), line("M-150 90 V165 H150 V90", VIOLET, 30))) + at(890, 470, mug(), s=1.15),
    "maven": at(440, 360, gear(fill=PALE), s=1.6) + at(770, 500, package(), s=1.35),
    "message-broker": at(215, 400, envelope(250, PINK)) + arrow(360, 400, 430, 400) + at(600, 400, server(4, 300)) + arrow(770, 400, 840, 400) + at(985, 400, envelope(250)),
    "apache-cxf-feature-vs-interceptor": wire((90, 240), (1110, 240), color=SOFT) + "".join(at(x, 240, shape(box(-70, -70, 140, 140, 20))) for x in (270, 490, 710, 930)) + wire((90, 570), (1110, 570), color=SOFT)
        + at(600, 570, path(box(-380, -165, 170, 100, 24), PINK), shape(box(-420, -120, 840, 240, 36))) + "".join(at(x, 570, path(box(-70, -70, 140, 140, 20), PAPER)) for x in (300, 500, 700, 900)),
    "json-api": line("M430 400 H640 M640 400 C730 400 700 230 800 230 M640 400 C730 400 700 570 800 570", PINK, 26)
        + at(320, 400, page(360, 480, at(0, -60, braces(.55, VIOLET)), rows(-120, 90, [240, 180], 60, h=24))) + "".join(at(920, y, page(240, 270, rows(-75, -10, [150, 100], 52, h=22))) for y in (230, 570)),
    "unit-testing": at(600, 400, gear(hole=False), s=1.9) + at(600, 400, shape("M-250 -120 C-160 -165 -60 -140 0 -105 C60 -140 160 -165 250 -120 C265 20 200 150 105 150 C50 150 35 85 0 85 C-35 85 -50 150 -105 150 C-200 150 -265 20 -250 -120 Z", PAPER),
        *(at(x, -10, path("M-65 5 C-40 -45 40 -45 65 5 C35 40 -35 40 -65 5 Z", INK), r=r) for x, r in ((-120, 8), (120, -8))), path("M0 -92 L42 -32 L0 28 L-42 -32 Z", PINK), r=-6),
    "best-spring-blogs": at(330, 420, page(380, 500, rows(-130, -90, [220, 260, 180], 60, h=24), fill=SOFT), r=-10) + at(870, 420, page(380, 500, rows(-130, -90, [220, 260, 180], 60, h=24), fill=SOFT), r=10)
        + at(600, 400, page(420, 560, rows(-150, -30, [300, 240, 280, 180], 62, h=26), path("M-150 -280 H-60 V-90 L-105 -130 L-150 -90 Z", PINK))),
    "blogger-syntaxhighlighter-html-configuration": at(600, 400, window(840, 560, "".join(bar(-350 + x, -140 + r * 78, w, c, 30) for r, x, w, c in (
        (0, 0, 150, VIOLET), (0, 180, 260, SOFT), (1, 70, 110, BRIGHT), (1, 210, 190, PALE), (1, 430, 130, VIOLET), (3, 70, 240, SOFT), (3, 340, 110, BRIGHT), (4, 0, 90, VIOLET))),
        path(box(-390, -18, 780, 68, 14), PINK), bar(-210, 16, 170, "#fff", 30), bar(-10, 16, 250, "#fff", 30))),
    "github-add-remote-git-gui-windows": line("M170 540 H930 M350 540 C480 540 440 260 580 260 H700 C840 260 780 540 910 540", "#fff", 26) + "".join(at(x, y, coin(r, c)) for x, y, r, c in (
        (180, 540, 58, BRIGHT), (350, 540, 58, BRIGHT), (640, 260, 70, DEEP), (630, 540, 58, BRIGHT), (930, 540, 92, PINK))) + at(930, 540, line("M0 46 V-34 M-38 0 L0 -40 L38 0", "#fff", 20)),
}


# Measured on the finished images: how far to move a drawing to centre it on the card, and its size.
CENTRE = {
    "about": (-5, 2, 1),
    "apache-cxf-feature-vs-interceptor": (0, -30, 1),
    "best-spring-blogs": (6, -8, 1),
    "cxf-jaxws-basic-authentication": (-8, -68, 1),
    "cxf-jaxws-digital-signature": (-33, -15, 1),
    "cxf-jaxws-jetty-logging-log4j2": (-28, 0, 1),
    "cxf-jaxws-jetty-logging-logback": (0, 6, 1),
    "cxf-jaxws-jetty-xml-config": (-29, 0, 1),
    "cxf-jaxws-soap-header": (0, 20, 0.92),
    "cxf-jaxws-soap-header-explicit": (-8, 10, 1),
    "github-add-remote-git-gui-windows": (28, -11, 1),
    "grpc-java": (0, 10, 1),
    "grpc-java-hello-world": (0, -51, 0.93),
    "istio-access-logs": (-22, -2, 1),
    "istio-ambient-hello-world": (0, 10, 1),
    "istio-ambient-traffic-flow": (4, 12, 1),
    "istio-local-setup": (-31, 10, 1),
    "istio-metrics": (0, 32, 1),
    "istio-sidecar-hello-world": (0, 0, 0.9),
    "istio-tracing": (0, 20, 1),
    "java-install": (-40, 30, 1),
    "jaxb": (-10, 10, 1),
    "jaxb-missing-rootelement": (0, 34, 1),
    "jms": (-12, 18, 1),
    "jms-activemq-helloworld": (4, -26, 1),
    "jms-activemq-message-types": (-5, -32, 1),
    "jms-activemq-point-to-point": (-5, 0, 1),
    "jms-activemq-priority": (-20, 58, 1),
    "jms-activemq-publish-subscribe": (8, 0, 1),
    "jsf-primefaces": (0, 10, 1),
    "jsf-primefaces-apache-tomcat": (0, 10, 1),
    "jsf-primefaces-datatable-mysql": (22, 0, 1),
    "jsf-primefaces-hello-world": (16, -31, 1),
    "jsf-primefaces-open-liberty": (0, 10, 1),
    "jsf-primefaces-spring-security": (-7, 0, 1),
    "jsf-primefaces-standalone-tomcat": (-20, 0, 1),
    "jsf-primefaces-themes": (0, 31, 1),
    "jsf-primefaces-welcome-page-redirect": (78, 0, 1),
    "jsf-primefaces-wildfly": (0, 10, 1),
    "service-mesh-istio": (82, 10, 0.88),
    "spring-batch": (-25, -6, 1),
    "spring-batch-capitalize-names": (-12, 0, 1),
    "spring-batch-hello-world": (0, 0, 0.95),
    "spring-batch-itemreader": (5, 0, 1),
    "spring-batch-itemwriter": (-13, 0, 1),
    "spring-batch-scheduler": (23, -14, 1),
    "spring-batch-task": (-30, 0, 1),
    "spring-batch-tasklet": (10, -8, 1),
    "spring-graphql": (10, 2, 1),
    "spring-graphql-hello-world": (-20, 0, 1),
    "spring-jms-activemq-hello-world": (60, 16, 1),
    "spring-jms-annotations": (-54, 21, 1),
    "spring-jms-artemis-hello-world": (-40, 0, 1),
    "spring-jms-integration-gateway": (0, 5, 1),
    "json-api": (10, 0, 1),
    "maven": (16, 6, 1),
    "spring-jms-jmstemplate": (-6, 20, 1),
    "spring-jms-listener": (0, 55, 1),
    "spring-jms-message-selector": (45, 5, 1),
    "spring-jms-topic": (42, 0, 1),
    "spring-kafka": (0, 6, 1),
    "spring-kafka-avro": (-8, 0, 1),
    "spring-kafka-batch-listener": (-26, 0, 0.92),
    "spring-kafka-hello-world": (0, 0, 0.88),
    "spring-kafka-multiple-topics": (-14, 0, 1),
    "spring-kafka-unit-test-classrule": (-30, 8, 1),
    "spring-security": (0, 17, 1),
    "spring-security-hello-world": (-14, 10, 1),
    "spring-ws": (-8, 10, 1),
    "spring-ws-basic-authentication": (6, 30, 1),
    "spring-ws-digital-signature": (-66, -21, 1),
    "spring-ws-hello-world": (-30, -12, 1),
    "spring-ws-https": (0, 54, 1),
    "spring-ws-log-http-headers": (-26, -30, 1),
    "spring-ws-mutual-authentication": (0, -5, 0.95),
    "spring-ws-soapaction-header": (20, 0, 1),
    "spring-ws-unit-test": (15, -15, 1),
    "spring-ws-wsdl-url-redirect": (80, -20, 1),
}


ABOUT = (  # the About page: an astronaut, with code in the visor
    "".join(at(x, y, path("M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z", "#fff"), s=size) for x, y, size in ((205, 210, 1), (985, 170, 1.3), (1010, 470, .8), (230, 490, .7)))
    + at(600, 400, line("M150 -190 L215 -270", PALE, 18), disc(220, -277, 26, PINK),
         shape("M-270 300 V230 A130 130 0 0 1 -140 100 H140 A130 130 0 0 1 270 230 V300 Z", PALE), shape(box(-285, -90, 70, 150, 28), BRIGHT), shape(box(215, -90, 70, 150, 28), BRIGHT),
         shape(box(-240, -245, 480, 430, 190), PAPER), path(box(-185, -170, 370, 275, 120), INK), line("M-150 -65 A95 95 0 0 1 -70 -138", BRIGHT, 16, 'stroke-linecap="round"'), at(0, -32, braces(.55)),
         path(box(-75, 215, 150, 56, 14), SOFT), disc(-38, 243, 13), disc(0, 243, 13, VIOLET), disc(38, 243, 13)))


def write(name, body):
    x, y, size = CENTRE.get(name, (0, 0, 1))
    if name in CENTRE:
        body = f'<g transform="translate(600 400) scale({size}) translate({x - 600} {y - 400})">{body}</g>'
    (OUT / f"{name}.svg").write_text(FRAME % body, encoding="utf-8", newline="\n")


OUT.mkdir(parents=True, exist_ok=True)
for repo, (outline, details, y, scale) in REPOS.items():
    write(repo, f'<path d="{outline}" transform="translate(20 20)" fill="#120D24" opacity=".45"/>\n'
                f'<path d="{outline}" fill="url(#v)"/>\n'
                f'<path d="{outline}" clip-path="url(#right)" fill="#17122B" opacity=".18"/>\n'
                f'{details}\n{BRACES % (y, scale)}')
for article, drawing in ARTICLES.items():
    write(article, drawing)
write("about", ABOUT)
print(f"{len(REPOS)} repos, {len(ARTICLES)} articles, and the About page")
