#!/usr/bin/env python3
"""Draw six of the inline illustrations used by the three articles of 14 December 2026.
(The other three, iot-packaging-line, software-scope-to-price and mobile-quote-breakdown, were supplied by the owner; this script must never write them.)

Output: /assets/images/insights/<name>.jpg, 1600 x 900.
Needs Playwright (Chromium) and Pillow. Run from the repo root:  python3 tools/build_article_illustrations.py
Each picture is original, uses the brand palette, and contains no logos, no brand marks and no invented figures.
"""
import io, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "images", "insights")
G, T, M, C = "#0D3D28", "#0F6B4B", "#A9CDB8", "#8C0D0C"      # forest, teal, sage, crimson (matches the three hero-set illustrations)
BG, INK, MUTE, LINE = "#FCF6EE", "#10261C", "#52665B", "#D2DDD1"
PALE = "#D9E8DC"


def t(x, y, s, size=30, w=500, fill=INK, anchor="start", extra=""):
    s = s.replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def lines(x, y, parts, size=30, w=500, fill=INK, anchor="start", lh=40):
    return "".join(t(x, y + i * lh, p, size, w, fill, anchor) for i, p in enumerate(parts))


def r(x, y, w, h, fill=G, rx=10, stroke="none", sw=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def ln(x1, y1, x2, y2, stroke=G, sw=4, dash="", extra=""):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {d} {extra}/>'


def circ(x, y, rad, fill=G, stroke="none", sw=0):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def path(d, fill="none", stroke=G, sw=4, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def arrow(x1, y1, x2, y2, stroke=G, sw=4, dash=""):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    h = 16
    p1 = (x2 - h * math.cos(a - 0.45), y2 - h * math.sin(a - 0.45))
    p2 = (x2 - h * math.cos(a + 0.45), y2 - h * math.sin(a + 0.45))
    return ln(x1, y1, x2, y2, stroke, sw, dash) + path(f"M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f}", stroke=stroke, sw=sw)


def head(title, sub):
    return ""   # captions sit under each picture on the page, so the images carry no titles


def wrap(body):
    return (f'<!doctype html><html><body style="margin:0;background:{BG}">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" '
            f'font-family="Inter, DejaVu Sans, sans-serif"><rect width="1600" height="900" fill="{BG}"/><g transform="translate(0,-40)">{body}</g></svg></body></html>')


# ---------------------------------------------------------------- IoT 1
def iot_packaging_line():
    b = head("Monitoring one packaging line", "Readings travel from the motor to a screen your team already looks at")
    b += r(60, 700, 1480, 6, LINE, 3)                                   # floor
    b += r(100, 520, 760, 34, G, 17)                                    # belt
    for x in range(140, 840, 70):
        b += circ(x, 537, 9, M)
    for x in (150, 800):
        b += r(x - 8, 554, 16, 146, T, 4)                               # legs
    for x in (190, 370, 550, 700):
        b += r(x, 430, 110, 90, PALE, 8, G, 4) + ln(x + 55, 430, x + 55, 520, G, 3)
    # motor + sensor
    b += r(230, 590, 190, 100, G, 16) + r(250, 575, 150, 20, T, 6)
    b += ln(325, 554, 325, 575, T, 8)
    b += r(300, 612, 50, 50, M, 8, INK, 3) + circ(325, 637, 8, G)
    b += path("M365,625 q18,12 0,24", stroke=T, sw=4) + path("M380,613 q30,24 0,48", stroke=T, sw=4)
    b += t(325, 745, "Motor with sensor", 30, 600, INK, "middle")
    # gateway
    b += ln(325, 690, 325, 720, T, 4, "2 10")
    b += ln(420, 640, 560, 640, T, 5, "2 12") + r(560, 596, 200, 90, T, 14)
    b += t(660, 650, "Gateway", 32, 700, "#fff", "middle") + t(660, 674, "reads and forwards", 22, 400, M, "middle")
    # dashboard
    b += ln(760, 640, 1180, 640, T, 5, "2 12") + ln(1180, 640, 1180, 560, T, 5, "2 12")
    b += r(940, 230, 560, 330, "#fff", 18, G, 5) + r(940, 230, 560, 56, G, 18) + r(940, 262, 560, 24, G, 0)
    b += t(970, 268, "Line 2, packaging motor", 26, 600, "#fff")
    b += ln(980, 460, 1460, 460, LINE, 2) + ln(980, 380, 1460, 380, LINE, 2)
    b += ln(980, 340, 1460, 340, C, 3, "10 8") + t(1462, 330, "usual limit", 22, 500, C, "end")
    pts = [(985, 470), (1050, 455), (1110, 465), (1170, 445), (1230, 452), (1290, 420), (1350, 380), (1410, 330), (1450, 300)]
    b += path("M" + " L".join(f"{x},{y}" for x, y in pts), stroke=T, sw=6)
    b += circ(1450, 300, 12, C)
    b += r(1100, 495, 380, 46, "#FBE9E8", 23, C, 3) + t(1290, 527, "Vibration rising: inspect motor", 25, 600, C, "middle")
    b += t(1220, 620, "Dashboard", 32, 700, INK, "middle")
    return b


# ---------------------------------------------------------------- IoT 2
def motor(x, y, sc=1.0, sensor=False, port=False):
    """A side-on electric motor, x,y = centre of the body."""
    w, h = 150 * sc, 84 * sc
    o = r(x - w / 2, y - h / 2, w, h, G, 16)
    o += r(x - w / 2 - 22 * sc, y - 12 * sc, 24 * sc, 24 * sc, T, 4)                      # shaft
    for k in range(4):
        o += ln(x - 40 * sc + k * 26 * sc, y - h / 2 + 12 * sc, x - 40 * sc + k * 26 * sc, y + h / 2 - 12 * sc, M, 5 * sc)
    o += r(x - w / 2 + 10 * sc, y + h / 2, w - 20 * sc, 12 * sc, T, 3)                    # foot
    if sensor:
        o += ln(x + 10 * sc, y - h / 2, x + 10 * sc, y - h / 2 - 16 * sc, T, 5)
        o += r(x - 14 * sc, y - h / 2 - 50 * sc, 48 * sc, 36 * sc, M, 8, G, 4) + circ(x + 10 * sc, y - h / 2 - 32 * sc, 6 * sc, C)
        o += path(f"M{x+44*sc},{y-h/2-40*sc} q14,8 0,16", stroke=T, sw=4) + path(f"M{x+56*sc},{y-h/2-48*sc} q24,16 0,32", stroke=T, sw=4)
    if port:
        o += circ(x + w / 2, y, 11 * sc, M, G, 4) + ln(x + w / 2 + 11 * sc, y, x + w / 2 + 40 * sc, y, G, 5)
    return o


def box_unit(x, y, w, h, fill=T):
    return r(x, y, w, h, fill, 12) + "".join(ln(x + 16, y + 20 + k * 16, x + w - 16, y + 20 + k * 16, M, 4) for k in range(3))


def gateway(x, y):
    return r(x - 60, y - 34, 120, 68, M, 12, G, 4) + ln(x + 30, y - 34, x + 30, y - 62, G, 5) + circ(x + 30, y - 66, 6, G) + "".join(ln(x - 38 + k * 20, y + 8, x - 30 + k * 20, y + 8, G, 5) for k in range(3))


def iot_connection_routes():
    b = ""
    lanes = [(250, "Use the machine's own interface", ["when it already shares data", "you can read safely"]),
             (480, "Fit a retrofit sensor", ["when you need a measurement", "the machine does not give"]),
             (710, "Add an industrial gateway", ["when machines speak", "different protocols"])]
    for y, h1, h2 in lanes:
        b += ln(80, y - 100, 1030, y - 100, LINE, 3)
        b += t(80, y - 36, h1, 34, 700, G) + lines(80, y + 6, h2, 25, 400, MUTE, lh=32)
    b += motor(800, 262, 0.9, port=True) + arrow(930, 262, 1110, 262, T, 5, "2 10")
    b += motor(800, 500, 0.9, sensor=True) + arrow(930, 500, 1110, 500, T, 5, "2 10")
    b += motor(740, 690, 0.62) + box_unit(695, 725, 90, 62, T)
    b += ln(800, 690, 850, 722, T, 4, "2 8") + ln(790, 756, 850, 726, T, 4, "2 8")
    b += gateway(905, 735) + arrow(970, 740, 1110, 740, T, 5, "2 10")
    b += r(1120, 170, 400, 640, G, 24)
    b += t(1320, 250, "Monitoring", 38, 700, "#fff", "middle") + t(1320, 296, "platform", 38, 700, "#fff", "middle")
    for i, yy in enumerate([360, 470, 580]):
        b += r(1170, yy, 300, 78, "#14573E", 14) + circ(1210, yy + 39, 12, M if i != 1 else "#E8B4B0") + ln(1245, yy + 39, 1440, yy + 39, M, 6)
    b += t(1320, 720, "one view of every machine", 26, 500, M, "middle")
    return b


# ---------------------------------------------------------------- IoT 3
def iot_pilot_decision():
    b = r(60, 235, 370, 410, G, 22)
    b += t(245, 310, "Agreed before", 34, 700, "#fff", "middle") + t(245, 352, "installation", 34, 700, "#fff", "middle")
    for i, s_ in enumerate(["One production area", "Success measures", "A review date"]):
        b += circ(110, 428 + i * 66, 9, M) + t(135, 437 + i * 66, s_, 26, 500, "#fff")
    b += ln(430, 440, 462, 440, T, 5)
    b += ln(462, 300, 462, 580, T, 5)
    qs = [["Are readings accurate", "and consistent?"], ["Are the alerts", "meaningful?"], ["Does it help people", "decide better?"]]
    for i, q in enumerate(qs):
        y = 300 + i * 140
        b += arrow(462, y, 500, y, T, 5)
        b += r(500, y - 58, 560, 116, "#fff", 18, G, 4) + circ(566, y, 28, M, G, 4) + path(f"M553,{y} l10,11 l20,-22", stroke=G, sw=6)
        b += lines(620, y - 4, q, 28, 600, INK, lh=38)
        b += ln(1060, y, 1100, y, T, 5)
    b += ln(1100, 300, 1100, 580, T, 5)
    outs = [("Extend", "to more machines"), ("Redesign", "what did not work"), ("Add use cases", "where the data is trusted")]
    for i, (h1, h2) in enumerate(outs):
        y = 300 + i * 140
        b += arrow(1100, y, 1150, y, T, 5)
        b += r(1160, y - 58, 380, 116, PALE, 18, T, 4) + t(1190, y - 6, h1, 33, 700, G) + t(1190, y + 32, h2, 24, 400, MUTE)
    b += t(800, 740, "Expand because value was shown, not because more can be connected", 29, 600, G, "middle")
    return b


# ---------------------------------------------------------------- Software 1
def software_scope_to_price():
    b = head("A written scope narrows the price", "The same project, with more of the unknowns settled at each step")
    xs = [100, 400, 700, 1000, 1300]
    hs = [440, 330, 240, 160, 90]
    cols = [PALE, "#BFE8D2", M, "#5FD3A0", T]
    cy = 470
    for i in range(5):
        x0, h0 = xs[i], hs[i]
        x1, h1 = (xs[i + 1], hs[i + 1]) if i < 4 else (1500, hs[i])
        pts = f"{x0},{cy-h0/2} {x1},{cy-h1/2} {x1},{cy+h1/2} {x0},{cy+h0/2}"
        b += f'<polygon points="{pts}" fill="{cols[i]}" stroke="{G}" stroke-width="3" stroke-linejoin="round"/>'
    labels = [("Planning band", "wide, from a category"), ("Users and roles", "who does what"), ("Integrations", "what it must connect to"),
              ("Data and reports", "what it stores and shows"), ("Acceptance rules", "how you will sign it off")]
    for i, (a, s) in enumerate(labels):
        x = xs[i] + 150
        b += t(x, 740, a, 29, 700, G, "middle") + t(x, 778, s, 22, 400, MUTE, "middle")
        if i:
            b += ln(xs[i], cy + 250, xs[i], 705, G, 2, "3 8")
    b += t(1500, 330, "Estimate", 32, 700, G, "end") + t(1500, 365, "you can compare", 26, 400, MUTE, "end")
    return b


# ---------------------------------------------------------------- Software 2
def software_cost_drivers():
    import math
    b = head("Five things that raise the price", "Look at these in discovery, before development starts")
    cx, cy = 800, 520
    items = [("Integrations", "payments, accounts, messaging"), ("Offline operation", "works without a signal"),
             ("Data migration", "moving the old records"), ("Security and availability", "roles, backups, uptime"),
             ("AI features", "extra build and running cost")]
    pos = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pos.append((cx + 470 * math.cos(a), cy + 290 * math.sin(a)))
    for (x, y) in pos:
        b += ln(cx, cy, x, y, LINE, 5)
    b += circ(cx, cy, 120, G) + t(cx, cy - 6, "Your", 34, 700, "#fff", "middle") + t(cx, cy + 34, "system", 34, 700, "#fff", "middle")
    for i, ((x, y), (h1, h2)) in enumerate(zip(pos, items)):
        b += circ(x, y, 58, M if i % 2 == 0 else "#BFE8D2", G, 4)
        ic = ""
        if i == 0:   # plug-in / link
            ic = path(f"M{x-22},{y} h14 M{x+8},{y} h14", sw=6) + circ(x - 4, y, 9, "none", G, 5) + circ(x + 4, y, 9, "none", G, 5)
        elif i == 1:  # wifi crossed
            ic = path(f"M{x-24},{y-6} q24,-22 48,0 M{x-14},{y+6} q14,-12 28,0", sw=5) + circ(x, y + 18, 4, G) + ln(x - 26, y + 26, x + 26, y - 26, C, 5)
        elif i == 2:  # database
            ic = f'<ellipse cx="{x}" cy="{y-18}" rx="26" ry="10" fill="none" stroke="{G}" stroke-width="5"/>' + path(f"M{x-26},{y-18} v36 q26,16 52,0 v-36 M{x-26},{y} q26,16 52,0", sw=5)
        elif i == 3:  # shield
            ic = path(f"M{x},{y-28} l26,10 v16 q0,22 -26,34 q-26,-12 -26,-34 v-16 z", sw=5) + path(f"M{x-10},{y+2} l8,9 l14,-16", sw=5)
        else:        # spark
            ic = path(f"M{x},{y-28} l7,20 l20,7 l-20,7 l-7,20 l-7,-20 l-20,-7 l20,-7 z", sw=5)
        b += ic
        ax = "middle"
        tx = x
        ty = y - 100 if i == 0 else y + 100
        b += t(tx, ty, h1, 30, 700, INK, ax) + t(tx, ty + 34, h2, 23, 400, MUTE, ax)
    return b


# ---------------------------------------------------------------- Software 3
def software_milestone_plan():
    b = head("Milestones: pay after each review", "A way to schedule payment under fixed price or time and materials")
    b += ln(130, 480, 1470, 480, G, 8)
    names = [("Design", "approved"), ("Working", "modules"), ("Testing", "complete"), ("Final", "handover")]
    for i, (a, s) in enumerate(names):
        x = 250 + i * 366
        b += circ(x, 480, 46, M, G, 6) + t(x, 492, str(i + 1), 36, 700, G, "middle")
        b += t(x, 290, a, 34, 700, INK, "middle") + t(x, 328, s, 34, 700, INK, "middle")
        b += r(x - 88, 365, 176, 52, "#fff", 26, T, 3) + t(x, 400, "You review", 26, 600, T, "middle")
        b += ln(x, 417, x, 434, T, 3)
        b += r(x - 88, 560, 176, 60, G, 12) + t(x, 600, "Then pay", 28, 700, "#fff", "middle")
        b += ln(x, 526, x, 560, T, 3)
    b += t(800, 740, "Each milestone should have written acceptance criteria", 30, 600, G, "middle")
    b += t(800, 782, "so both sides know what counts as done", 26, 400, MUTE, "middle")
    return b


# ---------------------------------------------------------------- Mobile 1
def mobile_quote_breakdown():
    b = head("What a complete app quotation covers", "When two quotes differ a lot, one is leaving out work the other includes")
    rows = ["Discovery and scope", "UX and interface design", "Mobile app (Android and iPhone)", "Backend and database",
            "Admin dashboard", "Quality assurance on real devices", "Store preparation and release", "Handover and warranty"]
    missing = {1, 3, 4, 5, 6}
    for i, s in enumerate(rows):
        y = 200 + i * 74
        b += r(80, y, 800, 60, G if i % 2 == 0 else T, 10) + t(110, y + 40, s, 30, 600, "#fff")
        if i in missing:
            b += r(900, y + 6, 48, 48, "#FBE9E8", 24, C, 3) + path(f"M912,{y+18} l24,24 M936,{y+18} l-24,24", stroke=C, sw=5)
    b += r(980, 200, 540, 330, "#fff", 18, C, 4)
    b += t(1010, 262, "Cheaper quote?", 36, 700, C) + lines(1010, 318, ["Check whether these five", "are included or left out:", "design, backend, admin", "dashboard, testing, release"], 27, 500, INK, lh=38)
    b += r(980, 570, 540, 150, PALE, 18, T, 3)
    b += lines(1010, 630, ["Ask which items are included,", "excluded or still to be decided"], 28, 600, G, lh=42)
    return b


# ---------------------------------------------------------------- Mobile 2
def phone(x, y, w, h, bars, label, sub, older=False):
    s = r(x, y, w, h, G, 34) + r(x + 14, y + 22, w - 28, h - 44, "#fff", 16 if older else 20)
    s += r(x + w / 2 - 28, y + 8, 56, 8, M, 4)
    ix, iw = x + 30, w - 60
    s += r(ix, y + 52, iw, 44, M, 8) + r(ix, y + 112, iw, 70, PALE, 8)
    s += r(ix, y + 198, iw * 0.46, 70, PALE, 8) + r(ix + iw * 0.54, y + 198, iw * 0.46, 70, PALE, 8)
    s += r(ix, y + 284, iw, 30, T, 8)
    sx, by = x + w / 2 - 38, 745
    for k in range(4):
        hh = 12 + k * 9
        s += r(sx + k * 20, by - hh, 13, hh, T if k < bars else LINE, 3)
    if bars == 0:
        s += ln(sx - 8, by + 4, sx + 88, by - 52, C, 5)
    s += t(x + w / 2, 805, label, 29, 700, INK, "middle") + t(x + w / 2, 840, sub, 23, 400, MUTE, "middle")
    return s


def mobile_device_testing():
    b = phone(130, 225, 250, 440, 1, "Older phone", "limited memory, weak signal", True)
    b += phone(480, 195, 270, 480, 2, "Mid-range phone", "everyday use, patchy signal")
    b += phone(850, 165, 290, 520, 4, "Recent phone", "fast, strong signal")
    b += phone(1240, 225, 250, 440, 0, "Any phone, offline", "what does the app do now?", True)
    return b


# ---------------------------------------------------------------- Mobile 3
def mobile_release_path():
    xs = [180, 530, 880, 1230]
    y0 = 430
    b = ""
    for i in range(3):
        x1, x2 = xs[i] + 62, xs[i + 1] - 62
        dy = -60 if i % 2 == 0 else 60
        b += path(f"M{x1},{y0} C{x1+90},{y0+dy} {x2-90},{y0+dy} {x2},{y0}", stroke=T, sw=8, extra='stroke-dasharray="2 18"')
    b += path(f"M{xs[3]+62},{y0} L1370,{y0}", stroke=T, sw=8, extra='stroke-dasharray="2 18"')
    steps = [("Build", ["Android and", "iPhone versions"]), ("Test", ["real devices,", "weak networks"]),
             ("Store review", ["listing, privacy", "information, submission"]), ("Release", ["accounts in the", "company's name"])]
    for i, (x, (a, s_)) in enumerate(zip(xs, steps)):
        col = C if i == 2 else G
        b += circ(x, y0, 58, col, M, 5) + t(x, y0 + 14, str(i + 1), 40, 700, "#fff", "middle")
        b += t(x, 590, a, 34, 700, INK, "middle") + lines(x, 632, s_, 25, 400, MUTE, "middle", 32)
    b += r(1385, 320, 120, 220, G, 22) + r(1397, 340, 96, 180, M, 12) + path("M1420,430 l18,20 l36,-40", stroke=G, sw=9)
    return b


BUILDS = {
    "iot-connection-routes": iot_connection_routes,
    "iot-pilot-decision": iot_pilot_decision,
    "software-cost-drivers": software_cost_drivers,
    "software-milestone-plan": software_milestone_plan,
    "mobile-device-testing": mobile_device_testing,
    "mobile-release-path": mobile_release_path,
}


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1600, "height": 900})
        for name, fn in BUILDS.items():
            if only and name not in only:
                continue
            pg.set_content(wrap(fn()))
            png = pg.screenshot(type="png")
            Image.open(io.BytesIO(png)).convert("RGB").save(os.path.join(OUT, name + ".jpg"), quality=90, optimize=True)
            print("wrote", name + ".jpg")
        br.close()


if __name__ == "__main__":
    main(sys.argv[1:] or None)
