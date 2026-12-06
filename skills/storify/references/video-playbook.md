# Video playbook

How Storify makes the App Store header and search results videos, the Google Play intro (preview) video, and videos for YouTube ads, TikTok, Instagram, and LinkedIn. Storify's own Phase 7b and the standalone `/storify:generate-video` command both follow this file.

The method is the one the `/brag` skill uses for launch videos: write a plan and a beat-by-beat storyboard, hand a focused composition brief to [Hyperframes](https://hyperframes.heygen.com/) (HTML compositions animated with GSAP and rendered to MP4 in headless Chrome), gate on `hyperframes check`, render, then pick the poster frame. Storify owns the story, the source material, the lengths, and the store rules. Hyperframes owns the composition structure, the animation mechanics, and the render.

Read this file before Phase 7b or before making any video. Read `hierarchy-and-copy.md` and `showcase-kit.md` first; the videos use the same type scale, kit, and rendered screens as the stills.

## What is made

| Video | Profile | Canvas (px) | Length | fps | Output |
|---|---|---|---|---|---|
| App Store product page header | `apple-product-page-header-video` | 3840 × 1646 (21:9), exact | 5–30 s, chosen by the user | 30 | `app-store/header-video/<locale>/header.mp4` |
| App Store search results | `apple-search-results-video` | 3840 × 2560 (3:2; Apple accepts 1920 × 1280 up to this) | 5–30 s, chosen by the user | 30 | `app-store/search-results-video/<locale>/search-result.mp4` |
| Google Play intro video, landscape | `google-play-preview-video-landscape` | 1920 × 1080 (16:9) | chosen by the user; 30 s by default | 30 | `google-play/preview-video/<locale>/preview-video.mp4` |
| Google Play intro video, portrait | `google-play-preview-video-portrait` | 1080 × 1920 (9:16) | as above | 30 | same folder |
| YouTube ad, landscape (in-stream, bumper) | `youtube-ad-landscape` | 1920 × 1080 | 6, 15, 30, or up to 60 s | 30 | `social/youtube/<locale>/youtube-ad.mp4` |
| YouTube Shorts ad | `youtube-ad-vertical` | 1080 × 1920 | 6–60 s | 30 | `social/youtube/<locale>/youtube-shorts-ad.mp4` |
| TikTok video or in-feed ad | `tiktok-video` | 1080 × 1920 | 5–60 s | 30 | `social/tiktok/<locale>/tiktok.mp4` |
| Instagram Reel or Story | `instagram-reel` | 1080 × 1920 | 5–60 s | 30 | `social/instagram/<locale>/reel.mp4` |
| Instagram feed video | `instagram-feed-video` | 1080 × 1350 (4:5) | 5–60 s | 30 | `social/instagram/<locale>/feed.mp4` |
| LinkedIn video | `linkedin-video-landscape`, `-square`, or `-vertical` | 1920 × 1080, 1080 × 1080, or 1080 × 1350 | 5–60 s | 30 | `social/linkedin/<locale>/linkedin.mp4` |

**No video is longer than 60 seconds**, whatever the platform would accept. The App Store videos stop at 30 because Apple does.

Make a video only when the user chose it in the interview. The lengths come from the interview too: never pick a length silently when someone can be asked. Suggest a length for the purpose, and let the user choose:

| Purpose | Suggest | Also offer | Why |
|---|---|---|---|
| App Store header or search results | 15 s | 8, 20, 30 (any 5–30) | Loops, muted; Apple's range is 5–30 s. |
| Google Play intro | 30 s | 20, 45, 60 (any 10–60) | Only the first 30 s autoplay. |
| YouTube ad | 15 s | 6 (bumper), 30, 60 | Bumpers are 6 s at most; 15 s fits non-skippable and skippable in-stream and Shorts. |
| TikTok | 15 s | 9, 30, 60 | Short videos finish more often; the value has to land in the first 3 s. |
| Instagram | 15 s | 10, 30, 60 | A Story under 16 s plays as one card; Reels take longer cuts. |
| LinkedIn | 30 s | 15, 45, 60 | LinkedIn recommends 15–30 s for ads; under 30 s loops. |

Reject a length above 60 s, or outside the store's range, and ask again.

App Store **app previews** (15–30 s, per device size) are a different asset: Apple requires them to be captured footage of the app in use. Storify does not make them from replicas. If the user asks for one, say so and offer the header and search results videos instead.

## Store rules that shape the videos

### App Store header and search results videos

- 5 to 30 seconds, 30 or 60 fps, `.mov`, `.m4v`, or `.mp4`, same aspect ratios and resolutions as the still images.
- **They loop continuously** in both placements. Design a loop: the last frame must cut cleanly back to the first.
- **They are muted by default.** In search results they cannot be unmuted; on the product page people can unmute. The video has to work with no sound at all.
- A poster frame is set in App Store Connect and applies everywhere the asset is used. Tell the user which timestamp to pick.
- Apple states the art safe area for images only. Storify applies the same safe area to the videos (header 1646 × 661 at x 1097, y 493; search results 2168 × 1030 at x 836, y 765): the subject and all text stay inside it for the whole timeline, and finished background fills the rest.
- Like the stills, these videos show the app's value, brand, or excitement; they are not held to the in-use rule of screenshots and app previews. The honesty rules still apply: every screen shown is a rendered replica of the real app, and every claim has evidence.
- The store shows the icon, name, and subtitle beside both placements. Do not repeat them. Use no text, or one short line at a time.
- Apple publishes no codec, bit rate, file size, or audio rule for these videos. Storify delivers H.264, yuv420p, in `.mp4`, and records that these are its choices.
- They reach people on iOS 27 or iPadOS 27 or later.

### Google Play intro video

- Google Play takes a **YouTube URL**, not a file. Storify renders the file, a thumbnail, and an upload sheet; the user uploads it to their own YouTube channel. Storify never uploads.
- YouTube settings the listing requires: public or unlisted (not private), ads off, not age-restricted, embeddable. The URL is a single video URL with no playlist, channel, or time parameter.
- Only the first 30 seconds autoplay, muted. Everything that matters happens in the first 30 seconds, and the app is on screen as early as possible within the first 10.
- At least 80% of the running time shows the real app experience. Limit title screens, logos, and other promotional content: at most one short opening or closing card.
- No people interacting with the device, which includes fingers tapping. Show a tap as a ripple or highlight on the control, never as a hand or finger.
- Copy gives context while muted. It must not contain ranking, price, or promotional terms, or a call to action ("Download now", "Install", "Try it free"). The same list as the Play screenshots and feature graphic applies.
- Landscape and portrait are both supported; a portrait video must not have black bars at its sides. Default to landscape; choose portrait when the user asks or the app is portrait-only and they want the screen to fill the frame.
- Localize the UI, the copy, and the audio per market. One video per locale.
- The feature graphic is the video's cover image on the listing.

### YouTube ads, TikTok, Instagram, and LinkedIn

These are marketing videos, not store assets, so the store listing rules above do not bind them, but Storify's own rules do: every screen is a rendered replica of the real app, every claim is in the evidence table, and no figure, rating, or award appears unless the user supplied it.

- **A call to action is allowed, and expected, on the last scene** ("Get it on the App Store", "Download on Google Play", the app name and icon). Use plain text and the app's own icon. Do not draw the store badges unless the user supplies the official artwork; each store has badge guidelines.
- **Hook in the first three seconds.** The app is on screen and the benefit is readable before a viewer can scroll or skip. A skippable YouTube ad can be skipped after 5 s: the name and the benefit come before that.
- **Assume the sound is off, and reward it being on.** Feeds often start muted, so the on-screen line carries the message and narration gets a caption. TikTok and YouTube Shorts recommend sound: use music, and voice-over when the user chose it.
- **Vertical safe areas.** On 9:16 canvases the platform draws its own interface over the video: captions and buttons at the bottom, actions on the right, the account at the top. Keep text and the subject out of roughly the top 14%, the bottom 35%, and 6% at each side (Meta's figures; use them for TikTok and Shorts as well). `hyperframes check` reports text outside the TikTok and YouTube Shorts safe areas: fix those warnings, do not silence them.
- **Bumper (6 s).** One screen, one line, the app name. Nothing else fits.
- **One file per placement.** A landscape cut is not letterboxed into a vertical canvas, or the reverse: recompose for each canvas, with the same scenes and copy.
- **Music credit.** A bundled track needs its credit in the post caption or description; write it into `post.md`. For paid ads, where there is often no caption a viewer sees, tell the user and default to their own track or no music.
- **Advertising policies are the user's to clear.** Each ad platform reviews claims, categories (health, finance, dating, gambling), and targeting. Note anything in the video that such a review commonly questions.
- Beside each video write `post.md`: a caption with the main keyword phrase, three to five hashtags where the platform uses them, the music credit, the platform's upload settings worth knowing, and the profile and length used. Storify never posts, uploads, or creates a campaign.

Platform limits change. The table and the profiles are a baseline checked on the date in `store-dimension-profiles.json`; open the platform's current specification page (the `sources` in that file) before a paid campaign.

## Tooling

The stills need only Python and a browser. Video needs more, so check before promising one:

```bash
node --version            # Hyperframes needs Node.js 22.19 or later
ffmpeg -version           # FFmpeg and FFprobe on PATH
npx hyperframes doctor    # everything under "required" must pass
```

- `npx hyperframes` downloads the Hyperframes CLI from npm on first use, and the CLI downloads its own headless Chrome. Ask the user before the first run. If they decline, or Node or FFmpeg is missing and they do not want it installed, deliver the stills plus `video/video-plan.md` (the storyboard and shot list) and say that no video was rendered.
- When several Node versions are installed (`nvm`, `fnm`, `volta`), select one that is 22.19 or later for the video commands only. Do not change the project's Node version or its files.
- If the Hyperframes agent skills are installed (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`), load them and follow their current guidance for composition structure, motion, and audio; prefer it over the minimal contract below. Skip their storyline, `SPEC.md`, usage, history, feedback, and review steps: the video plan and the composition brief replace them. If they are not installed, offer `npx hyperframes skills` (it installs them into the user's agent skills folder, so ask first), or work from `npx hyperframes docs <topic>` (`data-attributes`, `compositions`, `gsap`, `audio`, `rendering`) and the contract below.
- Keep creation and rendering local. Never run `hyperframes share`, `publish`, `cloud`, `lambda`, `cloudrun`, or `auth`. The CLI has usage telemetry; tell the user it can be turned off with `npx hyperframes telemetry disable`, and do not change that setting yourself.

## Step 1 — Plan and storyboard

Write `storify/video/video-plan.md` once for the campaign, with one storyboard per video. This is the creative contract.

```markdown
# Video plan: [App name]

## What the videos must say
[The one benefit from the creative brief, in the campaign's main keyword phrase.]

## Videos and lengths (from the interview)
| Video | Purpose | Canvas | Length | Sound | Voice-over | Locale |
|---|---|---|---|---|---|---|

## The flow worth showing
[Entry → key action → result: the two or three beats of using the app, each mapped to a
rendered screen in `screens/` and to the route in the code that connects them.]

## Visual identity
[Palette, fonts, device style, and background treatment, copied from the creative brief.]

## Sound
- Music: [bundled track / the user's own track / none]
- Treatment: [volume, fade-in and fade-out, 1–3 strong cues to target, or "silent"]
- Voice-over: [none / ElevenLabs, voice name; which videos]

## Storyboard: [video name] — [length] s

### Scene 1 — [name] — [duration] s
On screen: [which rendered screen, on which device or card, and what moves]
Copy: [the line, or none]
Narration: [the spoken line, when the video has a voice-over; or silent]
Evidence: [row of the feature evidence table]
Sequential or interaction: [what arrives one by one, or which tap, scroll, or swipe is shown; or none]
Transition: [how it leaves] → Scene 2
```

Rules for the storyboard:

- **Scene durations sum to the chosen length exactly.** Count them. With a voice-over, the durations are first estimates: `narration.json` replaces them once the lines are recorded (see Voice-over).
- **Shape.** Hook → the app doing its main job → one or two more real moments → close. Scale the number of scenes to the length:

  | Length | Scenes | Shape |
  |---|---|---|
  | 5–8 s | 1–2 | One screen, one motion, one line or none. A loop, not a story. |
  | 9–15 s | 3–4 | Hook, core screen, one differentiator, return to the opening frame. |
  | 16–30 s | 4–6 | Hook, core screen, key workflow, differentiator, close. |
  | 31–60 s (not the App Store) | 6–10 | The whole story inside the first 30 s, then depth: more workflows and device families. |

- **The hook comes first.** The first two seconds decide whether anyone keeps watching. Open on the app's most recognizable screen, already on screen at frame 0, not on a logo or an empty background.
- **Show the thing.** Every scene shows a rendered screen from `screens/`. No abstract filler, no color washes, no stock motion graphics. The centerpiece scenes show the flow (entry → key action → result), not a list of features.
- **Only real motion.** A transition between two screens must follow a route the code has: a tab that exists, a push the navigation defines, a sheet the screen presents. A scroll shows only content the screen really contains. Do not invent an interaction, a gesture, or an in-app animation the code does not have. When a scene needs a state the stills did not need (a longer scroll, the screen before and after an action, a filled form), render that state from code in Phase 5 before the replicas are deleted, and add it to the evidence map.
- **Make it alive.** Things that arrive one by one, a tap ripple followed by the screen that tap opens, a slow scroll through real content, a number counting up to the value the demo data holds. Commit to each one in the scene description; a vague storyboard produces a slide deck.
- **Readable.** Pace comes from motion and cuts, never from pulling text away early. A short label holds about 0.8 s settled; a line holds about 0.3 s per word, at least 1.2 s, counted from when the whole line is on screen. If a scene carries more text than its duration allows, cut copy or split the scene.
- **Copy.** Use the screenshot headlines from Phase 4, shortened where needed: two to five words, one line on screen at a time, the frame's keyword in it. Every claim is in the feature evidence table. No calls to action, price or promotion words, rankings, or superlatives, on either store. Social and ad videos may end on one call to action.
- **Social proof.** App Store videos may carry the proof the user supplied in the interview, character for character. Google Play videos carry none, except a Google Play award the user holds and asked to show.
- **App Store loops.** Plan the last scene to end on the opening frame: same device, same screen, same position, text gone or identical. The cut from the last frame to frame 0 must be invisible. Frame 0 is the settled hero frame, so it also serves as the poster.
- **Safe area.** For the App Store videos, write in each scene where the subject sits and confirm it stays inside the art safe area through every move. Devices may enter from outside it; they settle inside it.
- **Muted first.** Read the storyboard with the sound off. It must make sense.

Pacing by the mood chosen in the interview:

| Mood | Scene length | Transitions |
|---|---|---|
| Bold and expressive | short, 2–3 s | fast slides, scale pops, hard cuts on the beat |
| Editorial and premium | long holds, 3–5 s | soft fades, slow push-ins |
| Product-led and technical | 3–4 s | clean slides, wipes that follow the navigation direction |

## Step 2 — Composition brief

Write one brief per video as `storify/video/composition-brief-<asset>-<locale>.md` before creating the composition.

```markdown
# Composition brief: [App name] — [video]

## Output
- Composition directory: `storify/video/source/<asset>-<locale>/`
- Rendered video: [path from the table above]
- Canvas: [width] × [height], 30 fps
- Length: [seconds], exactly
- Loop: [yes, last frame equals frame 0 / no]
- Art safe area: [x, y, width, height, or none]

## Source material
- Rendered screens to use: [paths in `storify/screens/`]
- Kit: `storify/source/kit/` (device bodies, floating elements, type scale)
- Shared campaign CSS: [path]
- Copy that must appear verbatim: [lines]

## Creative direction
- Mood and pacing: [from the plan]
- Hook: [first two seconds]
- Close: [last scene]
- Avoid: invented UI or interactions, abstract filler, calls to action, anything outside the safe area

## Storyboard
Use the storyboard in `video-plan.md` as the contract. Scene summary:
1. [name] — [duration] s — [what must be seen and read]

## Sound
- Music: [file, or none]
- Treatment: [volume, fades, cue targets]
- Voice-over: [none / `narration.json` path; scene timings come from it]

## Requirements
- Every screen is a rendered image from `screens/`, undistorted.
- All text readable in the final render, at the size the store shows it.
- Total duration equals the chosen length.
- `hyperframes check` passes before render.
- Creation and rendering stay local.
```

The brief is the boundary. Positioning, copy, source material, lengths, and store rules belong to Storify. Timing mechanics, easing, and structure belong to Hyperframes.

## Step 3 — Build the composition

Scaffold one Hyperframes project per video and locale:

```bash
cd storify/video/source
npx hyperframes init <asset>-<locale> --example blank --non-interactive --skip-skills
```

Then:

1. Copy what the composition uses into the project so it stays self-contained and editable after cleanup: the rendered screens into `assets/screens/`, the kit into `assets/kit/`, the campaign fonts into `assets/fonts/`, the music into `assets/music/`. Use relative paths only; absolute paths fail in the renderer.
2. Set the canvas to the exact store size in three places: the viewport meta tag, the `html, body` size, and `data-width` / `data-height` on the root. The renderer exports whatever the root declares, so a 3840 × 1646 root produces a 3840 × 1646 file.
3. Build each scene as an absolutely positioned full-canvas element with `class="clip"`, `data-start`, and `data-duration`. Place rendered screens with the kit's device (`sk-device` with `data-screen` and the device body that matches the store) or as a rounded card, exactly as in the still compositions.
4. Animate with one paused GSAP timeline registered on `window.__timelines` under the root's composition id. Animate the wrapper around a kit device, not the `.sk-device` element itself: opacity, filter, and overflow on the device or its 3D ancestors flatten the body (see `showcase-kit.md`). Fade a device in by fading a sibling cover or by moving it in from off canvas.
5. Keep every frame a pure function of time: no `Math.random()`, `Date`, timers, CSS keyframe animations, or autoplaying media. The renderer seeks to each frame.
6. For the App Store videos, add a guide element sized to the art safe area while building, and remove it before the final render.

Minimal contract, verified with Hyperframes 0.10 (prefer the installed Hyperframes skills when present):

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=3840, height=1646" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="assets/kit/storify-kit.css" />
    <style>
      html, body { margin: 0; width: 3840px; height: 1646px; overflow: hidden; }
      #root { position: relative; width: 3840px; height: 1646px; }
      .scene { position: absolute; inset: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="15"
         data-width="3840" data-height="1646" data-fps="30">
      <div id="s1" class="scene clip" data-start="0" data-duration="4" data-track-index="0">…</div>
      <div id="s2" class="scene clip" data-start="4" data-duration="5" data-track-index="0">…</div>
      <audio id="bed" data-start="0" data-duration="15" data-track-index="1"
             data-volume="0.5" data-fade-in="0.3" data-fade-out="1.2"
             src="assets/music/track.mp3"></audio>
    </div>
    <script src="assets/kit/storify-kit.js"></script>
    <script>
      const tl = gsap.timeline({ paused: true });
      tl.fromTo("#s1 .headline", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.2);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
```

Notes from test renders of this contract with the kit:

- The kit's devices draw correctly inside a composition, at any pose, when `storify-kit.js` is loaded before the timeline script.
- An element that is parked or travels off canvas on purpose (a device waiting to slide in) triggers `check`'s `escaped_container` layout warning. Mark it with `data-layout-allow-overflow`.
- `check` expects the last line of copy to hold about two seconds before the end. For a loop, return to the opening frame at least two seconds before the end and hold it, so the closing hold and the opening frame are the same picture.
- `check` warns when frame 0 shows only background. Start with the hero already on screen.

`data-track-index` is a timeline lane for the studio only; paint order is CSS `z-index`. `check` reports its own structural advice (for example moving long scenes into sub-compositions with `data-composition-src`); follow what it reports as errors and use judgment on warnings.

### Sound

Both stores start the video muted, and so do most feeds, so sound is a bonus, never the only carrier of meaning. Use what the user chose in the interview:

- **Bundled music.** Two tracks are in `assets/music/` of this skill, with cue presets in `assets/music/cues/` (`<track>.music-cues.md` for planning, `.json` for the full beat grid). They are by Sascha Ende (ende.app), licensed CC BY 4.0, which requires credit wherever the video is published: "Music: Sascha Ende, ende.app (CC BY 4.0)". Put the credit in the YouTube description for the Google Play video. The App Store placements have no place for a credit line, so do not use a bundled track in an App Store video unless the user confirms they will credit it elsewhere in a way the licence accepts; default those to silent.
- **The user's own track.** Copy it into `assets/music/` and get a beat grid with `npx hyperframes beats` (writes `beats/<audio>.json`). Ask the user to confirm they hold the rights for store and YouTube use.
- **Silent.** No audio element. This is the default for App Store videos.

Beat sync, when there is music: move one to three major moments (a scene change, the hero reveal, the close) to within about 0.15 s of a strong cue, and snap small sequential arrivals to consecutive beats within about 0.10 s. Text the viewer must read never arrives faster than the reading floor allows: snap it to every other beat, or reveal the set quickly and hold it. Do not force every tween onto a beat. Fade the music out under the last scene; for a looping App Store video, fade in and out so the loop point is silent.

Do not add sound effects, waveform or equalizer visuals unless the user asks. Voice-over is made only when the user chose it; see the next section.

### Voice-over (ElevenLabs)

A voice-over is optional, is offered for every video except the two App Store placements (they play muted, and search results cannot be unmuted), and is generated through the user's **ElevenLabs MCP server**. It is never a reason to stop: if any step below fails, finish the video without voice-over and say how to retry.

**The rule that keeps it in sync: the voice sets the timeline.** Record the lines first, measure them, and cut the scenes to them. Never render a video and then try to fit speech into it.

1. **Ask.** In the interview: voice-over or not, and whether the ElevenLabs MCP server is connected. Then check for yourself (step 2); the user's answer is a hint, not proof.
2. **Check the connection, before writing the script.**
   - Look in the tool list for a tool on an ElevenLabs server that turns text into speech. Match on what the tool does, not on a fixed name, because the prefix is whatever the user called the server: `text_to_speech` on the local server (`mcp__ElevenLabs__text_to_speech`, `mcp__elevenlabs__text_to_speech`, …), or the speech-generation tool of the hosted server at `https://api.elevenlabs.io/v1/mcp`. Load it with the tool search when tools are deferred.
   - An ElevenLabs server without such a tool cannot make a voice-over, even if it has `search_voices`: some connectors only manage ElevenLabs agents (`create_agent`, `update_agent`, `agents_*`). Treat that as not connected and say that a server with text to speech is needed.
   - Make one short test call (two or three words). It must produce an audio file you can measure with `ffprobe`. If the tool is missing, or the call fails (not authorized, no credits, a timeout, no audio), the connection is not working.
   - Not working: tell the user once what failed and how to fix it (connect or re-authorize the ElevenLabs MCP server with the `/mcp` command or the app's connector settings, check its API key and credits), then **continue without voice-over**. Do not wait, do not retry in a loop, do not ask for the API key, and do not switch to another voice service.
3. **Write the narration** in the storyboard, one line per scene, in the video's locale:
   - Budget about 2.4 words per second of speech and leave a quarter of the video unspoken: roughly 25 words for 15 s, 55 for 30 s, 110 for 60 s.
   - Each line says what its scene shows, in plain spoken language. The same honesty and store rules as on-screen copy apply: every claim is in the evidence table; no rankings, prices, or superlatives; no call to action on Google Play.
   - The video must still work muted. The on-screen line stays; the narration adds to it and never carries a fact the picture does not show.
   - A scene may be silent (the hook, a closing hold): give it no line.
4. **Choose the voice.** Use the voice the user named. Otherwise search the server's voices for one that fits the brand mood and the locale, propose it with one alternative, and let the user pick; when nobody can answer, use the first fit and record it.
5. **Generate one clip per line** into `storify/video/voice/<asset>-<locale>/`, named by line number (`01.mp3`, `02.mp3`, …; a silent scene keeps its number and has no file). Use the same voice, model, and settings for every line. Write the script beside the clips:

   ```json
   {
     "locale": "en",
     "voice": "the voice used",
     "lines": [
       {"scene": "s1", "text": "", "hold": 2.0},
       {"scene": "s2", "text": "Plan the whole week in one view.", "file": "02.mp3"}
     ]
   }
   ```

   How the audio arrives depends on the server (checked 2026-12-06; read the tool's own description first):

   - **Local server** (`elevenlabs-mcp`): `text_to_speech` takes `text`, `voice_name` or `voice_id` (one of them), `model_id`, `language`, `speed`, `stability`, and `output_directory`. Pass the absolute path of the voice folder as `output_directory`. It saves an MP3 under its own name and returns the path ("File saved as: …"); rename that file to the line number. If the path it returns is outside the voice folder, copy the file in.
   - **Hosted server:** speech comes back as a short-lived download link, usually two takes. Download the first take into the voice folder with `curl -L -o <nn>.mp3 "<link>"`, only when the link's host is an ElevenLabs domain (`elevenlabs.io`, `elevenlabsusercontent.com`); the links expire after about two hours.
   - Neither server returns word timestamps, which is why the timeline is built from one measured clip per line.

   If any line fails after one retry, the voice-over is incomplete: go without it.
6. **Build the timeline from the clips:**

   ```bash
   python scripts/build_narration_timing.py storify/video/voice/<asset>-<locale>/narration-script.json --length <seconds>
   ```

   It measures every clip, gives each scene the time its line needs (0.4 s lead-in, the clip, 0.3 s of quiet), shares the spare time between the scenes so the total is exactly the chosen length, and writes `narration.json`. Exit 1 means the speech does not fit: cut the number of words it reports, generate only the changed lines again, and re-run (at most two rounds, then ask the user whether to lengthen the video, never beyond 60 s). Exit 2 means a clip is missing or unreadable: go without voice-over.
7. **Compose from `narration.json`.** Rewrite the storyboard's scene durations to the ones in the file. Each scene's `data-start` and `data-duration`, and each tween's position, come from its `start` and `duration`; add one `<audio>` per narrated scene:

   ```html
   <audio id="vo2" data-start="2.594" data-duration="1.475" data-track-index="2"
          data-volume="1" src="assets/voice/02.mp3"></audio>
   ```

   - Copy the clips into the project's `assets/voice/`.
   - With music under a voice, set the music's `data-volume` to about 0.2 for the whole video (0.5 without a voice). Beat sync yields to the voice: keep at most the first and last strong cue.
   - Show each narrated line as a caption while its clip plays (from `voice.start` to `voice.end`), inside the platform's safe area, unless the scene's on-screen line already says the same thing. Feeds and store listings start muted.
8. **Verify the sync** after the render: the rendered file has an audio stream, and speech starts where `narration.json` says, within 0.1 s.

   ```bash
   ffmpeg -hide_banner -i <video> -af silencedetect=noise=-40dB:d=0.25 -f null - 2>&1 | grep silence_end   # voice only
   npx hyperframes audio --dir . --at <voice.start + 0.2>     # with music: the voice clip must be listed as playing
   ```

9. **Record the outcome** in `storify/video/voiceover-status.md`, for every video that was meant to have a voice: `made` (voice, model, the script as spoken) or `skipped` (what failed, the error text, what the user must fix). Keep `narration-script.json` either way.

**When the voice-over is skipped,** render the video from the storyboard's own durations, with the planned music or silent, and deliver it. Say in the final report, in these terms: the video was made without voice-over, why, what to fix (connect or repair the ElevenLabs MCP server), and that running `/storify:generate-video` afterwards makes a new video with the voice-over. That run reuses the plan, the rendered screens, and the narration script already in `storify/`, so only the voice, the timeline, and the render are redone.

Per locale: one voice-over per language, with its own clips and its own `narration.json`; line lengths differ between languages, so timelines differ too.

## Step 4 — Check, render, and deliver

From inside the composition directory:

```bash
npx hyperframes check                      # the single gate: fix every error it reports
npx hyperframes snapshot --review          # stills from every scene; look at them
npx hyperframes render --quality draft --output <draft path>     # fast look at the motion
npx hyperframes render --quality delivery --fps 30 --output <final path>
```

- `check` runs lint, runtime, layout, motion, contrast, and audio passes. Contrast failures are errors: apply the suggested color or adjust within the palette and re-run. If visible text reports zero contrast checks, convert `oklch()` colors to hex or `rgb()` and re-run. Do not bypass with `--no-contrast`.
- Look at the snapshot stills from every scene and from mid-transition before the full render. Fix overflow, collisions, low contrast, and any plain crossfade between two busy layouts (stagger it: old content out, then new content in).
- In an interactive session, offer `npx hyperframes preview` and give the localhost URL so the user can watch before the final render.

Then, per video:

**App Store videos**

1. Check the loop: extract the first and last frames and compare them.

   ```bash
   ffmpeg -y -i header.mp4 -frames:v 1 first.png
   ffmpeg -y -sseof -0.05 -i header.mp4 -frames:v 1 -update 1 last.png
   ```

2. Do not bake a poster frame into the file: these videos loop, and a foreign first frame would flash on every pass. Frame 0 is already the settled hero frame. Save it as `preview/<asset>-poster-<locale>.jpg` and tell the user to set that frame (timestamp 0.0 s) as the poster in App Store Connect.
3. Draw the safe area on the poster and on one frame from the middle of each scene, and look at them:

   ```bash
   python scripts/draw_safe_area.py storify/preview/header-video-frame-<n>.png --profile apple-product-page-header -o storify/preview/header-video-safe-area-<n>.jpg
   ```

**Google Play intro video**

1. Pick the poster: the strongest settled frame (text fully in, not mid-transition) with the app on screen.

   ```bash
   ffmpeg -ss <t> -i preview-video.mp4 -frames:v 1 -q:v 2 thumbnail.jpg
   ```

2. Bake it as frame 0 so every thumbnail grabber shows it. This replaces only the first frame; duration and audio stay the same.

   ```bash
   ffmpeg -y -i preview-video.mp4 -i thumbnail.jpg \
     -filter_complex "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]" \
     -map "[v]" -map "0:a?" -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p \
     -c:a copy -movflags +faststart preview-video.poster.mp4 \
     && mv preview-video.poster.mp4 preview-video.mp4
   ```

3. Keep `thumbnail.jpg` beside the video as the custom YouTube thumbnail.
4. Write `youtube-upload.md` beside the video: a title (the app name and the main keyword phrase, no promotional wording), a description (the short description, then the music credit when a bundled track is used), the required settings (public or unlisted, ads off, not age-restricted, embedding allowed, not made for kids unless the app is), captions to add when the video has copy that carries meaning, and where to paste the URL (Play Console → Store listing → Preview video; also `video_url` in `listing.json`).

**YouTube, TikTok, Instagram, and LinkedIn videos**

1. Look at one frame from the middle of every scene with the platform's interface in mind: nothing essential in the top 14%, the bottom 35%, or the outer 6% of a vertical canvas.
2. Save the strongest settled frame as `thumbnail.jpg` beside the video (YouTube and LinkedIn take a custom thumbnail; TikTok and Instagram let the user pick a cover frame, so give the timestamp). Do not bake it into frame 0 of a video that loops.
3. Write `post.md` beside the video, as described under the platform rules.
4. Validate with the platform's profile, for example `--profile tiktok-video --expect-duration 15`.

**Validate every video**

```bash
python scripts/validate_store_video.py storify/app-store/header-video/<locale> --profile apple-product-page-header-video --expect-duration <seconds>
python scripts/validate_store_video.py storify/app-store/search-results-video/<locale> --profile apple-search-results-video --expect-duration <seconds>
python scripts/validate_store_video.py storify/google-play/preview-video/<locale> --profile google-play-preview-video-landscape --expect-duration <seconds>
```

It checks the container, codec, pixel format, exact dimensions, frame rate, and duration against the profile, and the duration against the length the user chose.

## Review checklist

- [ ] Each video's length equals the length the user chose, within half a second, and is inside the store's range.
- [ ] Every screen shown is a rendered image from `screens/`, undistorted, on the device body that matches the store.
- [ ] Every transition between screens follows a route the code has. No invented interaction.
- [ ] Every line of copy is in the evidence table and holds long enough to read.
- [ ] Watched once with the sound off: it still makes sense.
- [ ] App Store: subject and text inside the art safe area in every scene; the loop cut is invisible; frame 0 is a finished frame; name, icon, and subtitle are not repeated.
- [ ] Google Play: the app is on screen within the first 10 s; at least 80% of the running time shows the app; nothing essential after 30 s; no hand or finger; no call to action, price, promotion, ranking, or rating; no black bars.
- [ ] Social and ad videos: the hook and the app are in the first 3 s; text and subject are clear of the platform interface on vertical canvases; at most one call to action, on the last scene; `post.md` written.
- [ ] No video is longer than 60 s.
- [ ] Voice-over, when chosen: speech starts where `narration.json` says; every narrated line is captioned or matched by on-screen copy; `voiceover-status.md` says `made` or `skipped` and why.
- [ ] Music credit written where the licence requires it, or the video is silent.
- [ ] `hyperframes check` passed and `validate_store_video.py` passed for every file.

## Failure handling

- **Node older than 22.19, or no FFmpeg:** tell the user the exact requirement and ask before installing anything. Without it, deliver the plan and storyboard only.
- **`npx hyperframes` cannot be downloaded** (offline, registry blocked): same as above. Do not fall back to screen-recording a simulator.
- **A 3840-pixel render is too slow or runs out of memory:** render with fewer workers (`--workers 2`). For the search results video only, Apple also accepts 1920 × 1280: rebuild at that size with the safe area halved (1084 × 515 at x 418, y 382.5) and record the change in the device matrix.
- **The flow needs a screen that was not rendered:** render it from code now if the replicas still exist; otherwise choose another beat.
- **The user wants an App Store app preview:** explain that it must be captured footage of the real app, and that Storify makes the header and search results videos instead.
- **ElevenLabs is not connected, not authorized, out of credits, or a line fails:** make the video without voice-over, record why in `voiceover-status.md`, and tell the user to fix the connection and run `/storify:generate-video` again. Never stop the run for it.
- **The user wants a video longer than 60 s:** say that 60 s is the longest Storify makes and ask again.
- **The user wants the Google Play video uploaded:** Storify does not upload. Give them `youtube-upload.md`.
