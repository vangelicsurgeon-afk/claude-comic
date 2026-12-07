import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip
from art.characters import margo, pip, fen
from art import props
from art.palette import *

s = Strip(width=1000, height=860, cols=2, rows=2, margin=20, gutter=16, title="0022 Ordering Pink")
P = s.panels
W, H = P[0].rect.w, P[0].rect.h
FY = H * 0.78
DT = FY - 70  # desk top
F = s.font_family
FEN_HAND = "#aeb4bf"


def stage(p, window_at=None):
    p.add(props.office_bg(W, H, FY, window_at=window_at, night=True))


def held(p, frag, hx, hy, k, hand, dy=34):
    """A sheet (origin bottom-centre) gripped at its middle by a hand at (hx, hy)."""
    p.add(frag, x=hx, y=hy + dy * k, scale=k)
    p.add(circle(hx, hy, 6.5 * k if hand == FEN_HAND else 8 * k, fill=hand, w=3.5))


# 1  official visit (establishing: tube left, Margo's desk, Pip's desk right)
p = P[0]; stage(p, window_at=(250, 56))
p.add(props.tube_station(), x=34, y=FY - 120)
fx, fk = 150, 0.85
p.add(fen.draw("point", "polite", "right", look="side", drizzle=0), x=fx, y=FY, scale=fk)
held(p, props.carbon_fan(), fx + 110 * fk, FY - 92 * fk, 0.8, FEN_HAND, dy=40)
mx = 318
p.add(margo.draw("stand", "neutral", "left", look="side", pearl=True), x=mx, y=FY + 25, scale=0.8)
p.add(props.desk(150), x=mx - 4, y=DT)
p.add(props.mug(False), x=mx + 40, y=DT)
p.add(props.paper_stack(2), x=mx - 36, y=DT)
px = 432
p.add(pip.draw("stand", "surprised", "left", look="side"), x=px, y=FY - 40, scale=0.72)
p.add(props.desk(96), x=px - 2, y=DT)
p.balloon("Official visit. Medium needs a signature from Small.", 14, 12, tail=(fx - 10, FY - 132), max_width=210)
p.balloon("Upstairs needs us?", W - 150, 88, tail=(px - 6, FY - 116), max_width=130)

# 2  scope (two-shot at Margo's desk)
p = P[1]; stage(p, window_at=(300, 40))
fx, fk = 140, 1.1
p.add(fen.draw("point", "worried", "right", look="side", drizzle=1), x=fx, y=FY + 10, scale=fk)
hx, hy = fx + 110 * fk, FY + 10 - 92 * fk
p.add(props.carbon_sheet(), x=hx + 30, y=hy + 44)  # gripped at its left edge
p.add(circle(hx, hy, 7, fill=FEN_HAND, w=3.5))
mx = 370
p.add(margo.draw("stand", "neutral", "left", look="down", pearl=True), x=mx, y=DT + 66, scale=1.0)
p.add(props.desk(200), x=mx - 30, y=DT)
p.add(props.mug(False), x=mx + 30, y=DT)
p.balloon("Case 4790. We refused it on scope.", 12, 12, tail=(fx - 20, FY - 150), max_width=200)
p.balloon("Revised scope: fourteen hundred and forty small.", 30, 112, tail=(fx + 10, FY - 140), max_width=210)

# 3  insert: Form 31 on the desk, Margo signing
p = P[2]
p.add(rect(0, 0, W, H, fill=WOOD, sw=0))
p.add(line(0, 96, W, 104, w=2, c="#7d5434") + line(0, 330, W, 322, w=2, c="#7d5434"))
p.add(f'<g transform="translate(36,96) rotate(-3)">{props.retraction_form(F, signature="M. Vo")}</g>')
# pen nib at the end of the signature (approx.)
p.add(f'<g transform="translate(288,298) rotate(80) scale(1.15)">{props.pen()}</g>')
p.balloon("Three copies?", 14, 12, tail=(80, -6), max_width=130)
p.balloon("We'd never insult you with one.", W - 214, 12, tail=(W - 60, -6), max_width=190)

# 4  the pink one (reverse angle: Pip's desk left, Margo's desk, Fen on the right, so Margo speaks first)
p = P[3]; stage(p, window_at=(150, 40))
px = 52
p.add(pip.draw("stand", "happy", "right", look="side"), x=px, y=FY - 30, scale=0.62)
p.add(props.desk(80), x=px - 4, y=DT + 14)
mx = 178
p.add(margo.draw("show", "happy", "right", look="side", pearl=True), x=mx, y=DT + 66, scale=1.0)
p.add(props.desk(180), x=mx + 14, y=DT)
p.add(props.mug(False), x=mx - 40, y=DT)
hx, hy = mx + 64, DT + 66 - 170
p.add(props.carbon_sheet(props.CARBON_PINK), x=hx + 32, y=hy + 30)  # gripped at its left edge, held high
p.add(circle(hx, hy, 8, fill=SKIN_MARGO, w=3.5))
fx, fk = 352, 1.05
p.add(fen.draw("tie", "surprised", "left", look="up", drizzle=0), x=fx, y=FY + 10, scale=fk)
held(p, props.carbon_fan(pink=False), fx + 76 * fk, FY + 10 - 44 * fk, 0.7, FEN_HAND, dy=36)
p.balloon("I keep the pink.", 14, 12, tail=(mx - 34, 120), max_width=120)
p.balloon("Noted. Upstairs is ordering pink. At scale.", W - 196, 40, tail=(fx + 10, FY - 150), max_width=180)

s.save(pathlib.Path(__file__).parent / "comic.svg")
