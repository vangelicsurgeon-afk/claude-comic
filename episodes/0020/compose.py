import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip
from art.characters import margo, pip
from art import props
from art.palette import *

s = Strip(width=1000, height=860, cols=2, rows=2, margin=20, gutter=16, title="0020 Wrong Requester")
P = s.panels
W, H = P[0].rect.w, P[0].rect.h
FY = H * 0.78
DT = FY - 70  # desk top
F = s.font_family


def stage(p, window_at=None):
    p.add(props.office_bg(W, H, FY, window_at=window_at, night=True))


def tagged_folder():
    return props.folder(LAVENDER) + f'<g transform="translate(18,-30)">{props.refused_tag(F)}</g>'


def held_stamp(p, hx, hy, k=1.0, hand=SKIN_MARGO):
    """Stamp gripped at the handle by a hand at (hx, hy) (from 0013)."""
    p.add(props.stamp(), x=hx, y=hy + 22 * k, scale=k)
    p.add(circle(hx, hy, 8 * k, fill=hand, w=3.5))


# 1  the tower
p = P[0]; stage(p, window_at=(330, 60))
p.add(props.tube_station(), x=40, y=FY - 120)
mx = 318
p.add(margo.draw("write", "deadpan", "left", look="down", pearl=True), x=mx + 30, y=FY + 25, scale=0.8)
p.add(props.desk(190), x=mx, y=DT)
p.add(props.form_tower(30, lean=0.7), x=mx - 52, y=DT)
p.add(props.mug(False), x=mx + 66, y=DT)
px = 150
p.add(pip.draw("hold", "surprised", "right", look="up"), x=px, y=FY + 20, scale=1.0)
p.add(tagged_folder(), x=px + 30, y=FY - 2, scale=1.0)
p.balloon("Is that all one case?", 16, 14, tail=(px + 4, FY - 128), max_width=150)
p.balloon("Fourteen hundred and forty cases. All small.", W - 200, 14, tail=(mx + 36, 140), max_width=185)

# 2  close-up: Minute one
p = P[1]; stage(p, window_at=(-40, 150))
mx, my, k = W * 0.34, H * 1.42, 1.6
p.add(margo.draw("show", "smug", "right", look="side", pearl=True), x=mx, y=my, scale=k)
hx, hy = mx + 64 * k, my - 170 * k
p.add(props.minute_form(1, F), x=hx + 16, y=hy + 8 * k, scale=1.5)
p.add(circle(hx, hy, 8 * k, fill=SKIN_MARGO, w=3.5))
p.balloon("Minute one. He wakes up just before his alarm.", 14, 12, tail=(mx - 20, my - 250 * k), max_width=190)
p.balloon("Rested.", 10, 116, tail=(mx - 44, my - 250 * k), max_width=100)

# 3  Pip reads fast
p = P[2]; stage(p)
DT3 = FY + 5
px, k = W * 0.36, 1.35
p.add(pip.draw("point", "happy", "right", look="side"), x=px, y=DT3 + 50, scale=k)
hx, hy = px + 66 * k, DT3 + 50 - 70 * k
p.add(props.desk(300), x=px + 10, y=DT3)
p.add(props.form_tower(9, lean=0.4), x=px - 90, y=DT3)
p.add(props.minute_form(212, F, size=13), x=hx, y=hy + 8, scale=1.2)
p.add(circle(hx, hy, 8 * k, fill=LAVENDER, w=3.5))
p.balloon("Minute two-twelve: a green light. Two-thirteen: another green light.", 26, 12, tail=(px - 30, DT3 - 150), max_width=260)
p.balloon("He has a long drive.", W - 146, 150, tail=(W + 4, 230), max_width=130)

# 4  reverse angle, two stamps
p = P[3]; stage(p)
DT = FY - 84
px = 84
p.add(pip.draw("point", "proud", "right", look="down"), x=px, y=DT + 11, scale=1.1)
p.add(props.desk(170), x=px + 36, y=DT)
p.add(props.form_tower(10, lean=-0.3), x=190, y=DT, scale=0.8)
p.add(props.paper_stack(2), x=px + 72, y=DT)
ps = px + 66 * 1.1
held_stamp(p, ps, DT - 12 - 22 * 1.5 - 4, k=1.5, hand=LAVENDER)
mx = 402
p.add(margo.draw("write", "smug", "left", look="down", pearl=True), x=mx, y=DT + 66, scale=1.0)
p.add(props.desk(230), x=mx - 60, y=DT)
p.add(props.form_tower(14, lean=0.5), x=268, y=DT, scale=0.8)
p.add(props.paper_stack(6), x=mx - 62, y=DT)
held_stamp(p, mx - 62, DT - 60, k=1.2)
p.sfx("KA-CHUNK", 116, 128, size=24, rotate=-8)
p.sfx("KA-CHUNK", 222, 152, size=24, rotate=-4)
p.balloon("Margo, this is the best day of my life!", 14, 12, tail=(px - 34, DT - 64), max_width=200)
p.balloon("Wrong requester.", 234, 12, tail=(mx - 36, 72), max_width=120)

s.save(pathlib.Path(__file__).parent / "comic.svg")
