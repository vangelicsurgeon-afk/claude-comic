# 0019 – Golden Hour
Logline: Pip goes up to the 5th floor alone and gets Fen's tour of a bright, empty Medium Miracles, whose one flagship initiative, a rainbow, turns out to need Fen to stay stressed.
Beat: Season 2 beat 7 (Pip goes upstairs alone; the 5th floor is brighter and emptier, and its window shows late afternoon). Plain funny and outward (0018 note): no Margo, no ache-and-paperwork ending. Fen is the guide. Callbacks: the 0017 doorstop is still there (now Fen has tagged it); Form 12 / nobody knocks (0016); Fen's drizzle as a mood gauge.
Layout: 4 panels, 2x2

## Panel 1
Staging: The stairwell landing. The 5th-floor door is ajar, propped by the same rust doorstop from 0017, which now has a little paper tag tied to it: "DO NOT MOVE. -F." Warm light in the gap. Pip floats on the landing in front of the gap, peeking in, flame medium-tall, curious.
Dialogue:
- PIP: It's open. So this isn't knocking.
Caption/SFX: caption "Fifth floor."

## Panel 2
Staging: Wide reveal of the 5th floor. Much brighter than downstairs: warm cream walls, a pale floor, a huge window on the right with a late-afternoon sky and a low gold sun. Three identical empty desks in a row, each with a tidy chair and nothing on it. Fen floats toward Pip holding a clipboard (`hold`), proud. Pip small in the left foreground, looking around, flame tall.
Dialogue:
- PIP: Where is everyone?
- FEN: Offsite. Strategically.

## Panel 3
Staging: Fen beside a flip chart on an easel. The chart reads, in big printed letters: "INITIATIVES" then "1. RAINBOW (IN PROGRESS)". Fen does the tie tell, flustered, drizzle 2. Pip looks up at the chart.
Dialogue:
- PIP: How long has it been in progress?
- FEN: Define "long."

## Panel 4
Staging: By the big window. The low sun shines in on Fen, who is still drizzling a little; a small, clear rainbow arcs over Fen through the drizzle. Pip points up at it, flame tall. Fen looks up at it, delighted, the drizzle thinning, the rainbow starting to fade (paler).
Dialogue:
- PIP: Fen. Look up!
- FEN: Oh no. I'm cheering up.

## New art needed
- props.fifth_floor_bg(w, h, ...): cream wall, pale floor, big late-afternoon window with low sun.
- props.rainbow(r, fade): a small arc of bands.
- props.flip_chart(lines, font): easel with printed lines.
- props.door_5(ajar=True, tag=...): a paper tag on the doorstop.
- props.office_desk_empty / reuse props.desk with a chair.

## Script review notes
APPROVE (1 round). Taken: rainbow big with clearly separate bands, fade shown as the same arc paler (not smaller); Fen's drizzle heaviest in p3, sunlight patch on the floor in p3 so the light source is set up; Fen waves in p2 instead of carrying a clipboard (one prop per panel); the doorstop tag is silent flavour. Not taken: replacing "Oh no. I'm cheering up." with a corporate reframe. Fen naming their own mood is a deliberate first: it's the one time the drizzle-gauge is said aloud, and it's the joke. Art: Fen's p3 tie pose is used; p4 Fen smiles (`polite`) with drizzle 2 so the "still raining, but cheering up" beat reads.
