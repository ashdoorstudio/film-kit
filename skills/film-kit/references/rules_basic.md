# Basic rules (free edition)

Rules ASHDOOR STUDIO confirmed on real generations. Apply all of them when writing shot plans and prompts. Put the quoted lines into the prompt as they are.

**No people in the shot?** Skip the Hands part and sections 4, 11 and 12, write "zero people" in the prop table, and drop the words about faces, eyes, heads, shoulders and skin from the other lines (focus on the main object instead). Naming a person can make the model draw one.

## 1. Five blocks per prompt

Write every video prompt in this order.
1. **REFERENCES** - one line per attached image: its role, what to take from it and what to ignore.
2. **SUBJECT + LOCATION** - who is in it, the fixed layout of the place, each person's side of the screen.
3. **TIMELINE** - seconds, action, gaze, END STATE and HOLDS for each shot.
4. **CAMERA + AUDIO** - movement, lens, light, voices, natural sound. Never music (that comes in the edit) - see section 11.
5. **STYLE + LOCK** - style line and lock lines.

## 2. Reference roles

- People get two photos each, a face close-up and a full-body photo: `@image1 defines only her face. @image2 defines only her body proportions, hairstyle and outfit; ignore the face in it. Do not copy poses from the photos.` With one photo alone, either the face or the body tends to drift.
- The image wins over the text: `If the text and @image1 disagree about her appearance, @image1 wins.`
- A location plate is a set, not a fixed frame: `@image3 is the set — use it for geometry, materials and light only. It is not a frame to reproduce; the camera and the people move freely inside this space.`

## 3. Prop table

List every person and object allowed in the video, then close the list. Nothing outside it should appear.
`PROP TABLE — this video only: exactly two people (A, B); one paper coffee cup in A's right hand; a wooden table. Nothing else appears.`
List only what is visible. If you name something that should stay off screen, the model will draw it.

**A prop that matters to the story needs its own photo**, not only words: a phone, a letter, a weapon, a bag. The photo beats the text, so if the person in the photo has empty hands, they often stay empty in the video whatever the text says. `@image4 defines only the bag: shape, color and material. It is in A's right hand in every shot.`

### Hands - only when hands are clearly visible

For close or medium shots where someone holds or does something. In wide shots leave this out. This is a preventive rule - hands rarely went wrong in our own generations - so one or two lines are enough.
- One object per hand, and say which hand: `the cup stays in A's right hand; A's left hand is empty and relaxed at her side.` Two similar objects in the same hands tend to merge into one.
- One simple action per shot, with a target: `her right hand sets the cup down on the table`, not "she moves her hands".
- For a close-up of hands: `Each hand has five fingers, natural joints and a relaxed grip.`
- If an object passes from one person to another, finish the handover inside one shot, then cut.

## 4. Gaze lock - nobody looks into the lens

People in AI video tend to stare into the lens when they talk or pause. Put this in every video.
- `The camera is invisible to everyone in the scene. Nobody looks into the lens, talks to the audience or breaks the fourth wall — while speaking, listening, reacting, pausing or in the final wide shot.`
- Give every person something to look at in every shot: `Gaze: A → B's hands. B → the window.`
- Name the listener for every line: `A, facing B, says to her: "..."`
- For looks off screen, aim 35-45° away from the lens (15° still reads as looking into it).

## 5. Axis lock - left and right never flip

- Fix each person's side at the top of the scene: `A stays on the left side of the frame facing right; B stays on the right side facing left, in every shot.`
- Repeat left and right in every shot.
- Give movement in screen terms: `runs from screen left to screen right`, and keep the same direction in the next shot.
- In one location, write the room layout with directions: `Looking from the door, the window is on the left wall. The room is never mirrored.`
- **If there is a photo of the place, open it before writing the layout.** Check which side the windows, doors and furniture are on and write exactly that. Guessing gives you a mirrored room.

## 6. Composition - keep people off center

AI puts people dead center, at eye level, facing front. That is the biggest reason a frame looks like AI.
- Write where the person is in every shot: `on the left third line`, `looking screen-right into open space on the right`.
- Choose a camera height: waist, knee, or over the shoulder. Three-quarter or side instead of front.
- Line to include: `Off-center composition — the subject sits on a third line, never dead center; open space in the direction of the gaze; camera height and angle are deliberate (waist / knee / over-shoulder), never a neutral eye-level frontal frame; edges of heads and shoulders may be cut by the frame or by soft foreground.`

## 7. Camera - like a person is holding it

- Line for every video: `Documentary-style handheld camera operated by a person — subtle 1–2 cm breathing sway, reframes half a beat late and settles, never gimbal-smooth. Shallow depth of field: focus on the nearest eye, everything else falls soft; focus lags a beat behind movement and racks naturally when attention shifts; out-of-focus foreground elements at the frame edge. Natural motion blur on fast movement.`
- Lens: 50-85mm for faces and upper bodies, 24-35mm for wide and full-body shots. A wide lens close to a face makes the head look too big.
- Small moves come out as a static shot. If the camera moves, make it large and give numbers: `dolly in 1.5 m over 3 s`, `90° arc to her profile`.

## 8. Light and color - like real footage

- The face is the brightest part of the frame; the dark stays in the background.
- Warm color only on skin and at real light sources in frame (window, lamp, street light). Background and shadows stay neutral grey.
- Keep one real light source in the frame: `a practical lamp in frame`.
- Do not ask for "true black" shadows (the face goes dark too).
- Style line: `Photorealistic live-action, natural skin texture with visible pores, restrained film grain, natural and practical light sources only.`
- Do not ask for readable lettering on signs, packaging or screens. AI misspells it and it gives the shot away: `Signs, packaging and screens show only soft, unreadable shapes.` Add needed text in the edit. If the user wants lettering, warn them first that it may come out wrong.

## 9. End state and holds for every shot

- `END STATE:` what the frame looks like when the shot ends. It must differ from shot to shot.
- `HOLDS:` one or two things that must not change during the shot, e.g. `HOLDS: camera height unchanged; she never stands up.`
- **Carry changes into the next part.** Photos fix people and places, but nothing fixes what happened during the video: a broken window, a wet coat, a cup moved to another table. It goes back to normal in the next part unless you write it. Start every following part with: `STATE at the start: the window on the left wall is broken, glass on the floor below it; A's coat is wet; the cup is on the counter.`
- The shot seconds add up to the batch length. Check every time: `2+3+4+3+3 = 15s`.

## 10. Sheets and plates

Make two photos per character.
- Face photo (one face per image, with glasses on if the character wears them): `Photorealistic close-up portrait of [character], facing the camera, both eyes visible, soft even light, neutral mid-grey background, natural unretouched skin with visible pores, documentary portrait realism, not a render.`
- Full-body photo, head included: `Full-body reference of [character] in [outfit], front and back views at the same size, the whole figure from the top of the head to the shoes with space above the head, camera at waist height, natural adult head-to-body proportions, neutral mid-grey background, even light.` Do not crop it at the neck: with no head in the photo the model guesses the head size, and it comes out too big for the body.
- Location plate: `Photorealistic empty [location], three-quarter angle showing two walls, eye level, [light source] as the only light, no people.`
- What is not on the sheet is not in the video (name tags, badges, accessories): `Nothing that is not on the character sheet appears on her — no name tag, badge or extra jewelry.`

## 11. Dialogue and sound

- No more than 3-4 lines per 30 seconds. One line is about 2 seconds.
- One speaking mouth per shot. For the listener: `her mouth stays closed throughout`.
- **Say why and how for every line**, not only who says it: what the person feels at that moment, then the voice - pitch, volume, speed, how the line ends. `A, startled by the door, says to B at the very moment she flinches, high and quick: "..."` Without this, lines come out flat, and a surprised line can arrive a second late.
- If the site takes a reference voice, attach the same voice file for that character in every part. Otherwise the voice changes from part to part. If it does not, tell the user before generating.
- Write dialogue in the language it is spoken in, in normal spelling. For Korean, if a word comes out wrong, respell only that word the way it sounds and try again (`쫄았네 → 쪼랐네`); names and everyday nouns stay in normal spelling. Neither way is a guarantee, so listen to every line.
- Quotation marks are only for words that are spoken.
- End trailing lines with `...`, not a long dash.
- Sound line for every video: `Location sound and voices only. No background music, no score, no song, no instruments, from the first frame to the last.` Even one music word ("a radio plays a song") can bring music in, and separate parts will not match when you join them. Some models add music anyway, so listen before you accept a clip.

## 12. Emotion through the body

Write visible changes, not the name of the feeling.
- Tension → breath gets short, fingers tremble
- Holding back tears → lips pressed tight, eyes get wet first, the mouth gives way later
- **Write only the feeling the user asked for.** Do not add tears, wet eyes, a red nose or an audible gasp on your own: the model exaggerates them, and a warm scene turns into a sad one. For surprise use wide eyes and a body that stops; for cold use visible breath and raised shoulders.
- A face that changes all at once looks like AI. Go eyes → head a second later → mouth.

## 13. Checklist after generation

Go through the result together.
1. Does anyone look straight into the lens at any moment?
2. Did left/right or the direction of movement flip from the previous shot? (If so, mirroring it in the edit can save it, as long as there is no lettering, scar or other one-sided detail.)
   - Compare the room or place with its photo as well: which side the windows, doors and furniture are on, and which way the view outside runs.
3. Did people appear or disappear? Is there an object that is not on the list?
4. Do the face and clothes match the sheets? In close shots, are the hands natural and is each object still in the same hand?
5. Is the main character standing dead center? (Scaling up 10-15% in the edit can move them to a third line.)
6. Are the shadows hazy, or is the whole frame tinted one color?
7. Is there misspelled lettering on signs or packaging?
8. Does the head look too big for the body in full-body shots?
9. Is there music, a wrong word, or a line that sounds flat? Did tears or a gasp appear that nobody asked for?
10. Is everything that broke, moved or got wet in the last part still that way?
