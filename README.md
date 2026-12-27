# ASHDOOR Film Kit

English | [한국어](README.ko.md)

A free Claude plugin that turns a one-line idea or a script into photoreal AI film shots.
It handles the script, character sheets, shot plan, cost quote, video generation, review and final assembly, and checks with you at every step. **It answers in the language you write in.**

The rules inside come from mistakes we made while producing the AI film channel ASHDOOR STUDIO:
- nobody stares into the camera lens
- left and right do not flip between cuts
- people are not parked dead center, the classic "AI framing"
- a camera that feels hand-held, light from real sources in the frame
- separate face and full-body references, so the face stays the same
- natural sound only, no background music (add music in your editor)

See it: https://ashdoor-studio.vercel.app/film-kit-en

## How to use it

Type `/film-kit` and one line.

```
/film-kit a 5-second shot of an old noodle shop alley after rain
```
```
/film-kit using these character photos, she stops in front of a small restaurant on her way to work
```
```
/film-kit (paste your script) make a 1-minute film from this script
```

`/film-kit` means "use the Film Kit". If you have other video tools connected, Claude may pick one of those first, so it is safer to include it. "Use the Film Kit skill to ..." works too.

The kit writes the long prompt. It always shows the price first and generates only after you answer "generate".

## What you need

- A Claude account: use it in claude.ai or the Claude app, or install it in Claude Code (paid plan)
- An account on one video site: **OpenArt** or **Higgsfield** (videos are paid with your own credits there)
- For joining clips and frame review: Python and ffmpeg (the kit checks and tells you how to install them)

## Install

### claude.ai or the Claude app

1. In Settings → Capabilities, make sure **file creation** (code execution) is on.
2. Download the claude.ai zip from https://ashdoor-studio.vercel.app/film-kit-en and do not unzip it.
3. Settings → Plugins → Add → **Upload plugin**, choose the zip, then Upload.
4. In the same Add menu choose **Add custom connector**, enter `https://mcp.openart.ai/mcp` and log in.
5. Start a **new chat** and say "Use the Film Kit skill to ...". Here it covers planning, quote and generation.

Menu names can differ slightly between accounts.

### Claude Code

```
/plugin marketplace add ashdoorstudio/film-kit
/plugin install ashdoor-film-kit@ashdoor
```

Then start a **new conversation**. The kit is not picked up in the one you installed it from.

Connect a video site:
- OpenArt: `claude mcp add --transport http openart https://mcp.openart.ai/mcp`
- Higgsfield: `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp` (paid plan required; **beta** - we have checked the connection and quotes, but not generation. We recommend OpenArt first)

A browser window opens for login on first use. More detail: `references/connect.md` in the skill folder.

## No account on a video site yet?

- Sign up for Higgsfield: https://higgsfield.ai?fpr=ashdoorstudio
- Sign up for OpenArt: https://tolt.link/ashdoor

**These are creator referral links.** If you sign up and pay through them, the creator earns a commission. Your price stays the same.
Open the link in your default browser and sign up in that same browser.

## Want to go further?

A paid rule pack is in the works: action directing, emotional acting, genre looks, and the causes and fixes of failures we measured on real generations.

---
An independent tool by ASHDOOR STUDIO, not an official product of OpenArt, Higgsfield or PixVerse.
ASHDOOR STUDIO · YouTube and Instagram @ashdoorstudio · https://ashdoor-studio.vercel.app
See `LICENSE` for the terms.
