import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip
from art.characters import pip, fen
from art import props
from art.palette import *

s = Strip(width=1000, height=860, cols=2, rows=2, margin=20, gutter=16, title="0019 Golden Hour")
P = s.panels
W, H = P[0].rect.w, P[0].rect.h
FY = H * 0.78
F = s.font_family


def empty_desk(p, x, k):
    """A tidy, empty 5th-floor desk with its chair tucked behind it, desk front on the floor line."""
    top = FY - 104 * k
    p.add(props.chair_back(), x=x, y=top, scale=k)
    p.add(props.desk(170), x=x, y=top, scale=k)


# 1  the landing: the doorstop is still there, now tagged
p = P[0]
xt = 70
p.add(props.stairwell_bg(W, H, xt, FY))
dx = 250
p.add(props.door_5(font=F, ajar=True, tag=True), x=dx, y=FY)
px = dx + 128
p.add(pip.draw("stand", "happy", "left", look="side"), x=px, y=FY, scale=0.85)
p.caption("Fifth floor.", corner="top-left")
p.balloon("It's open. So this isn't knocking.", W - 200, 14, tail=(px - 10, FY - 126), max_width=180)

# 2  the reveal: bright, empty, afternoon
p = P[1]
p.add(props.fifth_floor_bg(W, H, FY, window_at=(W - 232, 18), window_size=(200, 186), beam=True))
for x in (250, 338, 426):
    empty_desk(p, x, 0.48)
px = 64
p.add(pip.draw("stand", "surprised", "right", look="up"), x=px, y=FY + 66, scale=0.9)
fx = 196
p.add(fen.draw("wave", "proud", "left", look="side", drizzle=0), x=fx, y=FY + 54, scale=0.74)
p.balloon("Where is everyone?", 12, 14, tail=(px + 4, FY + 66 - 160 * 0.9), max_width=150)
p.balloon("Offsite. Strategically.", 150, 120, tail=(fx - 4, FY + 54 - 128 * 0.74), max_width=150)

# 3  the flip chart
p = P[2]
p.add(props.fifth_floor_bg(W, H, FY, window_at=(W - 66, 40), window_size=(210, 220), sun=False, beam=True))
cx = 226
p.add(props.flip_chart([("INITIATIVES", True), ("1. RAINBOW", True), ("(IN PROGRESS)", False)], font=F, size=21),
      x=cx, y=FY + 34, scale=0.8)
fx = 372
p.add(fen.draw("tie", "flustered", "left", look="side", drizzle=3), x=fx, y=FY + 52, scale=0.98)
px = 74
p.add(pip.draw("stand", "neutral", "right", look="up"), x=px, y=FY + 64, scale=0.85)
p.balloon("How long has it been in progress?", 8, 10, tail=(px + 8, FY + 64 - 160 * 0.85), max_width=160)
p.balloon('Define "long."', W - 146, 40, tail=(fx - 10, FY + 52 - 150 * 0.98), max_width=130)

# 4  golden hour: a rainbow, going
p = P[3]
p.add(props.fifth_floor_bg(W, H, FY, window_at=(W - 250, 30), window_size=(226, 240), beam=True))
fx, fk = 236, 0.95
p.add(props.rainbow(r=118, band=8, fade=True), x=fx + 4, y=FY + 34 - 70 * fk)
p.add(fen.draw("stand", "polite", "right", look="up", drizzle=2), x=fx, y=FY + 34, scale=fk)
px = 70
p.add(pip.draw("point", "happy", "right", look="up"), x=px, y=FY + 70, scale=0.9)
p.balloon("Fen. Look up!", 8, 12, tail=(px + 4, FY + 70 - 160 * 0.9), max_width=130)
p.balloon("Oh no. I'm cheering up.", W - 150, 14, tail=(fx + 40, FY + 34 - 150 * fk), max_width=130)

s.save(pathlib.Path(__file__).parent / "comic.svg")
