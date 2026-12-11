import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip, Rect
from art.characters import margo, pip
from art import props
from art.palette import *

# Season 2 finale layout (one-off): three narrow panels over one wide panel.
M, G, WID, HGT = 20, 16, 1000, 860
pw = (WID - 2 * M - 2 * G) / 3
ph = (HGT - 2 * M - G) / 2
rects = [Rect(M, M, pw, ph), Rect(M + pw + G, M, pw, ph), Rect(M + 2 * (pw + G), M, pw, ph),
         Rect(M, M + ph + G, WID - 2 * M, ph)]
s = Strip(width=WID, height=HGT, panels=rects, title="0024 12-C")
P = s.panels
W, H = pw, ph
FY = H * 0.78
F = s.font_family


def bottom_landing(p, w, y, x_edge):
    """Flat concrete landing at the foot of the flight, covering the steps below y left of x_edge."""
    p.add(rect(-10, y, x_edge + 10, H - y + 10, fill=props.CONCRETE, sw=0)
          + line(-10, y, x_edge, y, w=4))


# 1  the foot of the stairs: "Not this time."  (the door up top is still propped on the doorstop)
p = P[0]
xt, yt, run, rise = 214, 168, 32, 24
p.add(props.stairwell_bg(W, H, xt, yt, run=run, rise=rise))
yb = yt + 7 * rise
bottom_landing(p, W, yb, xt - 7 * run)
p.add(props.door_5(number="", font=F, ajar=True), x=264, y=yt, scale=0.48)
mx, my = props.stair_step(3, xt, yt, run, rise)
mk = 0.56
p.add(margo.draw("stand", "neutral", "left", look="down", pearl=True), x=mx, y=my, scale=mk)
px, pk = 46, 0.72
p.add(pip.draw("stand", "neutral", "right", look="up"), x=px, y=yb + 26, scale=pk)
p.balloon("Want me to come?", 8, 10, tail=(px + 14, yb + 26 - 150 * pk), max_width=112)
p.balloon("Not this time.", 128, 40, tail=(mx - 4, my - 200 * mk), max_width=104)

# 2  the 5th-floor landing: doorstop out, door shut
p = P[1]
p.add(props.stairwell_bg(W, H, 34, FY))
dx, dk = 238, 0.88
p.add(props.door_5(font=F), x=dx, y=FY, scale=dk)
mx, mk = 60, 0.78
p.add(margo.draw("cup", "deadpan", "right", look="side", pearl=True), x=mx, y=FY + 4, scale=mk)
hx, hy = mx + 34 * mk, FY + 4 - 122 * mk
p.add(props.doorstop(), x=hx + 6, y=hy + 12, scale=0.85)
p.add(circle(hx, hy, 8 * mk + 1, fill=SKIN_MARGO, w=3.5))
p.sfx("click", dx + 8, FY - 70, size=30, rotate=-6)

# 3  close-up: the knock
p = P[2]
p.add(rect(0, 0, W, H, fill=props.STAIR_WALL, sw=0)
      + rect(0, H - 120, W, 120, fill=props.STAIR_DADO, sw=0) + line(0, H - 120, W, H - 120, w=3, c="#6f8a80"))
dx, dk = 284, 1.6
p.add(props.door_5(number="", font=F), x=dx, y=H + 70, scale=dk)
mx, mk = 96, 1.45
my = H + 52
p.add(margo.draw("knock", "neutral", "right", look="side", pearl=True), x=mx, y=my, scale=mk)
fx, fy = mx + 78 * mk, my - 164 * mk
# fist: a bigger knuckled hand on the door
p.add(circle(fx, fy, 14, fill=SKIN_MARGO, w=3.5)
      + path(f"M{fx + 4},{fy - 10} Q{fx + 11},{fy - 4} {fx + 4},{fy + 1}", w=2.5)
      + path(f"M{fx + 4},{fy + 1} Q{fx + 11},{fy + 7} {fx + 4},{fy + 11}", w=2.5))
p.sfx("knock", fx - 14, fy - 64, size=34, rotate=-8)
p.sfx("knock", fx - 2, fy - 22, size=34, rotate=-8)

# 4  wide: the door opens. Light all the way down.
p = P[3]
W4 = p.rect.w
xt, yt, run, rise = 640, 168, 40, 20
p.add(props.stairwell_bg(W4, H, xt, yt, run=run, rise=rise))
yb = yt + 9 * rise
bottom_landing(p, W4, yb, xt - 9 * run)
p.add(f'<text x="96" y="{yb - 40}" text-anchor="middle" font-family="{F}" font-weight="700" '
      f'font-size="76" fill="{WALL_DARK}">4</text>')
dx, dk = 770, 0.7
p.add(props.door_5(font=F, open_=True), x=dx, y=yt, scale=dk)
L, R = dx - 50 * dk, dx + 50 * dk
p.add(props.light_spill([(R, yt - 190 * dk), (R, yt), (330, H), (90, H), (L, yt - 120 * dk), (L, yt - 190 * dk)], 0.5))
p.add(props.light_spill([(L, yt), (R, yt), (R + 60, yt + 10), (L - 80, yt + 10)], 0.8))
mx, mk = dx - 18, 0.6
p.add(margo.draw("stand", "neutral", "right", look="side", pearl=True), x=mx, y=yt, scale=mk)
px, pk = 196, 0.78
p.add(pip.draw("stand", "proud", "right", look="up"), x=px, y=yb + 30, scale=pk)
p.balloon("...12-C.", px + 50, yb - 150, tail=(px + 16, yb + 30 - 140 * pk), kind="whisper", max_width=110, size=18)

s.save(pathlib.Path(__file__).parent / "comic.svg")
