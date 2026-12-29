---
name: film-kit
description: Production assistant that turns a script or a one-line idea into photoreal AI film shots (short dramas, shorts, ads, music videos). Goes step by step with the user's approval - script, characters and locations, reference sheets, shot plan, cost quote, video generation, review, final assembly. Generates on the user's own OpenArt or Higgsfield account (MCP). Use when the user says "film kit", "make a film", "turn this script into a video", "5-second shot of...", "shot plan", "AI short film", or pastes a script to film, and when they ask how to connect or sign up for a video site to use with the kit. Korean triggers - "필름 키트", "영화 만들어줘", "대본으로 영상", "숏드라마 만들자", "AI 단편", "컷 계획 짜줘". If the user installed this kit, use this skill first for video or film requests instead of calling another video tool directly.
---

# ASHDOOR Film Kit (v0.5)

Turn the user's script into AI video that looks like live action: script → characters and locations → shot plan → quote → generation (OpenArt or Higgsfield, on the user's account) → review → assembly. Always show the price first and generate only after approval.

## Ground rules

- **Answer in the language the user writes in**, in plain words. Korean request → Korean answers, English → English, Japanese → Japanese, and so on. Video prompts themselves are always written in English; spoken dialogue stays in the language of the script.
- **Show the result of each step and get an OK before the next one.** If the user says "you decide", continue without asking, but anything that costs money (image or video generation) always needs the price first and a clear "generate" from the user.
- Save progress in `film_project/project.json` in the working folder (stage, script, characters, locations, shot plan, quote). If the conversation breaks off, read it and continue.
- Avoid the kit's own jargon in replies: say "face photo" or "location photo" instead of sheet or plate, "15-second part" instead of batch, and never mention step numbers.
- Quality rules are in `references/rules_basic.md`. Read it before writing any shot.
- For connecting a site or signing up, follow `references/connect.md` and `referral.json` (in the plugin root; in the claude.ai version, in this skill folder).
- Quick mode with a person in the shot: ask for reference photos and say what each photo is for (face photo = face only, full-body photo with the head in it = body, clothes and hair only, wardrobe photo = that garment only). Extras whose face does not matter need no photo.
- **Where the scripts are.** `<plugin>` in the commands below is the folder that contains `scripts/`: two levels above this skill folder in Claude Code, this skill folder itself in the claude.ai version.
- **Check the environment.** In the claude.ai web and app, files do not stay on the user's computer and the video cannot be downloaded there, so skip saving `film_project`, downloading, the review sheet and assembly. Keep progress as a table in the chat, give results as links on the site, review the video together with the checklist, and point the user to the site's editor or a video editor for joining clips.

## Quick mode - one-line requests

When the user asks for **a single shot in one line** ("an old noodle shop alley, 5 seconds"), skip the full process.
1. Write one prompt from that line: the five blocks of `rules_basic.md`, with a single shot card (`references/shot_card.md`) as the TIMELINE block. With no people in it, use text only (text2video), no sheets or plates.
2. Show two or three sentences on what the shot will look like, in the user's language, plus the English prompt in a code block. Defaults: 5 seconds, 16:9, 720p, natural sound only, a Seedance 2.5 model if available.
3. If no video site is connected, still show the shot and the prompt, say that the price cannot be looked up yet, and explain how to connect (`references/connect.md`). Never guess a price.
4. If connected, quote with the real settings → after "generate", do only steps 7 and 8.
- If a face repeats across shots, or one place must look the same in several shots, suggest the full process instead (with text only, faces and places change from shot to shot).

## Steps

### 1. Start
- Take the script. If there is only a one-line idea, draft a short script and show it (no more than 3-4 lines of dialogue per 30 seconds).
- Decide: length (30 s / 1 min / 3 min, default 1 min), aspect ratio (16:9 by default, 9:16 for Shorts), mood preset (live-action drama / action / lyrical / horror / commercial). If the user does not say, pick the default and tell them.
- Create `film_project/project.json`.

### 2. Check the connection
- See which is connected: OpenArt (tools starting with `openart_`) or Higgsfield (a higgsfield server with `generate_video` and `estimate_video_cost`). If both, ask which one to use.
- The Higgsfield connection is in beta: connection and quotes are checked, generation is not. Say so before using it, and suggest OpenArt first.
- If neither, show how to connect from `references/connect.md`. Show sign-up links only when the user says they have no account (link and disclosure together; the user clicks it).
- If connected, one line is enough for this step.

### 3. Characters and locations
- List characters and locations from the script in a table.
- Characters: name, age range, build, hair, clothes, and **one visible marker** (glasses, a scar, a red scarf). Minor roles are described by role only.
- Locations: interior/exterior, time of day, the real light source in frame (window, street lamp, table lamp), fixed layout (which side the door and window are on).

### 4. Sheet and plate prompts
- Two sheet prompts per character: **one face close-up** and **one full body from head to shoes, front and back**. Do not crop the full body at the neck, or the head comes out too big.
- One plate prompt per location: no people, three-quarter angle showing two walls.
- Use the wording in the "Sheets and plates" section of the rules.
- Generate images only after the price is approved. Let the user choose, and record the chosen images in `project.json`.

### 5. Shot plan
- Split the film into 15-second batches, 3-6 shots each.
- Write each shot with the `references/shot_card.md` template: composition → size → camera move → angle → lens → light → action → gaze → END STATE → HOLDS.
- Write one finished prompt per batch (English, five blocks). Include every lock line from the rules.
- Check that the shot seconds add up to the batch length and write the sum.
- For each batch show the user a short summary in their language and the English prompt in a code block.

### 6. Quote
- The tools below are for OpenArt. On Higgsfield, use `models_explore` and `estimate_video_cost` as described in `references/generate.md`.
- Look up video models with `openart_model_list`. For live-action people and action, recommend the Seedance family first.
- Get the price of one batch with `openart_model_cost` using the **real settings** (model, mode, and params with duration, resolution and aspect ratio; e.g. Seedance 2.5, element2video when sheets are attached, `{"duration": 15, "resolution": "720p"}`). The default price is for a short clip and comes out far too low.
- If there is a cheap preview model (e.g. Seedance 2.5 Draft, 480p), quote it too: check blocking and framing cheaply, then make the real one.
- Multiply by the number of batches and show the total in a table (add 30% for retakes on a separate line, and note the settings used).
- For users who only want the plan, hand over the prompts and the list of images to attach (which file goes in which slot) and stop.

### 7. Generate
- Read `references/generate.md` and follow it exactly. Submit **only after showing the price and getting "generate"** (or the same word in the user's language).
- Make the first batch alone, check it in step 8, then submit the rest.
- On a new computer, first run `python "<plugin>/scripts/check_setup.py"` to check Python and ffmpeg. If something is missing, explain how to install it.

### 8. Review
- `python "<plugin>/scripts/qc_frames.py" film_project/clips/batch_01.mp4` makes a sheet with one frame per second (`*_sheet.jpg`). Open that image and look at it.
- Go through the checklist in section 13 of `rules_basic.md` and report problems as "at N seconds, what".
- The user decides whether to retake. Before a retake, show what will change (one or two lines of the prompt), state the price again and get approval.

### 9. Finish
- When all batches pass, join them: `python "<plugin>/scripts/assemble.py" film_project/final.mp4 film_project/clips/batch_01.mp4 film_project/clips/batch_02.mp4 ...` (24 fps, sound included).
- If subtitles are needed, write `film_project/final.srt` from the dialogue timing (a separate file, not burned in).
- Do not add music. Tell the user to add it in their editor.

### 10. Deliver
- Give the path of the final file, the subtitle file and the total credits spent.
- Set `stage` in `project.json` to 10.

## When you finish

- Save `project.json` and say in two or three sentences what is done and what is left.
