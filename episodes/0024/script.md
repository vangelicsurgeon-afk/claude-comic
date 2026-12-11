# 0024 – 12-C
Logline: Season 2 finale. Margo climbs one flight alone, takes out the doorstop so the door shuts, and knocks; the door opens onto light, and Pip, at the bottom of the stairs, names the form.
Beat: Season 2 beat 12 (Margo climbs one flight; we see the door open, not what's behind it). Pays off: "Please come up. -H." (0015) and "further" (0016), Form 12 and "Nobody knocks." (0016), Pip's loophole "It's open. So this isn't knocking." (0019), Fen's doorstop (0017/0019). Margo has spent forty years not going; in the end she refuses the loophole and does it properly: she knocks. Nearly silent. No pink, no paperwork in her hands (empty-handed for once), no Margo dry closer. Pip gets the last word, whispered.
Layout: finale layout, 1000 x 860: three narrow panels on top (~309 x 402) and one wide panel along the bottom (960 x 402). A one-off for the finale; 2x2 stays the default.

## Panel 1 (narrow)
Staging: Stairwell, 4th-floor landing at the BOTTOM of the flight up to 5 (big teal "4" painted on the wall, left). Margo is on the second step, going up, hand on the rail, back half to us, head turned to look down at Pip: `neutral`, hands empty. Pip floats at the bottom on the landing, looking up at her, `happy` but small flame (unsure).
Dialogue:
- PIP: Want me to come?
- MARGO: Not this time.

## Panel 2 (narrow)
Staging: The 5th-floor landing. The door is swinging shut; Margo stands beside it holding the rust rubber doorstop (Fen's cream tag dangling from it) in one hand at chest height, looking at the door, `deadpan`. The painted 5 on the wall.
Dialogue: (none)
Caption/SFX: SFX "click" by the door.

## Panel 3 (narrow)
Staging: Close-up, Margo in profile facing the closed door (door fills the right side, push bar and wired glass visible). Her fist is raised against it. Face: not deadpan; eyes open, brows level, mouth a plain line (`neutral`, look side). The doorstop sits on the floor at her feet, tag visible.
Dialogue: (none)
Caption/SFX: SFX "knock" "knock" (two, stepped) at her knuckles.

## Panel 4 (wide)
Staging: The whole flight in one wide shot, side-on: Pip tiny at the foot of the stairs on the left (4th-floor landing), the flight rising to the right, Margo on the 5th-floor landing at the top right. The 5th-floor door has swung open inward; the doorway is filled with flat warm light (#ffe7b0), and a long warm wedge of light falls out across the landing, over Margo and down the stairs to Pip. We see nothing behind the door but light. Margo seen from behind/side, looking in. Pip looking up, flame tall.
Dialogue:
- PIP (small, whispered): ...12-C.
Caption/SFX: none

Hover: 12-C: being let in. Nobody has filed a 12-D yet.

## New art needed
- props.door_5(open_=True): door swung wide inward (foreshortened slab at the left jamb), the doorway full of flat light, no doorstop. Plus a light-spill polygon helper (`light_spill`) for the floor and stairs.
- props.doorstop(tag=True): the loose rust wedge with Fen's tag on a string, for holding or lying on the floor.
- A fist for Margo's knock (compose-level: skin circle with knuckle lines on the `offer` hand).
- stairwell_bg with smaller run/rise for the wide shot (existing params) and a bottom landing to the left (draw a flat floor rect under the last step).

## Script review notes
APPROVE (1 round). Taken: p1 restaged as a tall shot of the whole flight so the top landing shows the door propped ajar on the doorstop with a sliver of light (so p2's removal reads); p2 door drawn fully closed (the "click" carries the timing); p1 Pip `neutral` with an ordinary flame so p4's tall flame is a change; door glass stays dim until p4; Margo doesn't react to the whisper. Hover keeps the 12-D line (Season 3 hook) rather than the 12-E knocking-twice joke.
