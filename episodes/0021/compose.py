import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from comic import Strip
from art.characters import dad
from art import props
from art.palette import *

s = Strip(width=1000, height=860, cols=2, rows=2, margin=20, gutter=16, title="0021 Nothing Special")
P = s.panels
W, H = P[0].rect.w, P[0].rect.h
FY = H * 0.78
F = s.font_family

# 1  Minute 1: awake just before the alarm
p = P[0]
p.add(props.home_bg(W, H, FY, wall=props.BEDROOM_WALL))
p.add(props.dawn_window(150, 160), x=150, y=46)
bx = 190
p.add(props.bed(260), x=bx, y=FY + 20)
p.add(dad.draw("sit_stretch", "content"), x=bx - 92, y=FY + 20 - 74 + 82 * 0.85 + 14, scale=0.85)
p.add(props.bed(260, front=True), x=bx, y=FY + 20)
p.add(props.nightstand(), x=W - 70, y=FY + 20)
p.add(props.alarm_clock("6:59", F, size=30), x=W - 70, y=FY + 20 - 86, scale=1.0)
p.caption("Minute 1.", "top-left")

# 2  Minutes 212 and 213: green lights
p = P[1]
fk, nk = H * 0.60, H * 0.90
p.add(props.day_road_bg(W, H, fk, nk))
p.add(props.traffic_light("green", pole=120), x=250, y=fk - 22, scale=0.6)
driver = f'<g transform="translate(-2,30) scale(0.5)">{dad.draw("sit", "content")}</g>'
cx = 210
for i, dx in enumerate((70, 52, 34)):
    p.add(line(cx - 118 - (70 - dx), nk - 50 - i * 18, cx - 118 - (70 - dx) - 44, nk - 50 - i * 18, w=4))
p.add(props.car(driver), x=cx, y=nk - 16, scale=1.0)
p.add(props.traffic_light("green", pole=190), x=W - 70, y=H + 6, scale=1.0)
p.caption("Minutes 212 and 213.", "top-left")

# 3  Minute 881: the phone
p = P[2]
p.add(props.home_bg(W, H, FY))
p.add(props.floor_lamp(True), x=60, y=FY + 10)
p.add(props.window(True), x=96, y=56)
p.add(props.armchair(), x=228, y=FY + 14, scale=0.95)
tx = W - 96
p.add(props.side_table(), x=tx, y=FY + 14)
p.add(props.phone(True, buzz=True), x=tx, y=FY + 14 - 90, scale=1.1)
p.add(dad.draw("walk", "neutral"), x=116, y=FY + 40, scale=0.8)
p.sfx("bzz bzz", tx - 14, FY - 40, size=19, rotate=-6)
p.balloon("Hi, Dad. How was your day?", W - 236, 16, tail=(tx - 4, FY - 150), max_width=200)
p.caption("Minute 881.", "top-left")

# 4  Minute 882: nothing special
p = P[3]
p.add(props.home_bg(W, H, FY))
p.add(props.window(True), x=W - 150, y=150)
p.add(props.floor_lamp(True), x=40, y=FY + 30)
dx, dy = W * 0.42, FY + 30
p.add(dad.draw("phone", "content"), x=dx, y=dy, scale=1.0)
p.balloon("Oh, nothing special.", 20, 50, tail=(dx - 4, dy - 214), max_width=200)
p.balloon("Good, though.", W - 196, 108, tail=(dx + 54, dy - 190), max_width=150)
p.caption("Minute 882.", "top-left")

s.save(pathlib.Path(__file__).parent / "comic.svg")
