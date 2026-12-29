# Generation procedure (step 7)

This step costs money. Do not skip any line.

## Common rules

1. **Quote → approval → generate.** Right before generating, look up the price again with that batch's real settings (model, length, resolution, aspect ratio, number of references), show "N batches × credits = total", and submit only when the user answers "generate" (or the same word in their language). "You decide" is not approval to generate.
2. **One batch first.** Generate only the first batch, review it together (step 8), then submit the rest. Submit all at once only if the user asks for it.
3. **Never submit the same thing twice.** If the connection drops after submitting, check the job by its id before doing anything else.
4. **Offer the cheap preview.** If a draft (480p) model exists, ask whether to check the blocking with it first.
5. **Check the attachments before submitting**: two photos per person (face, full body), the place, any prop that matters, and a voice file for each speaking character if the model takes audio. Tell the user in one line what is attached and what is missing. If the model has no audio slot and there is dialogue, say so before spending credits.
6. After every submission, record {batch, site, model, settings, job id, credits, status} in `generations` in `project.json`.
7. When it is done, download the result to `film_project/clips/batch_01.mp4` (see "Download").

## OpenArt

1. `openart_model_list` → choose model and mode. With sheet or plate images use `element2video` (also when unsure), with an exact first frame `image2video`, with no image `text2video`.
2. `openart_model_form_get(model, mode)` → check which params it takes. Do not guess field names.
3. Reference images: have the user upload them in the OpenArt upload window (`openart_upload_pick`) and pass the returned handle (`upload:<id>`) in params.
4. `openart_model_cost(model, mode, params)` → the real price. Get approval.
5. `openart_generate_video(model, mode, params, projectId?, folderId?)` → `historyId`.
   - Before the first generation, ask which project or folder to save in.
   - In apps that show a result card, say it is being made and end the turn. In text-only environments call `openart_creation_wait(historyId)` until it finishes; if that tool does not exist, call `openart_creation_get(historyId)` again after the `pollAfterSeconds` it returns (a 5-second 720p clip usually takes 1-3 minutes).
   - "Where to save" means a project or folder in the user's OpenArt library, not a folder on the computer. Say so when asking. If there is only one project and the user does not mind, leave it uncategorized in the default project.
6. When it is finished, take the result URL and download it.

## Higgsfield

- Beta: we have checked the connection and quotes, not generation. Tell the user before the first generation.
- The Higgsfield MCP needs a paid subscription. If it is not connected, see the sign-up guidance in `connect.md`.
1. Reference images: upload with `media_upload` and use the returned media_id (do not pass web URLs).
2. Model: `model: "auto"` unless the user chooses one. To change length, resolution or aspect ratio, check the accepted values with `models_explore` first.
3. Get the price for the same params with `estimate_video_cost` and get approval. You can generate from the returned `quote_ref` (`params: {"ref": "<quote_ref>"}`).
4. `generate_video` → job id. For several batches use one `generate_video_batch`.
5. `jobs_wait` until everything is finished (up to 15 seconds per call, repeat). If it fails, tell the user the reason as given.
6. Take the result URL and download it.
- If it is refused for lack of credits, do not retry; tell the user.

## Download

With the result URL (https):
```
python "<plugin>/scripts/download.py" "<result URL>" "film_project/clips/batch_01.mp4"
```
`<plugin>` is the folder that contains `scripts/` (see "Where the scripts are" in `SKILL.md`).
