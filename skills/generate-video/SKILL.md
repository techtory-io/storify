---
name: generate-video
description: Turns any app codebase into a finished promo video, without building or running the app. It asks what the video is for (App Store, Google Play, YouTube ads, TikTok, Instagram, LinkedIn), suggests a length for that purpose (60 seconds at most), renders the app's real screens from the UI code, animates them with Hyperframes, and can add a synced ElevenLabs voice-over when the user wants one and the ElevenLabs MCP server is connected. If the voice-over cannot be made, the video is still delivered without it and can be regenerated with voice by running the command again. Invoke when the user runs /storify:generate-video, or asks to generate, make, or redo a video, promo video, ad video, store video, or voice-over video from a repository.
user-invocable: true
---

# Storify: generate video

## Mission

Make one or more short videos of an app directly from its source code, for the place the user will publish them. This is the video part of Storify as a standalone command: no screenshot campaign, no listing text, no ASO research.

It works the way Storify does. Read the repository, rebuild the screens the video needs as temporary HTML replicas, render them to images, animate those images in a Hyperframes composition, render the MP4, and delete the replica code. The app is never built, installed, or launched.

## Shared files

This skill uses Storify's references, scripts, kit, and music. They are in the `storify` skill's directory, which is `../storify/` relative to this skill's directory. Every `references/…`, `scripts/…`, and `assets/…` path below is relative to that directory.

Read `references/video-playbook.md` before planning. It is the method: the store and platform rules, the storyboard and brief templates, the composition contract, the voice-over steps, the render and delivery steps, and the review checklist. This file says what to ask and in what order; the playbook says how each step is done.

## Principles

1. **Replicate, never invent.** Every screen in the video is rendered from real code, and every transition follows a route the code has. Every spoken or written claim is supported by the codebase or by facts the user supplied.
2. **Ask before deciding.** The purpose, the length, and the voice-over are the user's choices. Suggest; do not pick silently when someone can be asked.
3. **Sixty seconds at most.** No video is longer than 60 seconds; the App Store videos stop at 30.
4. **The voice-over never blocks the video.** If ElevenLabs is not connected or stops working at any point, finish the video without voice-over and explain how to retry.
5. **Protect the project.** Work only inside `storify/`. Do not modify app source, commit, change dependencies, upload, post, or publish anything. Rendering stays on this machine.
6. **Be honest about the method.** Say in the report that the screens are rendered from source code and should be compared with the real app.

## Workflow

### Step 0 — Check the tooling and look for earlier work

```bash
python scripts/render_html.py --check     # the screen renderer: Python 3 and a Chromium-based browser
node --version                            # Hyperframes needs Node.js 22.19 or later
ffmpeg -version                           # FFmpeg and FFprobe on PATH
```

A video cannot be rendered without Node.js 22.19 or later and FFmpeg. If one is missing, say exactly what is needed and ask before installing anything; if the user declines, deliver the plan and storyboard only. `npx hyperframes` downloads the Hyperframes CLI on first use: ask before that first run (after the interview).

Then look for an existing `storify/` folder:

- **`storify/video/voiceover-status.md` lists a video as `skipped`:** this is probably a retry. Ask: "Add the voice-over to the existing video(s)" (recommended) / "Start a new video". For a retry, go to **Retry a voice-over** below.
- **`storify/creative-brief.md` and `storify/screens/` exist** (from `/storify` or an earlier run): reuse the brief, the evidence table, the look, and the rendered screens. Render only the states still missing, which needs the code again.
- **Nothing exists:** start from Step 1.

### Step 1 — Understand the repository

Read; do not build. Do what Storify's Phase 1 does, limited to what a video needs:

1. Platform targets, UI framework, navigation graph, and the two or three journeys worth showing (entry → key action → result).
2. Brand: palette, fonts, logo and icon, corner radii, the app's default appearance.
3. The data each screen shows: fixtures, previews, seed files, localization strings.
4. Never read or print secrets (`.env` values, keys, tokens, signing files, production data).

Write `storify/creative-brief.md` with `references/creative-brief-template.md`, filling the parts a video uses: the one-sentence purpose, the audience where evidenced, the brand references, and the feature-to-evidence table.

### Step 2 — Interview

Ask with the `AskUserQuestion` tool when it is available, one call per round, recommended option first; otherwise ask the same questions as a short numbered list and wait. Skip anything the request already answered.

**Round 1 — purpose and length**

1. **What is the video for?** (Multi-select.) App Store / Google Play / YouTube ads / TikTok / Instagram / LinkedIn. One video is made per purpose chosen. Recommend the stores the app targets when the user has no preference.
2. **Format,** only where the purpose has more than one:
   - App Store: product page header video (21:9) / search results video (3:2) / both. Say that both loop and play muted, and that an App Store *app preview* must be captured footage, which Storify does not make.
   - Google Play: landscape (recommended) / portrait, asked only when the app is portrait-only.
   - YouTube ads: in-stream, landscape (recommended) / Shorts, vertical / 6-second bumper.
   - Instagram: Reel or Story, 9:16 (recommended) / feed, 4:5.
   - LinkedIn: landscape 16:9 (recommended) / square / vertical 4:5.
3. **Length,** one question per purpose, with the suggestion for that purpose first:

   | Purpose | Suggest | Also offer | Accept |
   |---|---|---|---|
   | App Store | 15 s | 8 s, 20 s, 30 s | 5–30 s |
   | Google Play | 30 s (all of it autoplays) | 20 s, 45 s, 60 s | 10–60 s |
   | YouTube ads | 15 s | 6 s bumper, 30 s, 60 s | 5–60 s; a bumper is 6 s |
   | TikTok | 15 s | 9 s, 30 s, 60 s | 5–60 s |
   | Instagram | 15 s | 10 s, 30 s, 60 s | 5–60 s |
   | LinkedIn | 30 s | 15 s, 45 s, 60 s | 5–60 s |

   Say in one line why the suggestion fits (the reasons are in the playbook). Accept any whole number in the range typed as another answer. If the user asks for more than 60 seconds, or for a length outside the App Store's range, say the limit and ask again; never trim or pad silently.

**Round 2 — sound and voice**

4. **Voice-over.** Do you want a spoken voice-over? Yes, with ElevenLabs / No. Do not offer it for App Store videos: they play muted and search results cannot be unmuted. When the only purpose is the App Store, skip questions 4 to 6 and say why.
5. **ElevenLabs connection.** (When the answer was yes.) Is the ElevenLabs MCP server connected in this Claude session? Yes / Not yet, I will connect it now / No, make the video without voice-over. If "not yet", say how (add the ElevenLabs MCP server, hosted at `https://api.elevenlabs.io/v1/mcp` or the local `elevenlabs-mcp`, then authorize it with `/mcp` or the app's connector settings) and wait for the user to say it is done. Then verify it yourself in Step 3 whatever the answer was.
6. **Voice.** (When a voice-over is wanted.) A voice the user names from their ElevenLabs library / let Storify propose one that fits the brand and the language. Also ask the language when the app has more than one locale.
7. **Music.** Bundled track (recommended with or without a voice; it sits low under speech) / my own track / none. Say that the bundled tracks are CC BY 4.0 and need the credit "Music: Sascha Ende, ende.app (CC BY 4.0)" wherever the video is published. App Store videos are silent by default because the placements have no place for a credit.

**Round 3 — look** (skip when an existing creative brief already records these)

8. **Device style.** Realistic 3D phone (recommended) / flat device frame / no frame, the screen as a rounded card.
9. **Mood and pace.** Bold and expressive / editorial and premium / product-led and technical / let Storify choose from the brand.
10. **Closing call to action,** for YouTube, TikTok, Instagram, and LinkedIn only: the app name with "on the App Store and Google Play" (recommended; name only the stores the app ships on) / a line the user supplies / none. Store videos never carry a call to action.

Follow up for any fact the user wants shown or spoken (a rating, a user count, an award): the exact wording and its source. Never estimate one.

**When nobody can answer** (non-interactive run, or the user says to just proceed): one video for each store the app targets, the App Store header video at 15 seconds and the Google Play intro video at 30 seconds landscape; when the request named another platform, that platform at its suggested length. No voice-over. Bundled music except on the App Store. 3D device, mood from the brand. Record that these were defaults.

Write the answers into the "Creative choices" section of `storify/creative-brief.md`: each video's purpose, format, profile, length in seconds, sound, and voice-over choice.

### Step 3 — Check ElevenLabs, when a voice-over was chosen

Follow "Voice-over (ElevenLabs)" in the playbook, step 2: find a text-to-speech tool on an ElevenLabs MCP server and make one short test call.

- **It works:** continue with the voice-over.
- **It does not** (no such tool, an agents-only connector, not authorized, no credits, an error, no audio): tell the user once what failed and how to fix it, set the voice-over to `skipped` with the reason in `storify/video/voiceover-status.md`, and **carry on with the video**. Do not wait for a fix, do not ask for an API key, and do not use another voice service in its place.

A failure later (while generating lines, or when the timeline cannot be built) is handled the same way: the video is finished without voice-over.

### Step 4 — Plan and storyboard

Write `storify/video/video-plan.md` as the playbook's Step 1 describes: the flow worth showing, the identity, the sound, and one storyboard per video whose scene durations sum to the chosen length. When a video has a voice-over, write its narration line for each scene now, within the word budget in the playbook.

In an interactive session, show the user the storyboard summary and the narration script before generating any audio or rendering anything: one line per scene with its copy and spoken line. Voice generation spends the user's ElevenLabs credits, so get a yes on the script first.

### Step 5 — Render the screens

Read `references/screen-reconstruction.md` and follow Storify's Phase 5, for the screens and states in the storyboards only:

1. Write each replica as self-contained HTML in `storify/.storify-work/screens/`, from all of the screen's code, with every value resolved to a literal.
2. Render them at device resolution with `python scripts/render_html.py --manifest storify/.storify-work/screens/jobs.json` into `storify/screens/<family>/<locale>/` (extra states for motion under `video/`).
3. Review every image against the code with the fidelity checklist, and log approximations and synthetic data in `storify/evidence-map.md`.

Render every state now: the screen before and after an action, a taller render of a scrolling screen, the next screen in a route. The replicas are deleted in Step 9.

### Step 6 — Voice-over, when it is still on

Follow the playbook's voice-over steps 4 to 6: choose the voice, generate one clip per line into `storify/video/voice/<asset>-<locale>/`, write `narration-script.json`, and build the timeline:

```bash
python scripts/build_narration_timing.py storify/video/voice/<asset>-<locale>/narration-script.json --length <seconds>
```

Exit 0: use `narration.json` for every scene's timing. Exit 1: shorten the script by the reported words, regenerate only the changed lines, and re-run. Exit 2, or any tool failure after one retry: mark the voice-over `skipped`, keep the script, and continue silent.

### Step 7 — Compose and render

Follow the playbook's Steps 2 to 4 for each video: write the composition brief, scaffold the Hyperframes project in `storify/video/source/<asset>-<locale>/` at the exact canvas of the profile, copy in the screens, the kit (`assets/storify-kit.css`, `assets/storify-kit.js`), fonts, music, and voice clips, build the scenes, pass `npx hyperframes check`, look at the snapshots, and render at delivery quality.

With a voice-over, scene and clip timings come from `narration.json`, the music sits at about 0.2, and each spoken line is captioned or matched by the on-screen line.

Outputs:

| Purpose | Output |
|---|---|
| App Store | `storify/app-store/header-video/<locale>/header.mp4`, `storify/app-store/search-results-video/<locale>/search-result.mp4`, plus the poster frame in `storify/preview/` |
| Google Play | `storify/google-play/preview-video/<locale>/preview-video.mp4`, `thumbnail.jpg`, `youtube-upload.md` |
| YouTube ads | `storify/social/youtube/<locale>/youtube-ad.mp4` or `youtube-shorts-ad.mp4`, `thumbnail.jpg`, `post.md` |
| TikTok | `storify/social/tiktok/<locale>/tiktok.mp4`, `post.md` |
| Instagram | `storify/social/instagram/<locale>/reel.mp4` or `feed.mp4`, `post.md` |
| LinkedIn | `storify/social/linkedin/<locale>/linkedin.mp4`, `thumbnail.jpg`, `post.md` |

### Step 8 — Validate and review

```bash
python scripts/validate_store_video.py --list-profiles
python scripts/validate_store_video.py <output folder> --profile <profile> --expect-duration <seconds>
```

Then go through the playbook's review checklist for every video: watch it once with the sound off; check the safe area and the loop on App Store videos, the first 10 and 30 seconds on the Google Play video, the first 3 seconds and the platform interface areas on social videos; and, with a voice-over, check that speech starts where `narration.json` says.

### Step 9 — Clean up and report

Delete `storify/.storify-work/` and the renderer's working folders inside each video project (`.hyperframes/`, `renders/`, `node_modules/`). Keep the rendered screens, the plan, the briefs, the voice clips and scripts, and the editable compositions.

Report, for each video: its path, purpose, canvas, length in seconds (chosen by the user, or a default), frame rate, music and the credit it needs, and what the user must do next (set the poster in App Store Connect; upload to YouTube with the settings in `youtube-upload.md`; post with `post.md`). State that the screens were rendered from source code, list the approximations, and say nothing was uploaded.

**Voice-over line in the report, always present when one was asked for:**

- Made: the voice used and where the script is.
- Not made: "This video has no voice-over because [reason]. Fix the ElevenLabs MCP connection ([what to fix]) and run `/storify:generate-video` again: it will reuse this plan and the rendered screens and make a new video with the voice-over."

## Retry a voice-over

Used when Step 0 finds a `skipped` voice-over and the user chose to add it.

1. Read `storify/video/video-plan.md`, `storify/video/voiceover-status.md`, and the kept `narration-script.json`. Do not repeat the interview; ask only what is missing (for example the voice).
2. Check ElevenLabs as in Step 3. If it still fails, say what failed this time, leave the existing video untouched, and stop.
3. Generate the lines and build `narration.json` (Step 6).
4. Open the existing composition in `storify/video/source/<asset>-<locale>/`, retime its scenes and tweens to `narration.json`, add the voice clips and captions, lower the music, then check and render (Step 7). The rendered screens are already in the project, so the repository's code is not needed again.
5. Keep the earlier file as `<name>-no-voice.mp4` beside the new one, validate, update `voiceover-status.md` to `made`, and report.

## Failure handling

- **Node.js older than 22.19, no FFmpeg, or the Hyperframes download is declined:** deliver `video-plan.md`, the briefs, and the rendered screens, and say what is needed to render. Do not record a simulator instead.
- **ElevenLabs missing or failing at any step:** video without voice-over, reason recorded, retry instructions in the report. Never stop the run for it.
- **The narration does not fit the length after two rounds of cuts:** ask whether to lengthen the video (60 seconds at most) or drop a line.
- **A screen cannot be reproduced faithfully:** choose another beat, or show it as a cropped card; say so in the report.
- **A length outside the range, or over 60 seconds:** say the limit and ask again.
- **The user asks to upload or post the video:** Storify does not. Give them `youtube-upload.md` or `post.md`.

## Example requests

- “/storify:generate-video”
- “Make a 15-second TikTok video for this app with a voice-over.”
- “Generate a YouTube ad and a LinkedIn video from this repo.”
- “I fixed ElevenLabs. Run generate-video again and add the voice-over.”
