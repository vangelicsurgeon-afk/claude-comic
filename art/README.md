# Art kit

Import from the repo root: `sys.path.insert(0, ROOT)`; `from art.characters import margo, pip`;
`from art import props`; `from art.palette import *`.

## Characters (`art/characters/`)
`draw(pose, expression, facing="right")` returns an SVG fragment, origin at the feet.
- **margo.py** (~235 tall): `draw(pose, expression, facing, look="side", pearl=False)`. Poses `stand, point, shrug, hold (carries a folder), arms_up, touch (right hand at top button), offer (right arm out at chest height, e.g. handing over a stamp), write (both hands at desk height in front)`.
  `look`: side/front/up/down (pupils). `pearl=True` draws her mismatched pearly top button (use it from 0011 on)
  (for desk scenes, stand her behind `props.desk`).
  Expressions `neutral, deadpan, happy, worried, surprised, smug, annoyed`.
  Pose `cup`: right hand at chest height for a mug (see `margo_mug` in episodes/0014/compose.py).
- **pip.py** (~120 tall): `draw(pose, expression, facing, look="side")`, look = side/front/up/down. Poses `stand, point, wave, hold, arms_up, slump` (slump forces a sad face and squashes the body).
  Expressions `neutral, happy, worried, surprised, proud, sad, flustered`.
  Flame height reflects mood.
- **fen.py** (~140 tall incl. float, cloud ~140 wide): `draw(pose, expression, facing, look="side", drizzle=None)`. Grey raincloud in a teal tie, floats ~10 above a soft floor shadow (origin on the floor beneath). Poses `stand, point, wave, hold (clipboard gripped in both hands, right of the tie), tie (right hand at the knot: Fen's tell), arms_up`. Expressions `neutral, polite, proud, worried, surprised, sad, flustered`. `drizzle` None = from expression (worried/surprised 1, sad/flustered 2) or force 0-3. At scale ~0.8 Fen's cloud top is about Pip's flame height.

## Props (`art/props.py`)
`old_file()` (tied bundle of lavender folders), `request_slip()` (child's wobbly slip), `review_form(handwritten, name, font)` (380x250 PROBATIONARY REVIEW form, top-left origin, blue handwritten line; scale ~1.1 for an insert, ~0.2 when held), `scribble(dry)` (grey scratch marks when dry=True, a blue ink line otherwise; ~70 wide), `pen()` (rust pen in a hand, origin at the nib), `big_form(extra, font)` (260x150 form, top-left origin; `extra` adds a ticked hand-drawn box with that label; skew/scale it to lie on a desk, see episodes/0011/compose.py). `sky_bg(w,h)` (morning sky, sun, skyline), `roof_bg(w,h)` (rooftop + parapet over sky), `water_tank()`, `roof_door()` (door with ROOF sign). Also: `desk(w)` (narrow widths like 120-190 work for Pip's small desk), `folder(color)`, `mug(steam)`, `tube_station()`, `clipboard()`, `stamp()`,
`paper_stack(n)`, `note(big)`, `earring()`, `note(big)`, `tin()`, `form(color)`, `window(night)`, `street_bg(w,h)` (rainy night street), `bus()` (mustard bus, side view), `runner()` (commuter with umbrella), `office_bg(w, h, floor_y, window_at, night)`.
Origins are documented in the module docstring.

`supply_closet(open_)` (doorway 150x250 with impossibly deep shelves, SUPPLIES sign, door swung out on the right; origin bottom-centre), `ream(banded)` (~80x44 ream of forms with a paper band), `closure_form(font, ticked)` (380x260 close-up of FORM 1 · CASE CLOSURE with STAMPED / EXCEEDS SMALL (REFER UP) / FOUND BY REQUESTER and "Approved: H."; top-left origin), `folded_sheet()` (~34x24 folded form with teal header; draw before Margo to tuck behind her bun, see episodes/0014/compose.py).

## Palette (`art/palette.py`)
Colour constants and small helpers `line, path, circle, ellipse, rect, flip_group`.

## Model sheets
`python3 art/make_model_sheets.py` then `python3 tools/render.py art/model-sheets/<name>.svg`.

## Layout variants
Custom panel rects: `Strip(width, height, panels=[Rect(x, y, w, h), ...])`; see episodes/0011/compose.py for 2+2+1 wide.

## Episode helpers worth reusing
episodes/0013/compose.py has `held_stamp` (a stamp gripped by Margo's hand), `pen_on_paper` (a pen on its nib for two-shots) and `paper` (a sheet lying flat on a desk, skewed).

`note_card(lines, font, handled=False, size=17, crease=False)` (legible ~170-wide Hollis note, top-left origin; `handled=True` adds a rotated rust HANDLED stamp impression; skew it to lie on a desk, see `flat_card` in episodes/0015/compose.py).

## Stairwell (ep 0016)
`stairwell_bg(w, h, x_top, y_top, run=56, rise=26)`: full-panel stairwell with pale putty wall, green dado band, and a concrete flight descending to the LEFT from a landing edge at (x_top, y_top), plus a handrail. `stair_step(k, x_top, y_top)` returns (x, y) for feet on step k (k=0 is the landing). `door_5(number, font, ajar=False)`: grey-green fire door ~116x198 with a big teal painted number to its left (origin bottom-centre of the door). `puddle(drops)`: ~90-wide grey rain puddle with up to 3 drops (origin centre; reuse for Fen's drizzle). `form_fan(labels, font, hand, spread)`: forms fanned like cards with left-aligned header numbers and a Margo hand at the grip (origin grip). For a close-up, use Margo at scale 1.6 with pose `offer` and put the fan at her hand (see episodes/0016/compose.py). Constants: STAIR_WALL, STAIR_DADO, CONCRETE, RAIN.

`door_5(ajar=True)` (ep 0017): the door swung open on its left hinge, warm late-afternoon light in the gap and a big rust rubber doorstop wedge at the bottom right. Keep Fen or anyone else left of the gap so the wedge reads.

## Ep 0018
`desk(w, drawer_open=False, in_drawer="")`: `drawer_open=True` pulls the drawer out toward the viewer (dark interior, lower/wider front); `in_drawer` is a fragment drawn inside it (origin at the interior bottom-centre, hidden below by the front; e.g. `folder(LAVENDER)`). `refused_tag(font)`: small rust REFUSED tag on a string (origin at the string top; tie to a folder corner at `translate(18,-30)` of `folder()`). `open_folder(color, slip=True)`: ~130x90 folder held open to the reader with a clipped wobbly slip, origin bottom-centre (spine); scale ~1.4 for a close-up, keep it beside Pip, not over the face (see episodes/0018/compose.py).

## Ep 0019 (5th floor)
`fifth_floor_bg(w, h, floor_y, window_at=None, window_size=(220,250), sun=True, beam=False)`: cream wall, gold trim, pale floor, optional big afternoon window (top-left at window_at) and a pale sunlight patch on the floor (`beam=True`). `afternoon_window(w, h, sun)`: late-afternoon sky bands, low gold sun, warm skyline (origin top-left). `chair_back()`: chair back to tuck behind a desk (origin bottom-centre; place at the desk top, draw before the desk; see `empty_desk` in episodes/0019/compose.py). `rainbow(r, band, fade)`: six-band arc, origin at the base centre; `fade=True` draws it pale. `flip_chart(lines, font, size)`: easel with a pad, lines = [(text, bold)], origin floor-centre, ~300 tall; keep size <= 21 for 13-character lines. `door_5(ajar=True, tag=True)`: Fen's paper tag on the doorstop. Constants FIFTH_WALL, FIFTH_TRIM, FIFTH_FLOOR, AFTERNOON, SUNLIGHT.

## Ep 0020
Margo pose `show`: right hand raised beside the head to hold up a sheet (put `props.minute_form` at hand + (16, 8*k), then a SKIN_MARGO hand circle on top; see episodes/0020/compose.py p2). `form_tower(n, lean, seed)`: tall, slightly wonky stack of forms ~64 wide, 6 px per sheet, origin bottom-centre (30 sheets is taller than seated Margo at 0.8). `minute_form(n, font, size)`: ~84x104 held form with a teal "MINUTE n" header band, origin bottom-centre. episodes/0020/compose.py `held_stamp(..., hand=LAVENDER)` works for Pip too. To hide Margo's legs behind a desk at scale 1.0, put her origin at desk top + 66.

## Ep 0021 (outside: the dad's day)
- **dad.py** (~205 tall, side-on, faces right): `draw(pose, expression, facing)`. Poses `stand, walk, stretch, phone (phone at the ear), sit, sit_stretch (in bed: legs straight out, arms up)`. Expressions `neutral, content (eyes closed, smile), happy, sleepy`. The Case 4790 dad: no close-ups. Model sheet art/model-sheets/dad.png.
- Props: `home_bg(w, h, floor_y, wall)` (warm home wall, skirting, wooden floor; `wall=props.BEDROOM_WALL` for peach), `dawn_window(w, h)` (window onto sky_bg dawn, top-left origin), `bed(w, front)` (headboard left, mattress top at -74; draw `front=False`, then the sleeper at `y = floor - 74 + 82*k + 14`, then `front=True` blanket), `nightstand()` (top at -86), `alarm_clock(text, font, size)` (green digits), `day_road_bg(w, h, far_kerb, near_kerb)` (overcast side-on road), `traffic_light(on, pole)` (origin pole base), `car(driver, color)` (blue hatchback facing right; driver = `<g transform="translate(-2,30) scale(0.5)">dad.draw("sit")</g>`), `armchair(color)`, `floor_lamp(on)` (glow; draw before windows), `side_table()` (top at -90), `phone(lit, buzz)` (origin bottom-centre). Constants GO_GREEN, HOME_WALL, HOME_FLOOR, BEDROOM_WALL, ROAD, DAY_SKY.

## Ep 0022
`carbon_sheet(color, w=70, h=90)`: one small held copy of a form (teal header, grey lines), origin bottom-centre; colors white / CARBON_YELLOW / CARBON_PINK. `carbon_fan(spread, w, h, pink=True)`: white/yellow/pink copies fanned (pink=False after the pink is torn off), origin bottom-centre of the white sheet. `retraction_form(font, signature, ink)`: ~400x280 close-up of FORM 31 · RETRACTION OF REFUSAL with yellow/pink copies peeking beneath, EXCEEDS SMALL struck in rust, blue signature (top-left origin). For a pen mid-signature, rotate `props.pen()` ~80 degrees so the hand sits below-right of the nib (episodes/0022/compose.py p3). Grip a held sheet at its edge, not its middle (a hand circle mid-sheet reads as a hole).

## Ep 0023
Margo pose `carry`: both hands in front at chest height, (10,-104) and (74,-104), to carry `props.form_tower` centred at x~42 with its base at y~-96; draw SKIN_MARGO hand circles on top (see `margo_carry` in episodes/0023/compose.py). Margo expression `soft` (closed-mouth small smile). `tower_band(label, font, w, size)`: kraft band with a printed label to wrap round a form_tower (origin centre). `form9_sheet(color, w, h, font)`: held Form 9 copy with a mustard header and a big "9" (origin bottom-centre; white / CARBON_YELLOW / CARBON_PINK). `recess_form(font, employee, duration, approved, stamped)`: 380x260 close-up of FORM 9 · REQUEST FOR RECESS with blue handwriting and a rust APPROVED stamp (top-left origin). Sheets sliding into the tube: clip them at the mouth's centre line with an inline `<defs><clipPath>` (episodes/0023/compose.py p2).

## Ep 0024
`door_5(open_=True)`: door swung wide inward on the left hinge, doorway filled with flat DOOR_LIGHT (#ffe7b0), no doorstop; `number=""` hides the painted number. `doorstop(tag=True)`: loose rust wedge with Fen's tag (origin bottom-centre, ~70x28; hold it flat at Margo's `cup` hand). `held_doorstop(tag)`: wedge held point-down (reads like an umbrella; prefer `doorstop` at the hand). `light_spill(points, opacity)`: flat warm light polygon in panel coords, draw after the background and before characters. Margo pose `knock`: right fist forward at (78,-164); draw a bigger knuckled fist on top (episodes/0024/compose.py p3). Bottom landing at the foot of a flight: cover the lower steps with a concrete rect (`bottom_landing` in episodes/0024/compose.py). Custom 3-over-1 layout is in the same file.
