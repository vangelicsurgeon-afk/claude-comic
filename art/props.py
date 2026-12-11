"""Props and settings for the Department. Fragments use local origin as documented.

desk(w)            origin: top-centre of desktop surface; draws the front panel below it
folder(color)      origin: bottom-centre; a case folder standing/lying ~44 wide
mug(steam)         origin: bottom-centre; ~28 wide
tube_station()     origin: bottom-centre; wall pneumatic-tube mouth with brass hatch ~70 wide
clipboard()        origin: top-left of the board, ~52x66
stamp()            origin: bottom-centre; rubber stamp ~30 tall
paper_stack(n)     origin: bottom-centre; n sheets ~50 wide
window(night)      origin: top-left; 120x150 window
earring(scale)     origin: bottom-centre; silver hoop ~26 tall (draw it big for close-ups)
tin()              origin: bottom-centre; round button tin ~40 wide, lid slightly ajar
form(color)        origin: bottom-centre; one flat sheet ~44x56 (white, pink, yellow copies)
office_bg(w, h, ...) full-panel background: wall, floor line, optional window
street_bg(w, h)    full-panel rainy night street
bus()              origin: bottom-centre of wheels; ~300x110 mustard city bus, side view, facing right
runner()           origin: feet; ~90 tall commuter with umbrella running right
old_file()         origin: bottom-centre; fat bundle of lavender folders tied with string, ~70x60
request_slip()     origin: bottom-centre; small child's request slip ~50x38 with wobbly scribble lines
big_form(extra)    origin: top-left; a ~260x150 form lying on a desk (seen at a slant-free angle);
                   extra="FOUND BY REQUESTER" adds a hand-drawn ticked box at the bottom
review_form(line, name, font)  origin: top-left; ~380x250 PROBATIONARY REVIEW form (close-up insert),
                   printed fields plus an optional handwritten evaluation line
scribble(dry)      origin: start of the stroke; ~70 wide; dry=True grey scratch marks (no ink), else a clean blue ink line
pen()              origin: nib tip; ~110 long rust pen pointing down-left, held by a hand (Margo skin)
"""
from .palette import *


def desk(w=300, drawer_open=False, in_drawer=""):
    """Desk seen from the front; origin at the top-left-centre of the desktop (x centred, y = top).
    drawer_open=True pulls the drawer out toward the viewer: a dark interior shows above its front.
    in_drawer: an SVG fragment drawn inside the open drawer (origin at the interior's bottom-centre,
    i.e. it is hidden below by the drawer front), e.g. a folder going in (ep 0018)."""
    top = rect(-w / 2, 0, w, 14, fill=WOOD, sw=4, r=3)
    body = rect(-w / 2 + 14, 14, w - 28, 90, fill="#b98355", sw=4)
    dw = min(90, w - 60)  # narrow desks (e.g. Pip's, w~140) get a narrower drawer
    x0 = -w / 2 + 30
    if not drawer_open:
        drawer = rect(x0, 30, dw, 56, fill="#a87647", sw=3) + circle(x0 + dw / 2, 58, 4, fill=MUSTARD, w=2.5)
        return body + drawer + top
    cx = x0 + dw / 2
    hole = rect(x0, 30, dw, 56, fill="#3a2a22", sw=3)
    # the pulled-out drawer: side walls in perspective, interior, then a front lower and wider
    inner = (path(f"M{x0 - 6},{54} L{x0},{30} L{x0 + dw},{30} L{x0 + dw + 6},{54} Z", fill="#5a3f2c", w=3)
             + rect(x0 + 2, 32, dw - 4, 10, fill="#3a2a22", sw=0))
    contents = f'<g transform="translate({cx},{60})">{in_drawer}</g>' if in_drawer else ""
    front = rect(x0 - 8, 54, dw + 16, 50, fill="#a87647", sw=3.5, r=2) + circle(cx, 78, 4.5, fill=MUSTARD, w=2.5)
    return body + hole + top + inner + contents + front


def refused_tag(font="Comic Neue"):
    """Small rust REFUSED tag on a string, origin at the string's top (tie it to a folder corner)."""
    return (line(0, 0, 6, 10, w=2, c=INK)
            + f'<g transform="translate(6,10) rotate(12)">'
            + rect(-4, 0, 44, 18, fill=RUST, sw=2.5, r=2) + circle(0, 9, 2.2, fill=PAPER, w=1.5)
            + f'<text x="20" y="13.5" text-anchor="middle" font-family="{font}" font-weight="700" '
              f'font-size="9.5" fill="#ffffff">REFUSED</text></g>')


def open_folder(color=LAVENDER, slip=True):
    """A folder held open toward the reader, ~130 x 90, origin at the bottom-centre (the spine).
    slip=True clips props.request_slip-style wobbly lines inside the right half."""
    out = (path("M0,0 L-64,-6 L-66,-88 L-2,-82 Z", fill=color, w=3.5)
           + path("M0,0 L64,-6 L66,-88 L2,-82 Z", fill=color, w=3.5)
           + path("M-66,-88 L-66,-96 L-44,-96 L-38,-87", fill=color, w=3.5)
           + line(0, 0, 0, -82, w=2.5, c="#b9aee0"))
    if slip:
        out += (path("M10,-12 L56,-16 L57,-74 L11,-70 Z", fill="#fffdf4", w=3)
                + path("M18,-60 q4,-4 8,0 t8,0 t8,0 t8,0", w=2.2)
                + path("M18,-47 q4,4 8,0 t8,0 t8,0", w=2.2)
                + path("M18,-34 q3,-3 6,0 t6,0 t6,0", w=2.2)
                + rect(26, -78, 18, 10, fill="#9aa0a6", sw=2.5, r=1))  # clip
    return out


def folder(color=MUSTARD):
    return (rect(-22, -30, 44, 30, fill=color, sw=3.5, r=2)
            + path("M-22,-30 L-22,-36 L-6,-36 L0,-30", fill=color, w=3.5)
            + line(-14, -16, 14, -16, w=2.5))


def mug(steam=True):
    s = ""
    if steam:
        s = path("M-4,-30 Q-9,-38 -4,-44 M5,-30 Q0,-38 5,-44", stroke="#9aa0a6", w=2.5)
    return s + rect(-12, -24, 24, 24, fill="#fff", sw=3.5, r=4) + path("M12,-18 Q22,-18 22,-10 Q22,-4 12,-5", w=3.5)


def tube_station():
    return (rect(-36, -96, 72, 96, fill="#8a6a3b", sw=4, r=6)
            + ellipse(0, -52, 24, 24, fill="#1f1a24", w=4)
            + rect(-30, -96, 60, 12, fill=MUSTARD, sw=3.5, r=3)
            + path("M0,-130 L0,-96", stroke=INK, w=14) + path("M0,-130 L0,-96", stroke="#c9a24b", w=8))


def clipboard():
    return (rect(0, 0, 52, 66, fill=WOOD, sw=3.5, r=3) + rect(6, 8, 40, 52, fill="#fff", sw=2.5)
            + rect(16, -4, 20, 10, fill="#9aa0a6", sw=3, r=2)
            + line(12, 22, 40, 22, w=2.5) + line(12, 32, 40, 32, w=2.5) + line(12, 42, 32, 42, w=2.5))


def stamp():
    return (rect(-14, -12, 28, 12, fill=RUST, sw=3.5, r=2) + rect(-5, -30, 10, 18, fill="#c8956b", sw=3.5, r=3)
            + ellipse(0, -32, 9, 5, fill="#c8956b", w=3.5))


def paper_stack(n=4):
    out = ""
    for i in range(n):
        out += rect(-25, -6 * (i + 1), 50, 6, fill="#fff", sw=2.5)
    return out


def window(night=True):
    sky = NIGHT if night else "#aee0f5"
    out = rect(0, 0, 120, 150, fill=sky, sw=5)
    if night:
        for (x, y) in ((22, 22), (86, 36), (60, 70), (30, 100), (96, 108)):
            out += circle(x, y, 2.4, fill=FLAME_CORE, w=0)
        out += circle(88, 26, 11, fill=PAPER, w=0)
    out += line(60, 0, 60, 150, w=5) + line(0, 75, 120, 75, w=5)
    out += rect(-8, 150, 136, 10, fill=WOOD, sw=4, r=2)
    return out


def earring():
    return (circle(0, -14, 12, fill="none", stroke=INK, w=6) + circle(0, -14, 12, fill="none", stroke="#c9ced6", w=3)
            + circle(0, -29, 3.5, fill="#c9ced6", w=2.5))


def tin():
    return (rect(-20, -22, 40, 22, fill=RUST, sw=3.5, r=3) + rect(-22, -30, 44, 9, fill=MUSTARD, sw=3.5, r=3)
            + circle(-8, -10, 3, fill=PAPER, w=2) + circle(6, -12, 3, fill=PAPER, w=2))


def form(color="#ffffff"):
    return (rect(-22, -56, 44, 56, fill=color, sw=3, r=1)
            + line(-14, -42, 14, -42, w=2.5) + line(-14, -32, 14, -32, w=2.5) + line(-14, -22, 4, -22, w=2.5))


def office_bg(w, h, floor_y=None, window_at=None, night=False):
    """Back wall, wainscot stripe and floor for a panel of size w x h."""
    floor_y = floor_y if floor_y is not None else h * 0.78
    wall = WALL if not night else "#7ea9ae"
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{wall}"/>'
    out += f'<rect x="0" y="{floor_y - 70}" width="{w}" height="70" fill="{WALL_DARK}" opacity="0.28"/>'
    out += line(0, floor_y - 70, w, floor_y - 70, w=3, c=WALL_DARK)
    out += f'<rect x="0" y="{floor_y}" width="{w}" height="{h - floor_y}" fill="{FLOOR}"/>'
    out += line(0, floor_y, w, floor_y, w=4)
    if window_at:
        out += f'<g transform="translate({window_at[0]},{window_at[1]})">{window(night=True)}</g>'
    return out


def note(big=False):
    """Hollis's tube note. origin: bottom-centre; small folded slip ~34x24, or big=True a ~300x190 close-up slip with typed text."""
    if not big:
        return (rect(-17, -24, 34, 24, fill="#fffdf4", sw=3, r=1) + line(-17, -24, 0, -12, w=2.5) + line(17, -24, 0, -12, w=2.5))
    return (rect(-150, -190, 300, 190, fill="#fffdf4", sw=4, r=2)
            + line(-110, -60, 110, -60, w=2.5, c="#9aa0a6")
            + "")


def street_bg(w, h, ground_y=None):
    """Rainy night street: dark sky, kerb, wet road, a few rain streaks. Full panel."""
    gy = ground_y if ground_y is not None else h * 0.72
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{NIGHT}"/>'
    for (x, y) in ((50, 40), (180, 70), (330, 30), (420, 90)):
        out += circle(x, y, 2, fill=FLAME_CORE, w=0)
    out += f'<rect x="0" y="{gy}" width="{w}" height="{h - gy}" fill="#3b4366"/>'
    out += rect(-4, gy - 14, w + 8, 14, fill="#8d8aa0", sw=3.5)
    for i in range(14):
        x = 20 + i * (w / 13)
        out += line(x, 20 + (i % 3) * 40, x - 10, 50 + (i % 3) * 40, w=2, c="#9fb4d8")
    return out


def bus(doors_open=False):
    """Side view of a city bus facing right. origin: bottom-centre of the wheels line; ~300 wide, ~110 tall."""
    out = rect(-150, -100, 300, 84, fill=MUSTARD, sw=4, r=10)
    for i in range(4):
        out += rect(-136 + i * 52, -88, 42, 34, fill="#d9ecf2", sw=3, r=3)
    door_fill = "#1f1a24" if doors_open else "#d9ecf2"
    out += rect(78, -90, 46, 62, fill=door_fill, sw=3.5, r=3) + line(101, -90, 101, -28, w=3)
    out += rect(128, -88, 18, 34, fill="#d9ecf2", sw=3, r=3)
    out += rect(-150, -34, 300, 6, fill=RUST, sw=0)
    for x in (-90, 90):
        out += circle(x, -14, 17, fill=INK, w=4) + circle(x, -14, 6, fill="#9aa0a6", w=2.5)
    out += circle(142, -42, 4, fill=FLAME_CORE, w=2.5)
    return out


def runner(stride=True):
    """Small commuter in a rust coat running right, holding an umbrella. origin: feet; ~90 tall."""
    legs = path("M0,-34 L-14,0 M0,-34 L16,-8 L10,0", w=5) if stride else line(0, -34, 0, 0, w=5)
    coat = path("M-12,-70 Q-18,-34 -14,-26 L16,-26 Q16,-50 8,-70 Z", fill=RUST, w=4)
    head = circle(0, -80, 11, fill="#d9a07a", w=4)
    umb = path("M-6,-90 L18,-60", w=3.5) + path("M0,-96 Q22,-110 40,-82 Q20,-90 0,-96 Z", fill=LAVENDER, w=3.5)
    arm = path("M4,-62 L20,-72", w=4)
    return legs + coat + arm + head + umb


def sky_bg(w, h, horizon_y=None, sun_x=None):
    """Morning sky: peach-to-gold bands, low sun, far skyline silhouette. Full panel.
    horizon_y default 62% of h; sun sits half-risen on the skyline at sun_x (default centre)."""
    hy = horizon_y if horizon_y is not None else h * 0.62
    sx = sun_x if sun_x is not None else w * 0.5
    bands = ["#f8d9b8", "#f9cfa6", "#fbc48f", "#fcdca0"]
    out = ""
    bh = hy / len(bands)
    for i, c in enumerate(bands):
        out += f'<rect x="0" y="{i * bh:.1f}" width="{w}" height="{bh + 1:.1f}" fill="{c}"/>'
    out += f'<circle cx="{sx:.1f}" cy="{hy - 105:.1f}" r="{w * 0.11:.1f}" fill="{FLAME_CORE}" stroke="{INK}" stroke-width="4"/>'
    for i, (cx, cy, rx) in enumerate(((w * 0.18, hy * 0.28, 60), (w * 0.82, hy * 0.2, 75))):
        out += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="12" fill="#fff5e6" stroke="{INK}" stroke-width="3"/>'
    # skyline silhouette
    x, i = 0, 0
    heights = [40, 70, 50, 95, 60, 45, 80, 55, 100, 65]
    widths = [50, 40, 60, 45, 55, 50, 40, 60, 45, 70]
    while x < w:
        bw, bh2 = widths[i % 10], heights[i % 10]
        out += f'<rect x="{x}" y="{hy - bh2:.1f}" width="{bw}" height="{bh2 + h * 0.4:.1f}" fill="#8a7a9a" stroke="{INK}" stroke-width="3"/>'
        x += bw - 2; i += 1
    return out


def roof_bg(w, h, roof_y=None, sky=True, sun_x=None):
    """Rooftop: sky behind, flat roof floor, low parapet along the front edge, water tank and vent pipes.
    roof_y = y where the roof surface starts (default 72% of h)."""
    ry = roof_y if roof_y is not None else h * 0.72
    out = sky_bg(w, h, horizon_y=ry - 20, sun_x=sun_x) if sky else ""
    out += f'<rect x="0" y="{ry}" width="{w}" height="{h - ry}" fill="#9a9aa8"/>'
    out += line(0, ry, w, ry, w=4)
    out += rect(-4, ry - 22, w + 8, 22, fill="#c9c3cf", sw=4)
    return out


def water_tank():
    """origin: bottom-centre; roof water tank on stilts ~90 wide, 150 tall."""
    return (line(-30, 0, -30, -50, w=5) + line(30, 0, 30, -50, w=5)
            + rect(-45, -125, 90, 75, fill="#a8624a", sw=4, r=6)
            + path("M-48,-125 L0,-150 L48,-125 Z", fill="#8c4f3c", w=4)
            + line(-45, -100, 45, -100, w=2.5) + line(-45, -75, 45, -75, w=2.5))


def roof_door():
    """origin: bottom-centre; small stair-head door ~80 wide with 'ROOF' sign. Open=False."""
    return (rect(-40, -120, 80, 120, fill="#6e8b8e", sw=4)
            + rect(-30, -105, 60, 105, fill=WALL_DARK, sw=3.5)
            + circle(20, -50, 4, fill=MUSTARD, w=2.5)
            + rect(-26, -145, 52, 22, fill="#fff5c8", sw=3, r=2)
            + f'<text x="0" y="-129" text-anchor="middle" font-family="Comic Neue, sans-serif" font-weight="700" font-size="15" fill="{INK}">ROOF</text>')


def old_file():
    out = ""
    for i in range(7):
        y = -8 - i * 7
        out += rect(-34 + (i % 2) * 3, y - 6, 68, 8, fill=LAVENDER if i % 3 else "#d9cff5", sw=2.5, r=1.5)
    out += rect(-30, -66, 24, 8, fill=LAVENDER, sw=2.5, r=1.5)  # tab on top folder
    out += line(4, -64, 4, 0, w=3, c="#8a6a4a") + line(-36, -30, 40, -30, w=3, c="#8a6a4a")
    out += path("M4,-64 q-10,-12 -2,-14 q8,2 2,14 q10,-10 12,-2 q-4,6 -12,2", stroke="#8a6a4a", w=2.5)
    return out


def request_slip():
    return (rect(-25, -38, 50, 38, fill="#fffdf4", sw=3, r=1)
            + path("M-18,-28 q4,-4 8,0 t8,0 t8,0 t8,0", w=2.2)
            + path("M-18,-18 q4,4 8,0 t8,0 t8,0", w=2.2)
            + path("M-18,-9 q3,-3 6,0 t6,0", w=2.2))


def big_form(extra=None, font="Comic Neue"):
    out = rect(0, 0, 260, 150, fill="#ffffff", sw=3.5, r=2)
    for i, y in enumerate((24, 44, 64)):
        out += line(18, y, 150 if i == 2 else 240, y, w=2.5, c="#9aa0a6")
    out += rect(18, 82, 14, 14, fill="none", sw=2.5) + rect(18, 104, 14, 14, fill="none", sw=2.5)
    out += line(40, 90, 130, 90, w=2.5, c="#9aa0a6") + line(40, 112, 120, 112, w=2.5, c="#9aa0a6")
    if extra:
        # the hand-drawn box: wobbly, in pen, taller than the printed rows
        out += path("M8,118 L252,120 L250,149 L10,147 Z", fill="#fff5c8", stroke=INK, w=3)
        out += path("M16,123 L36,124 L35,143 L16,142 Z", fill="#ffffff", stroke=INK, w=3)
        out += path("M18,132 L25,140 L40,118", stroke=RUST, w=4.5)
        out += (f'<text x="44" y="142" font-family="{font}" font-weight="bold" font-size="19" '
                f'fill="{INK}">{extra}</text>')
    return out


def review_form(handwritten=None, name="PIP", font="Comic Neue"):
    t = lambda x, y, txt, size=18, weight="normal", fill=INK, extra="": (
        f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" '
        f'fill="{fill}"{extra}>{txt}</text>')
    out = rect(0, 0, 380, 250, fill="#ffffff", sw=4, r=2)
    out += rect(0, 0, 380, 44, fill=WALL_DARK, sw=4, r=2)
    out += t(18, 30, "PROBATIONARY REVIEW", 22, "bold", "#ffffff")
    out += t(18, 80, "Name:", 18, "bold", "#6b6f75") + line(80, 84, 360, 84, w=2.5, c="#9aa0a6")
    out += t(96, 79, name, 24, "bold")
    out += t(18, 124, "Evaluation", 18, "bold", "#6b6f75") + t(118, 124, "(one line):", 18, "normal", "#6b6f75")
    out += line(118, 128, 210, 128, w=2, c="#6b6f75")
    out += line(18, 178, 360, 178, w=2.5, c="#9aa0a6")
    out += line(18, 228, 360, 228, w=2.5, c="#c9cdd2")
    if handwritten:
        out += t(26, 170, handwritten, 30, "bold", "#1d3a7a", ' transform="rotate(-2 26 170)"')
    return out


def pen():
    out = path("M0,0 L8,-14 L14,-10 Z", fill=INK, w=2)
    out += f'<g transform="rotate(-55)">{rect(14, -6, 100, 12, fill=RUST, sw=3.5, r=5)}</g>'
    # hand gripping the barrel
    out += ellipse(42, -56, 22, 17, fill=SKIN_MARGO, w=3.5)
    out += path("M30,-46 q-6,8 4,10", w=3)
    return out


def scribble(dry=True):
    if dry:
        return (path("M0,0 l10,-6 l8,8 l10,-7 l9,7", stroke="#8a8378", w=2.5)
                + path("M44,-2 l10,-6 l8,7", stroke="#8a8378", w=2.5))
    return path("M0,0 q10,-10 20,-2 t20,-2 t20,-3 t16,0", stroke="#1d3a7a", w=3.5)


def supply_closet(open_=True):
    """Supply closet door in the wall. origin: bottom-centre of the doorway (on the floor line).
    Doorway 150x250. open_=True shows an impossibly deep interior of receding shelves and a door swung out on the right."""
    W2, T = 75, -250
    bx0, bx1, by0, by1 = -16, 16, -152, -108  # far back wall
    if not open_:
        return (rect(-W2, T, 2 * W2, -T, fill="#8a6a3b", sw=4, r=2) + circle(W2 - 18, -120, 5, fill=MUSTARD, w=3)
                + rect(-W2 - 8, T - 8, 2 * W2 + 16, 8 - T, fill="none", sw=4))
    out = ""
    # interior planes: ceiling, floor, side walls, back wall
    out += path(f"M{-W2},{T} L{W2},{T} L{bx1},{by0} L{bx0},{by0} Z", fill="#3f5f63", w=0, stroke="none")
    out += path(f"M{-W2},0 L{W2},0 L{bx1},{by1} L{bx0},{by1} Z", fill="#a8987a", w=0, stroke="none")
    out += path(f"M{-W2},{T} L{bx0},{by0} L{bx0},{by1} L{-W2},0 Z", fill="#557c80", w=0, stroke="none")
    out += path(f"M{W2},{T} L{bx1},{by0} L{bx1},{by1} L{W2},0 Z", fill="#4c7276", w=0, stroke="none")
    out += rect(bx0, by0, bx1 - bx0, by1 - by0, fill="#2c4245", sw=0)
    lerp = lambda a, b, t: a + (b - a) * t
    cols = [MUSTARD, RUST, LAVENDER, "#ffffff", MUSTARD, "#fff3b0"]
    k = 0
    for side in (-1, 1):
        fx, bx = side * W2, (bx1 if side > 0 else bx0)
        for f in (0.22, 0.44, 0.66, 0.88):
            yf, yb = lerp(T, 0, f), lerp(by0, by1, f)
            # boxes sitting on this shelf, shrinking with depth
            for d in (0.06, 0.32, 0.55, 0.72, 0.84):
                x = lerp(fx, bx, d)
                y = lerp(yf, yb, d)
                sc = 1 - d * 0.82
                bw, bh = 26 * sc, 30 * sc
                x0 = x - (bw if side > 0 else 0) - side * 3 * sc
                out += rect(x0, y - bh, bw, bh, fill=cols[k % len(cols)], sw=max(1, 2.5 * sc))
                k += 1
            out += line(fx, yf, bx, yb, w=3, c=INK)
    # depth rails
    for d in (0.35, 0.6, 0.78):
        for side in (-1, 1):
            x = lerp(side * W2, (bx1 if side > 0 else bx0), d)
            out += line(x, lerp(T, by0, d), x, lerp(0, by1, d), w=1.5, c="#2c4245")
    out += rect(bx0, by0, bx1 - bx0, by1 - by0, fill="none", sw=1.5)
    # frame + open door (hinged on the right, swung toward the viewer)
    out += rect(-W2 - 8, T - 8, 2 * W2 + 16, 8 - T, fill="none", sw=4)
    out += line(-W2, T, -W2, 0, w=4) + line(W2, T, W2, 0, w=4) + line(-W2, T, W2, T, w=4)
    out += path(f"M{W2+8},{T-8} L{W2+58},{T+14} L{W2+58},{18} L{W2+8},0 Z", fill="#8a6a3b", w=4)
    out += circle(W2 + 48, -110, 5, fill=MUSTARD, w=3)
    # sign
    out += rect(-46, T - 44, 92, 26, fill="#fffdf4", sw=3, r=3)
    out += (f'<text x="0" y="{T-25}" text-anchor="middle" font-family="Comic Neue" font-weight="bold" '
            f'font-size="15" fill="{INK}">SUPPLIES</text>')
    return out


def ream(banded=True):
    """A fat new ream of forms. origin: bottom-centre; ~80x44. banded=True adds the kraft paper band."""
    out = path("M-40,-44 L40,-44 L40,0 L-40,0 Z", fill="#ffffff", w=4)
    for y in (-34, -24, -14):
        out += line(-36, y, 36, y, w=1.5, c="#c9cdd2")
    if banded:
        out += rect(-12, -46, 24, 48, fill="#d9b98a", sw=3)
    return out


def closure_form(font="Comic Neue", ticked=None):
    """Close-up of the reprinted FORM 1 (case closure). origin: top-left; ~380x260.
    Three printed tick boxes, the third being FOUND BY REQUESTER (adopted from Pip's hand-drawn box, ep 0011).
    ticked: index of a box to tick in rust, or None."""
    t = lambda x, y, txt, size=18, weight="bold", fill=INK: (
        f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}">{txt}</text>')
    out = rect(0, 0, 380, 260, fill="#ffffff", sw=4, r=2)
    out += rect(0, 0, 380, 44, fill=WALL_DARK, sw=4, r=2)
    out += t(18, 30, "FORM 1 · CASE CLOSURE", 22, "bold", "#ffffff")
    out += t(18, 76, "Case no.", 16, "bold", "#6b6f75") + line(92, 80, 220, 80, w=2.5, c="#9aa0a6")
    out += t(18, 102, "Closed by:", 16, "bold", "#6b6f75")
    for i, label in enumerate(("STAMPED", "EXCEEDS SMALL (REFER UP)", "FOUND BY REQUESTER")):
        y = 118 + i * 36
        out += rect(22, y, 20, 20, fill="#ffffff", sw=3)
        out += t(54, y + 17, label, 19)
        if ticked == i:
            out += path(f"M25,{y+10} L31,{y+17} L44,{y-4}", stroke=RUST, w=4.5)
    out += line(18, 226, 362, 226, w=1.5, c="#c9cdd2")
    out += t(18, 250, "Approved:", 17, "bold", "#6b6f75") + t(108, 251, "H.", 22, "bold", INK)
    out += t(160, 250, "Rev. 11/26", 12, "normal", "#9aa0a6")
    return out


def folded_sheet():
    """A blank form folded in half, ~34x24. origin: centre. For tucking into Margo's bun (ep 0014)."""
    return (rect(-17, -12, 34, 24, fill="#ffffff", sw=3, r=1) + rect(-17, -12, 34, 7, fill=WALL_DARK, sw=3, r=1)
            + path("M-17,12 L-11,6 L17,6", fill="none", stroke=INK, w=2.5)  # back half of the fold peeking out
            + line(-11, 0, 9, 0, w=1.5, c="#c9cdd2"))


def note_card(lines, font="Comic Neue", handled=False, size=17, crease=False):
    """Hollis note held up or lying flat, legible. origin: top-left; ~170 wide, height grows with lines.
    lines: list of typed lines (INK, bold). handled=True adds a rotated rust HANDLED stamp impression."""
    h = 30 + size * 1.3 * len(lines)
    out = rect(0, 0, 170, h, fill="#fffdf4", sw=3.5, r=2)
    if crease:  # fold line, kept near the top edge so it never strikes through text
        out += line(0, 12, 170, 12, w=1.5, c="#d9d2bf")
    for i, t in enumerate(lines):
        y = 22 + size + i * size * 1.3 - size * 0.3
        out += (f'<text x="14" y="{y:.1f}" font-family="{font}" font-weight="700" font-size="{size}" '
                f'fill="{INK}">{t}</text>')
    if handled:
        out += (f'<g transform="translate(92,{h - 24}) rotate(-10)">'
                f'<rect x="-62" y="-18" width="124" height="34" fill="none" stroke="{RUST}" stroke-width="3.5" rx="3"/>'
                f'<text x="0" y="9" text-anchor="middle" font-family="{font}" font-weight="700" font-size="24" '
                f'fill="{RUST}" letter-spacing="2">HANDLED</text></g>')
    return out


# --------------------------------------------------------------------------- #
# Stairwell (ep 0016)
# --------------------------------------------------------------------------- #
STAIR_WALL = "#d6d9cc"
STAIR_DADO = "#9fb3a8"
CONCRETE = "#b3b1aa"
RAIN = "#8fa3b5"


def stair_step(k, x_top, y_top, run=56, rise=26):
    """Centre-x and tread y of step k below a landing edge at (x_top, y_top); k=0 is the landing itself
    (returns x_top + run/2). The flight descends to the LEFT."""
    if k == 0:
        return x_top + run / 2, y_top
    return x_top - (k - 0.5) * run, y_top + k * rise


def stairwell_bg(w, h, x_top, y_top, run=56, rise=26):
    """Full-panel stairwell: pale putty wall, green dado band following the stairs, a concrete flight
    descending to the left from a landing edge at (x_top, y_top), landing floor to the right, handrail
    over the flight. Use stair_step() to place feet on a tread."""
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{STAIR_WALL}"/>'
    # profile from right edge along landing, then down the steps
    pts = [(w + 10, y_top), (x_top, y_top)]
    x, y = x_top, y_top
    while x > -run and y < h + rise:
        y += rise; pts.append((x, y)); x -= run; pts.append((x, y))
    prof = " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    # dado: band 90 above the nosing line
    d = 92
    slope = rise / run
    xl = -20
    yl = y_top + (x_top - xl) * slope
    out += path(f"M{w+10},{y_top-d} L{x_top},{y_top-d} L{xl},{yl-d} L{xl},{h+40} L{w+10},{h+40} Z",
                fill=STAIR_DADO, stroke="none", w=0)
    out += path(f"M{w+10},{y_top-d} L{x_top},{y_top-d} L{xl},{yl-d}", stroke="#6f8a80", w=3)
    out += path(f"M{prof} L{x - 20},{h + 40} L{w + 10},{h + 40} Z", fill=CONCRETE, w=4)
    # handrail over the flight, ending in a post at the top
    rh = 62
    yl = y_top + (x_top + 6 - xl) * slope
    for k in (1, 3, 5, 7):
        sx, sy = stair_step(k, x_top, y_top, run, rise)
        if sy < h + 10:
            out += line(sx, sy, sx, y_top - rh + (x_top + 6 - sx) * slope, w=2.5, c="#6b7176")
    out += line(x_top + 6, y_top - rh, xl, yl - rh, w=6, c=INK) + line(x_top + 6, y_top - rh, xl, yl - rh, w=2.5, c="#8d9aa3")
    out += line(x_top + 6, y_top, x_top + 6, y_top - rh, w=5, c=INK)
    return out


def door_5(number="5", font="Comic Neue", ajar=False, tag=False, open_=False):
    """Plain stairwell fire door with a big painted floor number on the wall to its LEFT.
    origin: bottom-centre of the door; door ~100x190, number ~70 tall centred at x=-110.
    ajar=True: the door swings inward a little on its LEFT hinge, a warm late-afternoon light
    shows in the gap on the right, and a rust rubber doorstop is wedged under it."""
    out = rect(-58, -198, 116, 198, fill="#8d9aa3", sw=4)  # frame
    if open_:  # ep 0024: swung wide inward on its LEFT hinge; the doorway is all flat light, nothing behind it shown
        out += rect(-50, -190, 100, 190, fill=DOOR_LIGHT, sw=4)
        out += path("M-50,0 L-50,-190 L-32,-180 L-32,-8 Z", fill="#6f8a80", w=4)  # door slab, edge-on
        out += line(-41, -100, -41, -92, w=3, c="#c9c3cf")
        out += (f'<text x="-118" y="-96" text-anchor="middle" font-family="{font}" font-weight="700" '
                f'font-size="96" fill="{WALL_DARK}">{number}</text>')
        return out
    if ajar:
        out += rect(-50, -190, 100, 190, fill="#ffd98a", sw=4)  # light beyond
        out += path("M-50,0 L-50,-190 L-12,-184 L-12,-5 Z", fill="#6f8a80", w=4)  # door, foreshortened
        out += path("M-40,-172 L-24,-171 L-24,-128 L-40,-129 Z", fill="#c9d6dc", w=3)
        out += path("M-46,-102 L-16,-100 L-16,-90 L-46,-91 Z", fill="#c9c3cf", w=3)
        out += path("M50,0 L50,-190 L-12,-184 L-12,-5 Z", fill="#ffe7b0", w=0)
        out += line(50, 0, 50, -190, w=4)
        out += path("M-14,0 L56,0 L-14,-28 Z", fill=RUST, w=3.5)  # doorstop wedge
        if tag:  # Fen's paper tag on the doorstop (ep 0019): string from the wedge, cream tag lying on the floor
            out += path("M2,-12 Q16,-2 28,8", w=2)
            out += (f'<g transform="translate(26,4) rotate(-6)">' + rect(0, 0, 40, 20, fill="#fffdf4", sw=2.5, r=2)
                    + circle(5, 10, 2, fill=PAPER, w=1.5) + line(12, 8, 34, 8, w=1.8) + line(12, 14, 28, 14, w=1.8) + "</g>")
        out += (f'<text x="-118" y="-96" text-anchor="middle" font-family="{font}" font-weight="700" '
                f'font-size="96" fill="{WALL_DARK}">{number}</text>')
        return out
    out += rect(-50, -190, 100, 190, fill="#6f8a80", sw=4)
    out += rect(-28, -168, 34, 44, fill="#c9d6dc", sw=3)  # narrow wired glass
    out += line(-28, -146, 6, -146, w=1.2, c="#8d9aa3") + line(-11, -168, -11, -124, w=1.2, c="#8d9aa3")
    out += rect(-42, -100, 84, 12, fill="#c9c3cf", sw=3, r=4)  # push bar
    out += (f'<text x="-118" y="-96" text-anchor="middle" font-family="{font}" font-weight="700" '
            f'font-size="96" fill="{WALL_DARK}">{number}</text>')
    return out


DOOR_LIGHT = "#ffe7b0"


def doorstop(tag=True):
    """Fen's loose rust rubber doorstop (0017/0019), out from under the door (ep 0024).
    origin: bottom-centre of the wedge lying on the floor; ~70x28. With tag=True Fen's cream tag hangs off it
    on a string to the right."""
    out = path("M-35,0 L35,0 L-35,-28 Z", fill=RUST, w=3.5)
    if tag:
        out += path("M-12,-14 Q8,-4 22,6", w=2)
        out += (f'<g transform="translate(20,0) rotate(-6)">' + rect(0, 0, 40, 20, fill="#fffdf4", sw=2.5, r=2)
                + circle(5, 10, 2, fill=PAPER, w=1.5) + line(12, 8, 34, 8, w=1.8) + line(12, 14, 28, 14, w=1.8) + "</g>")
    return out


def held_doorstop(tag=True):
    """The doorstop held point-down by its thick end (origin at the grip); the tag dangles below."""
    out = path("M-14,0 L14,0 L0,62 Z", fill=RUST, w=3.5)
    if tag:
        out += path("M6,20 Q20,40 16,64", w=2)
        out += (f'<g transform="translate(2,62) rotate(8)">' + rect(0, 0, 40, 20, fill="#fffdf4", sw=2.5, r=2)
                + circle(5, 10, 2, fill=PAPER, w=1.5) + line(12, 8, 34, 8, w=1.8) + line(12, 14, 28, 14, w=1.8) + "</g>")
    return out


def light_spill(points, opacity=0.55):
    """A flat wedge of warm doorway light (ep 0024). points: list of (x, y) in panel coords. The one
    sanctioned opacity tint for light, drawn after the background and before characters."""
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points) + " Z"
    return f'<path d="{d}" fill="{DOOR_LIGHT}" opacity="{opacity}"/>'


def puddle(drops=3):
    """Rainwater seeping from under a door. origin: centre of the puddle on the floor; ~90 wide."""
    out = path("M-44,0 Q-46,-7 -28,-8 Q-10,-11 8,-8 Q30,-10 44,-4 Q50,2 36,5 Q10,9 -20,6 Q-44,6 -44,0 Z",
               fill=RAIN, w=3)
    out += path("M-24,-2 Q-8,-5 6,-3", stroke="#c9d6dc", w=2.5)
    for i, (dx, dy) in enumerate(((-26, -18), (2, -30), (28, -16))[:drops]):
        out += path(f"M{dx},{dy-12} Q{dx+7},{dy} {dx},{dy+3} Q{dx-7},{dy} {dx},{dy-12} Z", fill=RAIN, w=2.5)
    return out


def form_fan(labels, font="Comic Neue", hand=SKIN_MARGO, spread=24):
    """A hand of forms fanned like playing cards, each with a big bold number on a teal header
    (left-aligned so every label shows past the next card).
    origin: the grip (bottom-centre), hand drawn over it. Each sheet ~78x104 at scale 1."""
    n = len(labels)
    out = ""
    for i, lab in enumerate(labels):
        a = (i - (n - 1) / 2) * spread
        out += (f'<g transform="rotate({a:.1f})"><g transform="translate(-39,-118)">'
                + rect(0, 0, 78, 104, fill="#ffffff", sw=3, r=2) + rect(0, 0, 78, 30, fill=WALL_DARK, sw=3, r=2)
                + f'<text x="7" y="23" font-family="{font}" font-weight="700" font-size="20" fill="#ffffff">{lab}</text>'
                + line(10, 46, 66, 46, w=2, c="#c9cdd2") + line(10, 60, 66, 60, w=2, c="#c9cdd2") + line(10, 74, 50, 74, w=2, c="#c9cdd2")
                + "</g></g>")
    out += circle(0, -8, 13, fill=hand, w=3.5)
    return out


# --------------------------------------------------------------------------- #
# 5th floor, Medium Miracles (ep 0019)
# --------------------------------------------------------------------------- #
FIFTH_WALL = "#fbe9c6"
FIFTH_TRIM = "#e8c98d"
FIFTH_FLOOR = "#efe0c0"
AFTERNOON = ("#ffe6ad", "#ffd58c", "#f9c07a", "#f4ad73")
SUNLIGHT = "#fff3cf"


def afternoon_window(w=220, h=250, sun=True):
    """Big 5th-floor window: late-afternoon sky bands, a low gold sun, a warm skyline. origin: top-left."""
    out = ""
    bh = h / len(AFTERNOON)
    for i, c in enumerate(AFTERNOON):
        out += f'<rect x="0" y="{i * bh:.1f}" width="{w}" height="{bh + 1:.1f}" fill="{c}"/>'
    if sun:
        out += circle(w * 0.6, h * 0.66, 30, fill=FLAME_CORE, w=3.5)
    x, i = 0, 0
    hs, ws = [34, 56, 42, 70, 48, 38, 62], [36, 30, 44, 34, 40, 32, 46]
    while x < w:
        out += f'<rect x="{x}" y="{h - hs[i % 7]}" width="{ws[i % 7]}" height="{hs[i % 7]}" fill="#c98f7a" stroke="{INK}" stroke-width="2.5"/>'
        x += ws[i % 7] - 2; i += 1
    out += rect(0, 0, w, h, fill="none", sw=5)
    out += line(w / 2, 0, w / 2, h, w=5) + line(0, h * 0.45, w, h * 0.45, w=5)
    out += rect(-10, h, w + 20, 12, fill="#e6d6b4", sw=4, r=2)
    return out


def fifth_floor_bg(w, h, floor_y=None, window_at=None, window_size=(220, 250), sun=True, beam=False):
    """5th floor: warm cream wall, a thin gold trim line, pale floor; optional big afternoon window at
    window_at=(x, y) (top-left). beam=True lays a pale sunlight patch on the floor below the window."""
    fy = floor_y if floor_y is not None else h * 0.78
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{FIFTH_WALL}"/>'
    out += line(0, fy - 36, w, fy - 36, w=3, c=FIFTH_TRIM)
    out += f'<rect x="0" y="{fy}" width="{w}" height="{h - fy}" fill="{FIFTH_FLOOR}"/>'
    if window_at and beam:
        wx, _ = window_at
        ww = window_size[0]
        out += f'<path d="M{wx - 60},{fy} L{wx + ww - 40},{fy} L{wx + ww - 140},{h} L{wx - 200},{h} Z" fill="{SUNLIGHT}"/>'
    out += line(0, fy, w, fy, w=4)
    if window_at:
        out += f'<g transform="translate({window_at[0]},{window_at[1]})">{afternoon_window(*window_size, sun=sun)}</g>'
    return out


def chair_back():
    """Office chair back seen behind a desk. origin: bottom-centre (put it at the desk top, draw before the desk)."""
    return line(0, 0, 0, -18, w=5) + rect(-24, -58, 48, 42, fill="#8fb3b0", sw=3.5, r=8)


def rainbow(r=90, band=7, fade=False):
    """A small rainbow arc, origin at the centre of its base; r = outer radius.
    fade=True draws the same arc paler (going away)."""
    cols = [RUST, FLAME, FLAME_CORE, "#8cc08a", "#7fa9d6", "#a68fd0"]
    out = ""
    for i, c in enumerate(cols):
        rr = r - band * (i + 0.5)
        out += f'<path d="M{-rr:.1f},0 A{rr:.1f},{rr:.1f} 0 0 1 {rr:.1f},0" fill="none" stroke="{c}" stroke-width="{band + 0.6}"/>'
    ro, ri = r, r - band * len(cols)
    out += f'<path d="M{-ro},0 A{ro},{ro} 0 0 1 {ro},0 M{-ri},0 A{ri},{ri} 0 0 1 {ri},0" fill="none" stroke="{INK}" stroke-width="2"/>'
    if fade:
        return f'<g opacity="0.38">{out}</g>'
    return out


def flip_chart(lines, font="Comic Neue", size=22):
    """Flip chart on an easel; lines = [(text, bold), ...] printed on the pad.
    origin: floor under the centre; pad ~170x190, top ~ -300."""
    out = (line(-70, 0, -50, -230, w=5) + line(70, 0, 50, -230, w=5) + line(0, -40, 0, -240, w=5)
           + rect(-92, -128, 184, 12, fill=WOOD, sw=3.5, r=3))
    out += rect(-86, -300, 172, 176, fill="#ffffff", sw=4, r=2) + rect(-60, -308, 120, 12, fill="#8d9aa3", sw=3, r=3)
    y = -300 + size * 1.5
    for text, bold in lines:
        out += (f'<text x="-72" y="{y}" font-family="{font}" font-weight="{700 if bold else 400}" '
                f'font-size="{size}" fill="{INK}">{text}</text>')
        y += size * 1.45
    return out


def form_tower(n=30, lean=0.6, seed=4):
    """A tall, slightly wonky stack of forms. Origin bottom-centre; each sheet ~6 high, ~64 wide.
    lean = average sideways drift per sheet (px); small deterministic wobble on top."""
    out = ""
    x = 0.0
    for i in range(n):
        wob = ((i * 7 + seed) % 5 - 2) * 0.9
        x += lean
        out += rect(-32 + x + wob, -6 * (i + 1), 64, 6, fill="#fff", sw=2.2)
    return out


def minute_form(n=1, font="Comic Neue", size=15):
    """One held form, ~84x104, with a legible teal 'MINUTE n' header band and a few printed lines.
    Origin bottom-centre (put the holding hand just below)."""
    w, h = 84, 104
    out = rect(-w / 2, -h, w, h, fill="#fff", sw=3, r=1)
    out += rect(-w / 2, -h, w, 26, fill=WALL_DARK, sw=3, r=1)
    out += (f'<text x="0" y="{-h + 19}" text-anchor="middle" font-family="{font}" font-weight="bold" '
            f'font-size="{size}" fill="{PAPER}">MINUTE {n}</text>')
    for k, y in enumerate((-64, -50, -36)):
        out += line(-30, y, 30 if k < 2 else 10, y, w=2.5)
    out += rect(-30, -24, 12, 12, fill="#fff", sw=2.2)
    out += line(-14, -18, 20, -18, w=2.2)
    return out


# ---- Ep 0021: the dad's day (outside the Department) --------------------------------- #
BEDROOM_WALL = "#f6dcc6"
HOME_WALL = "#f1dfb4"
HOME_FLOOR = "#c9a77e"
ROAD = "#7d8392"
DAY_SKY = "#cfdbe6"
GO_GREEN = "#2fd06a"


def dawn_window(w=150, h=170):
    """Window onto a dawn sky (sky_bg clipped), with a cross frame. origin top-left."""
    cid = f"dawnclip{w}x{h}"
    out = f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{h}"/></clipPath></defs>'
    out += f'<g clip-path="url(#{cid})">{sky_bg(w, h, horizon_y=h * 0.95, sun_x=w * 0.62)}</g>'
    out += rect(0, 0, w, h, fill="none", sw=6) + line(w / 2, 0, w / 2, h, w=4) + line(0, h / 2, w, h / 2, w=4)
    out += rect(-10, h, w + 20, 10, fill=PAPER, sw=3.5)
    return out


def home_bg(w, h, floor_y=None, wall=HOME_WALL):
    """A small home interior: plain warm wall, skirting, wooden floor. Full panel."""
    fy = floor_y if floor_y is not None else h * 0.78
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{wall}"/>'
    out += f'<rect x="0" y="{fy}" width="{w}" height="{h - fy}" fill="{HOME_FLOOR}"/>'
    out += rect(-4, fy - 12, w + 8, 12, fill=PAPER, sw=3)
    for i in range(1, 5):
        out += line(0, fy + i * (h - fy) / 4.5, w, fy + i * (h - fy) / 4.5, w=2, c="#a98a63")
    return out


def bed(w=260, front=False):
    """Single bed, headboard on the LEFT. origin: floor, centre. Mattress top at y=-74.
    front=False draws headboard, frame and pillow (put the sleeper on top);
    front=True draws the blanket and front rail over the sleeper's legs."""
    x0 = -w / 2
    if not front:
        out = rect(x0 - 6, -150, 22, 150, fill=WOOD, sw=4, r=4)
        out += rect(x0, -74, w, 50, fill=PAPER, sw=4, r=6)
        out += path(f"M{x0 + 18},-74 Q{x0 + 22},-104 {x0 + 64},-98 Q{x0 + 80},-90 {x0 + 76},-74 Z", fill="#ffffff", w=3.5)
        return out
    out = path(f"M{x0 + 60},-66 Q{x0 + w * 0.6},-82 {x0 + w + 6},-70 L{x0 + w + 6},-14 L{x0 + 52},-14 Z", fill=LAVENDER, w=4)
    out += path(f"M{x0 + 80},-40 Q{x0 + w * 0.6},-50 {x0 + w - 8},-42", stroke="#cdbff0", w=3)
    out += rect(x0, -26, w + 8, 18, fill=WOOD, sw=4, r=3)
    out += line(x0 + 10, -8, x0 + 10, 0, w=6) + line(x0 + w - 4, -8, x0 + w - 4, 0, w=6)
    return out


def nightstand():
    """origin: floor, centre. ~74 wide, top at y=-86."""
    return (rect(-37, -86, 74, 78, fill=WOOD, sw=4, r=3) + line(-30, -50, 30, -50, w=3)
            + circle(0, -66, 3.5, fill=MUSTARD, w=2.5) + line(-30, -8, -30, 0, w=5) + line(30, -8, 30, 0, w=5))


def alarm_clock(text="6:59", font="Comic Neue", size=30):
    """Bedside digital clock with big digits. origin: bottom-centre; ~96x56."""
    out = path("M-48,0 L-44,-56 L44,-56 L48,0 Z", fill=INK, w=4)
    out += rect(-36, -46, 72, 36, fill="#1b2a1f", sw=2.5, r=3)
    out += (f'<text x="0" y="-17" text-anchor="middle" font-family="{font}, sans-serif" font-weight="700" '
            f'font-size="{size}" fill="{GO_GREEN}">{text}</text>')
    return out


def day_road_bg(w, h, far_kerb=None, near_kerb=None):
    """Overcast morning road, side-on: pale sky, a muted far skyline, far pavement, road with lane dashes,
    near pavement. Full panel. far_kerb/near_kerb are the y of the road's far and near edges."""
    fk = far_kerb if far_kerb is not None else h * 0.58
    nk = near_kerb if near_kerb is not None else h * 0.88
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{DAY_SKY}"/>'
    x, i = 0, 0
    hs = [70, 110, 85, 130, 95, 60, 120, 80]
    while x < w:
        bh = hs[i % 8]; bw = 58 + (i * 17) % 30
        out += f'<rect x="{x}" y="{fk - 22 - bh}" width="{bw}" height="{bh + 30}" fill="#aab6c4" stroke="{INK}" stroke-width="2.5"/>'
        x += bw - 2; i += 1
    out += f'<rect x="0" y="{fk - 22}" width="{w}" height="22" fill="#b8b2a8"/>' + line(0, fk - 22, w, fk - 22, w=3)
    out += f'<rect x="0" y="{fk}" width="{w}" height="{nk - fk}" fill="{ROAD}"/>' + line(0, fk, w, fk, w=3.5)
    mid = (fk + nk) / 2
    for k in range(0, int(w) + 60, 90):
        out += line(k, mid, k + 46, mid, w=6, c="#f3efe2", cap="butt")
    out += f'<rect x="0" y="{nk}" width="{w}" height="{h - nk}" fill="#b8b2a8"/>' + line(0, nk, w, nk, w=3.5)
    return out


def traffic_light(on="green", pole=170):
    """Traffic light on a pole. origin: base of the pole. Housing ~44x110 above the pole; only the lit lamp has colour."""
    cols = {"red": "#e0443a", "amber": "#f0a92e", "green": GO_GREEN}
    top = -pole
    out = line(0, 0, 0, top, w=9) + line(0, 0, 0, top, w=4, c="#5b6170")
    out += rect(-22, top - 110, 44, 112, fill="#3a3f52", sw=4, r=8)
    for j, name in enumerate(("red", "amber", "green")):
        cy = top - 88 + j * 34
        lit = name == on
        if lit:
            out += circle(0, cy, 22, fill=cols[name], stroke="none", w=0).replace("<circle", '<circle opacity="0.35"')
        out += circle(0, cy, 12, fill=cols[name] if lit else "#59606f", w=3)
    return out


def car(driver="", color="#5f8fb0"):
    """Small hatchback, side view, facing right. origin: bottom-centre of the wheels; ~220x100.
    driver: SVG fragment placed in the front window (origin = seat point; use dad.draw('sit') at scale ~0.5)."""
    body = path("M-108,-20 L-108,-52 Q-104,-62 -86,-64 L-60,-96 Q-52,-104 -36,-104 L36,-104 Q50,-104 60,-90 L78,-64 "
                "Q104,-60 110,-46 L110,-20 Z", fill=color, w=4)
    glass = path("M-50,-64 L-30,-92 L-2,-92 L-2,-64 Z", fill="#d9ecf2", w=3) + path("M6,-64 L6,-92 L34,-92 Q44,-92 52,-82 L64,-64 Z", fill="#d9ecf2", w=3)
    cid = "carglass"
    clip = (f'<defs><clipPath id="{cid}"><path d="M6,-64 L6,-92 L34,-92 Q44,-92 52,-82 L64,-64 Z"/></clipPath></defs>')
    drv = f'<g clip-path="url(#{cid})"><g transform="translate(30,-20)">{driver}</g></g>' if driver else ""
    out = body + glass + clip + drv + path("M6,-64 L6,-92 L34,-92 Q44,-92 52,-82 L64,-64 Z", w=3)
    out += line(-2, -64, -2, -24, w=2.5) + line(8, -50, 22, -50, w=3)
    out += circle(102, -48, 5, fill=FLAME_CORE, w=2.5) + rect(-110, -40, 10, 10, fill=RUST, sw=2.5)
    for x in (-66, 66):
        out += circle(x, -18, 18, fill=INK, w=4) + circle(x, -18, 7, fill="#9aa0a6", w=2.5)
    return out


def armchair(color=RUST):
    """Armchair seen from the front-side. origin: floor, centre; ~150 wide, ~140 tall."""
    return (rect(-62, -140, 124, 90, fill=color, sw=4, r=18)
            + rect(-76, -86, 30, 70, fill=color, sw=4, r=10) + rect(46, -86, 30, 70, fill=color, sw=4, r=10)
            + rect(-50, -66, 100, 46, fill="#d97a62", sw=4, r=8)
            + line(-60, -16, -60, 0, w=6) + line(60, -16, 60, 0, w=6))


def floor_lamp(on=True):
    """Floor lamp with a drum shade. origin: base centre; ~210 tall. on=True adds a soft glow."""
    out = ""
    if on:
        out += f'<ellipse cx="0" cy="-176" rx="90" ry="70" fill="{FLAME_CORE}" opacity="0.35"/>'
    out += ellipse(0, -4, 26, 7, fill=INK, w=3) + line(0, -4, 0, -170, w=5)
    out += path("M-34,-160 L-24,-206 L24,-206 L34,-160 Z", fill="#fff1c4" if on else PAPER, w=4)
    return out


def side_table():
    """Small round side table. origin: floor centre; top at y=-90, ~80 wide."""
    return (ellipse(0, -90, 42, 9, fill=WOOD, w=4) + line(0, -84, 0, -8, w=6)
            + path("M-24,0 L0,-12 L24,0", w=5))


def phone(lit=True, buzz=False):
    """Mobile phone lying flat-ish (seen from the front, upright). origin: bottom-centre; ~30x50.
    lit=True shows a bright screen; buzz=True adds vibration marks either side."""
    out = rect(-15, -52, 30, 52, fill="#3a3f52", sw=3.5, r=5)
    out += rect(-10, -46, 20, 36, fill="#bff0ff" if lit else "#59606f", sw=2, r=2)
    if buzz:
        for s in (-1, 1):
            out += path(f"M{s * 22},-40 Q{s * 28},-34 {s * 22},-28 M{s * 30},-46 Q{s * 38},-34 {s * 30},-22", w=3)
    return out


# --------------------------------------------------------------------------- #
# Ep 0022 (Form 31, triplicate)
# --------------------------------------------------------------------------- #
CARBON_YELLOW = "#fbe98c"
CARBON_PINK = "#f7c6d4"


def carbon_sheet(color="#ffffff", w=70, h=90):
    """One small held copy of a form: header band in WALL_DARK, a few grey field lines.
    origin: bottom-centre. color = white / CARBON_YELLOW / CARBON_PINK."""
    out = rect(-w / 2, -h, w, h, fill=color, sw=3.5, r=2)
    out += rect(-w / 2, -h, w, 16, fill=WALL_DARK, sw=3.5, r=2)
    for i in range(4):
        y = -h + 32 + i * 14
        out += line(-w / 2 + 9, y, w / 2 - 9 - (i % 2) * 14, y, w=2, c="#9aa0a6")
    return out


def carbon_fan(spread=14, w=70, h=90, pink=True):
    """White, yellow and pink copies of the same form fanned slightly (pink at the back, white in front).
    pink=False leaves only white and yellow (the pink has been torn off). origin: bottom-centre of the white sheet."""
    out = ""
    cols = (CARBON_PINK, CARBON_YELLOW, "#ffffff") if pink else (CARBON_YELLOW, "#ffffff")
    for i, c in enumerate(cols):
        k = len(cols) - 1 - i
        out += (f'<g transform="translate({-k * spread * 0.6:.1f},{-k * 4}) rotate({-k * 7})">'
                f'{carbon_sheet(c, w, h)}</g>')
    return out


def retraction_form(font="Comic Neue", signature="M. Vo", ink="#1d3a7a"):
    """Close-up of FORM 31 · RETRACTION OF REFUSAL lying on the desk, with yellow and pink copies peeking
    beneath (offset down-right). origin: top-left of the white copy; ~400x280 including the copies.
    'EXCEEDS SMALL' is struck through in rust; the signature line carries blue handwriting (signature)."""
    t = lambda x, y, txt, size=18, weight="bold", fill=INK, extra="": (
        f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}"{extra}>{txt}</text>')
    out = rect(20, 20, 380, 260, fill=CARBON_PINK, sw=4, r=2)
    out += rect(10, 10, 380, 260, fill=CARBON_YELLOW, sw=4, r=2)
    out += rect(0, 0, 380, 260, fill="#ffffff", sw=4, r=2)
    out += rect(0, 0, 380, 44, fill=WALL_DARK, sw=4, r=2)
    out += t(16, 30, "FORM 31 · RETRACTION OF REFUSAL", 19, "bold", "#ffffff")
    out += t(18, 80, "Case no.", 16, "bold", "#6b6f75") + t(96, 82, "4790", 24, "bold", INK)
    out += t(18, 124, "Refused as:", 16, "bold", "#6b6f75")
    out += t(122, 126, "EXCEEDS SMALL", 24, "bold", INK)
    out += line(116, 117, 312, 113, w=5, c=RUST)
    out += t(18, 168, "Revised:", 16, "bold", "#6b6f75") + t(100, 170, "1,440 x SMALL", 22, "bold", INK)
    out += line(18, 236, 362, 236, w=2.5, c="#9aa0a6")
    out += t(18, 228, "Signed (Small):", 15, "bold", "#6b6f75")
    if signature:
        out += t(150, 228, signature, 34, "bold", ink, ' transform="rotate(-4 150 228)"')
    return out


# ---- Ep 0023: Pip's Form 9 for Margo ------------------------------------------------ #
def tower_band(label="SECONDS", font="Comic Neue", w=78, size=14):
    """Kraft paper band with a printed label, wrapped round a form_tower. origin: centre of the band (~w x 22)."""
    return (rect(-w / 2, -11, w, 22, fill="#d9b98a", sw=3, r=2)
            + f'<text x="0" y="5" text-anchor="middle" font-family="{font}" font-weight="bold" '
              f'font-size="{size}" fill="{INK}">{label}</text>')


def form9_sheet(color="#ffffff", w=70, h=90, font="Comic Neue"):
    """A held FORM 9 copy: like carbon_sheet but with a big '9' in a mustard header so it reads apart
    from the teal-headed minute/seconds forms. origin: bottom-centre."""
    out = rect(-w / 2, -h, w, h, fill=color, sw=3.5, r=2)
    out += rect(-w / 2, -h, w, 26, fill=MUSTARD, sw=3.5, r=2)
    out += (f'<text x="0" y="{-h + 21}" text-anchor="middle" font-family="{font}" font-weight="bold" '
            f'font-size="22" fill="{INK}">9</text>')
    for i in range(3):
        y = -h + 42 + i * 14
        out += line(-w / 2 + 9, y, w / 2 - 9 - (i % 2) * 14, y, w=2, c="#9aa0a6")
    return out


def recess_form(font="Comic Neue", employee="Margo Voss", duration="as long as needed",
                approved="H.", stamped=True, ink="#1d3a7a"):
    """Close-up of FORM 9 · REQUEST FOR RECESS (mustard header). origin: top-left; 380x260.
    Handwritten fields in blue; a rotated rust APPROVED stamp impression beside a typed approver."""
    t = lambda x, y, txt, size=18, weight="bold", fill=INK, extra="": (
        f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}"{extra}>{txt}</text>')
    out = rect(0, 0, 380, 260, fill="#ffffff", sw=4, r=2)
    out += rect(0, 0, 380, 44, fill=MUSTARD, sw=4, r=2)
    out += t(16, 30, "FORM 9 · REQUEST FOR RECESS", 20, "bold", INK)
    out += t(18, 88, "Employee:", 16, "bold", "#6b6f75") + line(104, 94, 362, 94, w=2.5, c="#9aa0a6")
    out += t(110, 86, employee, 28, "bold", ink, ' transform="rotate(-2 110 86)"')
    out += t(18, 148, "Duration:", 16, "bold", "#6b6f75") + line(104, 154, 362, 154, w=2.5, c="#9aa0a6")
    out += t(108, 146, duration, 26, "bold", ink, ' transform="rotate(-2 108 146)"')
    out += line(18, 186, 362, 186, w=1.5, c="#c9cdd2")
    out += t(18, 232, "Approved:", 17, "bold", "#6b6f75") + t(108, 234, approved, 26, "bold", INK)
    if stamped:
        out += (f'<g transform="translate(262,222) rotate(-9)" opacity="0.9">'
                + rect(-80, -24, 160, 46, fill="none", stroke=RUST, sw=4.5, r=4)
                + f'<text x="0" y="12" text-anchor="middle" font-family="{font}" font-weight="bold" '
                  f'font-size="30" fill="{RUST}">APPROVED</text></g>')
    return out
