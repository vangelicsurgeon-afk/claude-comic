import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip
from art.characters import margo, pip
from art import props
from art.palette import *

s = Strip(width=1000, height=860, cols=2, rows=2, margin=20, gutter=16, title="0023 Pink Copy's Mine")
P = s.panels
W, H = P[0].rect.w, P[0].rect.h
FY = H * 0.78
F = s.font_family


def stage(p, window_at=None):
    p.add(props.office_bg(W, H, FY, window_at=window_at, night=True))


def margo_carry(p, x, y, k, facing, expression, look="side", n=12):
    """Margo carrying the SECONDS tower in both arms (pose `carry`)."""
    sg = -1 if facing == "left" else 1
    p.add(margo.draw("carry", expression, facing, look=look, pearl=True), x=x, y=y, scale=k)
    tx, ty = x + sg * 42 * k, y - 96 * k
    p.add(props.form_tower(n, lean=0.3), x=tx, y=ty, scale=k)
    p.add(props.tower_band("SECONDS", F), x=tx, y=ty - 3 * n * k, scale=k)
    for hx in (10, 74):
        p.add(circle(x + sg * hx * k, y - 104 * k, 8 * k, fill=SKIN_MARGO, w=3.5))


def lav_hand(p, x, y, r=7):
    p.add(circle(x, y, r, fill=LAVENDER, w=3))


# 1  the offer (Pip left, Margo coming out of the supply closet on the right)
p = P[0]; stage(p, window_at=(40, 60))
p.add(props.supply_closet(), x=380, y=FY, scale=0.85)
mx, mk = 330, 0.85
margo_carry(p, mx, FY + 8, mk, "left", "deadpan")
px, pk = 120, 1.0
p.add(pip.draw("wave", "proud", "right", look="side"), x=px, y=FY - 14, scale=pk)
hx, hy = px + 58 * pk, FY - 14 - 96 * pk
p.add(props.form9_sheet(font=F), x=hx, y=hy + 4, scale=1.0)
lav_hand(p, hx, hy + 2)
p.balloon("I filled in a Form 9 for you.", 14, 12, tail=(px - 6, FY - 186), max_width=170)
p.balloon("I don't take recess.", W - 196, 30, tail=(mx - 26, FY - 196), max_width=150)

# 2  sent up (reverse angle: Margo left, tube on the right so Margo's line reads first)
p = P[1]; stage(p, window_at=(170, 40))
tk = 1.25
tx, ty = W - 70, FY - 56
p.add(props.tube_station(), x=tx, y=ty, scale=tk)
mx_, my_ = tx, ty - 52 * tk
# white + yellow copies sliding into the mouth: clipped at the mouth's centre line
p.add(f'<defs><clipPath id="slot23"><rect x="0" y="0" width="{mx_ + 4:.1f}" height="{H}"/></clipPath></defs>')
sheets = (f'<g transform="translate({mx_ - 8},{my_ - 4}) rotate(-96)">{props.form9_sheet(props.CARBON_YELLOW, font=F)}</g>'
          f'<g transform="translate({mx_ - 4},{my_ + 2}) rotate(-90)">{props.form9_sheet(font=F)}</g>')
p.add(f'<g clip-path="url(#slot23)">{sheets}</g>')
pk = 0.95
px = mx_ - 62 - 66 * pk
py = my_ + 70 * pk
p.add(pip.draw("point", "happy", "right", look="side"), x=px, y=py, scale=pk)
lav_hand(p, px + 66 * pk, py - 70 * pk)
# pink copy kept, held low at Pip's far side
p.add(props.form9_sheet(props.CARBON_PINK, w=48, h=62, font=F), x=px - 34 * pk, y=py - 6 * pk, scale=0.9, rotate=-6)
lav_hand(p, px - 32 * pk, py - 38 * pk, 6)
mx, mk = 96, 0.85
margo_carry(p, mx, FY + 8, mk, "right", "surprised", look="side")
p.balloon("A Form 9 needs a senior's approval.", 14, 12, tail=(mx + 6, FY - 200), max_width=180)
p.balloon("That's why I'm sending it up.", W - 200, 12, tail=(px - 6, py - 158 * pk), max_width=160)
p.sfx("fwip", mx_ - 44, my_ + 70, size=32, rotate=-10)

# 3  insert: it came back approved
p = P[2]
p.add(rect(0, 0, W, H, fill="#7ea9ae", sw=0))
p.add(f'<g transform="translate(40,92) rotate(-3)">{props.recess_form(F)}</g>')
arm = f"M{W + 10},{H + 10} Q{W - 40},{H - 40} {W - 64},{H - 98}"
p.add(path(arm, stroke=INK, w=22) + path(arm, stroke=LAVENDER, w=14))
lav_hand(p, W - 64, H - 98, 13)
p.sfx("FWUMP", 160, 70, size=46, rotate=-6)

# 4  pink copy's mine (Margo left, Pip right)
p = P[3]; stage(p, window_at=(300, 40))
p.add(props.tube_station(), x=40, y=FY - 120)
p.add(props.form_tower(12, lean=0.3), x=96, y=FY + 2, scale=0.85)
p.add(props.tower_band("SECONDS", F), x=96, y=FY + 2 - 36 * 0.85, scale=0.85)
mx, mk = 190, 0.95
p.add(margo.draw("cup", "soft", "right", look="side", pearl=True), x=mx, y=FY + 30, scale=mk)
hx, hy = mx + 34 * mk, FY + 30 - 122 * mk
p.add(props.form9_sheet(font=F), x=hx + 28, y=hy + 40, scale=1.0, rotate=6)
p.add(circle(hx, hy, 8, fill=SKIN_MARGO, w=3.5))
px, pk = 350, 1.15
py = FY + 10
p.add(pip.draw("hold", "proud", "left", look="side"), x=px, y=py, scale=pk)
p.add(props.form9_sheet(props.CARBON_PINK, w=64, h=58, font=F), x=px - 2, y=py + 10, scale=0.85)
lav_hand(p, px + 24 * pk, py - 30 * pk)
lav_hand(p, px - 28 * pk, py - 30 * pk)
p.balloon("Is it in triplicate?", 14, 14, tail=(mx + 4, FY - 210), max_width=150)
p.balloon("Obviously. Pink copy's mine.", W - 196, 16, tail=(px - 8, py - 166 * pk), max_width=170)

s.save(pathlib.Path(__file__).parent / "comic.svg")
