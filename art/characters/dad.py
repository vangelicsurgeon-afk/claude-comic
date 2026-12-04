"""The Case 4790 dad (unnamed). An ordinary man in a sage jumper, side-on. Origin at the feet. ~205 tall.

He never knows the Department exists. Never draw him in close-up (keep him <= scale 1.3, profile).

draw(pose, expression, facing) -> SVG fragment string.
poses: stand, walk, stretch (both arms up), phone (near hand holds a phone at the ear), sit (thighs forward; for car/bed),
       sit_stretch (sit legs + stretch arms: sitting up in bed; hide the legs behind props.bed(front=True))
expressions: neutral, content (eyes closed, easy smile), happy, sleepy (half-closed eye, flat smile)
"""
from ..palette import *

JUMPER = "#8fae86"
JUMPER_DARK = "#6f8f68"
TROUSERS = "#4f5878"
SKIN = "#e0b08a"
HAIR = "#7a6a5e"

SHOULDER = (4, -140)
POSES = {  # (far hand, near hand), (far foot, near foot)
    "stand":   ((-6, -78), (14, -80), (-8, 0), (12, 0)),
    "walk":    ((-24, -86), (34, -88), (-26, 0), (30, 0)),
    "stretch": ((-36, -212), (52, -214), (-8, 0), (12, 0)),
    "phone":   ((-6, -78), (-8, -172), (-8, 0), (12, 0)),
    "sit":     ((30, -104), (40, -100), (60, -78), (64, -78)),
    "sit_stretch": ((-36, -212), (52, -214), (110, -82), (116, -82)),  # sitting up in bed, big stretch
}
PHONE_COL = "#3a3f52"


def _limb(a, b, col, w=14, bend=0):
    (x1, y1), (x2, y2) = a, b
    d = f"M{x1},{y1} Q{(x1 + x2) / 2 + bend:.1f},{(y1 + y2) / 2:.1f} {x2},{y2}"
    return path(d, stroke=INK, w=w + 7) + path(d, stroke=col, w=w)


def _leg(foot, col, sit):
    hip = (4, -82)
    if sit and foot[1] < -40:  # legs straight out (in bed, under a blanket)
        return _limb(hip, (foot[0], -82), col, w=18) + ellipse(foot[0] + 4, -84, 7, 10, fill=INK, w=3)
    if sit:  # thigh forward, shin down
        knee = (foot[0], -82)
        out = _limb(hip, knee, col, w=18)
        out += _limb(knee, (foot[0] + 4, 0), col, w=16) + ellipse(foot[0] + 14, -4, 15, 6, fill=INK, w=3)
        return out
    return _limb(hip, foot, col, w=17) + ellipse(foot[0] + 8, -4, 15, 6, fill=INK, w=3)


def _face(expression):
    cx, cy = 8, -178
    out = ""
    ex, ey = cx + 10, cy - 4
    if expression in ("content",):
        out += path(f"M{ex - 6},{ey} Q{ex},{ey - 6} {ex + 6},{ey}", w=3)
        out += path(f"M{cx + 6},{cy + 14} Q{cx + 14},{cy + 20} {cx + 21},{cy + 12}", w=3)
    elif expression == "sleepy":
        out += line(ex - 6, ey, ex + 6, ey, w=3)
        out += path(f"M{cx + 8},{cy + 15} Q{cx + 14},{cy + 18} {cx + 20},{cy + 14}", w=3)
    elif expression == "happy":
        out += circle(ex, ey, 3.6, fill=INK, w=0)
        out += line(ex - 6, ey - 12, ex + 6, ey - 14, w=3)
        out += path(f"M{cx + 5},{cy + 12} Q{cx + 14},{cy + 22} {cx + 22},{cy + 10}", w=3)
    else:
        out += circle(ex, ey, 3.6, fill=INK, w=0)
        out += line(ex - 6, ey - 11, ex + 6, ey - 11, w=3)
        out += line(cx + 9, cy + 15, cx + 19, cy + 15, w=3)
    out += circle(cx + 2, cy + 6, 4.5, fill="#eaa48a", w=0)  # cheek
    return out


def _head(expression):
    cx, cy = 8, -178
    out = ellipse(cx, cy, 25, 28, fill=SKIN)
    out += path(f"M{cx + 23},{cy - 6} Q{cx + 34},{cy + 2} {cx + 24},{cy + 8}", fill=SKIN, w=3.5)  # nose
    out += path(f"M{cx - 25},{cy - 2} Q{cx - 30},{cy - 30} {cx - 4},{cy - 30} Q{cx + 20},{cy - 32} {cx + 24},{cy - 14} "
                f"Q{cx + 8},{cy - 20} {cx - 8},{cy - 16} Q{cx - 14},{cy - 6} {cx - 25},{cy - 2} Z", fill=HAIR, w=3.5)
    out += ellipse(cx - 15, cy + 2, 4.5, 6.5, fill=SKIN, w=3)  # ear
    return out + _face(expression)


def draw(pose="stand", expression="neutral", facing="right"):
    far_h, near_h, far_f, near_f = POSES[pose]
    sit = pose.startswith("sit")
    parts = [_leg(far_f, "#3f4766", sit)]
    parts.append(_limb(SHOULDER, far_h, JUMPER_DARK, w=13, bend=-8) + circle(*far_h, 7.5, fill=SKIN, w=3))
    parts.append(_leg(near_f, TROUSERS, sit))
    torso = "M-22,-76 Q-32,-126 -14,-150 Q6,-160 24,-148 Q36,-120 30,-76 Q4,-70 -22,-76 Z"
    parts.append(path(torso, fill=JUMPER))
    parts.append(path("M-20,-84 Q4,-78 28,-84", stroke=JUMPER_DARK, w=3))  # jumper hem
    parts.append(rect(-2, -160, 16, 12, fill=SKIN, sw=3))  # neck
    near = _limb(SHOULDER, near_h, JUMPER, w=13, bend=8)
    if pose == "phone":  # a phone pressed to the ear, hand over it
        near += f'<g transform="translate({near_h[0] + 2},{near_h[1] - 6}) rotate(12)">' + rect(-7, -15, 14, 30, fill=PHONE_COL, sw=3, r=3) + "</g>"
    near += circle(*near_h, 7.5, fill=SKIN, w=3)
    if pose.endswith("stretch"):  # arms go up behind the head
        parts.append(near + _head(expression))
    else:
        parts.append(_head(expression) + near)
    return flip_group("".join(parts), facing)
