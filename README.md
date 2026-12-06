# Storify — App Store & Google Play screenshots, header and search result images, feature graphic, and ASO listing generator for Claude Code

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-2.3.0-informational)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2)

<p align="center">
  <a href="docs/media/storify-overview.mp4">
    <img src="docs/media/storify-overview.gif" alt="A 30-second tour of Storify: one prompt, screens rendered from code, every device family, the screenshot campaign, store graphics and videos, ASO and listing text, and validation" width="800" />
  </a>
  <br />
  <sub>Everything one prompt produces, in 30 seconds. <a href="docs/media/storify-overview.mp4">Watch the full-quality video with sound</a>.</sub>
</p>

**Storify is a Claude Code plugin that turns your app's codebase into a complete store listing for the Apple App Store and Google Play, without running the app:** screenshots for every device family (iPhone, iPhone Duo, iPad, Android phones, tablets, foldables), the App Store product page header and search results images, the Google Play feature graphic, store videos (App Store header and search results videos of 5–30 seconds and the Google Play intro video, at the length you choose), and the ASO package: competitor study, keyword research, name, subtitle, keyword field, descriptions, tags, and a checklist of every required and optional item.

It also includes `/storify:generate-video`, a standalone command that makes a promo video of up to 60 seconds for the App Store, Google Play, YouTube ads, TikTok, Instagram, or LinkedIn, with an optional synced ElevenLabs voice-over.

Open your app repository in Claude Code, say *"storify the codebase"*, and Storify will read the UI code, rebuild each screen as a temporary HTML replica, render it in a headless browser, study your competitors and the keywords people search for, write the listing text, design a screenshot campaign and feature graphic around your brand, export every size you choose, validate the files and the text against the store rules, and delete the temporary code.

There is no simulator, emulator, device, Xcode, Android Studio, or app build involved. That makes it work for any codebase (SwiftUI, UIKit, Jetpack Compose, Android XML, Flutter, React Native, Expo, .NET MAUI, Kotlin Multiplatform, and others) on any machine with Python and a Chromium-based browser.

## Contents

- [Quick start](#quick-start)
- [What Storify does](#what-storify-does)
- [How screens are made](#how-screens-are-made)
- [What you get](#what-you-get)
- [Example prompts](#example-prompts)
- [Supported stores and devices](#supported-stores-and-devices)
- [Requirements](#requirements)
- [Validate screenshots yourself](#validate-screenshots-yourself)
- [Principles](#principles)
- [FAQ](#faq)
- [Updating and uninstalling](#updating-and-uninstalling)
- [Contributing](#contributing)
- [License](#license)

## Quick start

**1. Install the plugin**

```bash
claude plugin marketplace add techtory-io/storify
```

```bash
claude plugin install storify@storify-marketplace
```

**2. Install the one Python dependency** (used to flatten, validate, and preview the exports)

```bash
python -m pip install Pillow
```

**3. Open your app's repository in Claude Code and run**

```text
/storify:storify the codebase
```

Plain language works too:

```text
Let's storify the codebase.
```

Storify writes everything to `storify/` in your project.

## What Storify does

| Step | What happens |
| --- | --- |
| 1. Understand | Reads manifests, navigation, screens, strings, and theme files to find the features your app really ships. |
| 2. Ask you | Runs a short creative interview: device style (realistic 3D phone, flat frame, or frameless), visual mood, background, how many 45° showcase frames, and whether the app has been featured or has a rating worth showing, and which devices to cover: Android tablets (7-inch, 10-inch), Chromebook, foldables, iPhone large display, iPhone Duo, iPad. |
| 3. Research and write the listing | Studies 5–8 real competitors on both stores, builds a scored keyword table, screens out competitor brands and trademarks, and writes the App Store name, subtitle, keyword field, promotional text, and description and the Google Play title, short and full description, and tag proposals. |
| 4. Plan the story | Picks 5–7 frames that each make one point, and writes short, benefit-led headlines using the terms people search for, backed by evidence in the code. Sets a strict visual hierarchy: one dominant headline, the screen as proof, one supporting line. |
| 5. Rebuild screens | Translates each screen's code (layout, tokens, strings, assets, demo data) into a temporary HTML/CSS/JS replica and renders it at device resolution in a headless browser. |
| 6. Art direct | Designs the App Store product page header (3840×1646) and search results image (3840×2560), keeping the subject inside Apple's art safe areas, and the Google Play feature graphic (1024×500), and composes each frame in editable HTML/CSS/SVG using your app's own colors, fonts, and logo, plus showcase frames for every store and device with screens on devices tilted 45° and blurred pieces of your app's own UI floating in the background. |
| 7. Export | Renders each device family at exact pixel dimensions, flattened with no alpha channel. |
| 7b. Videos (optional) | Asks which store videos you want and how long each should be, storyboards them from the same rendered screens, builds each as an HTML composition with [Hyperframes](https://hyperframes.heygen.com/), and renders the App Store header and search results videos (5–30 s loops) and the Google Play intro video (30 s by default), with a thumbnail and a YouTube upload sheet. |
| 8. Validate | Checks every file against a named store/device profile, checks the listing text against character limits and metadata-policy patterns, and builds a contact sheet for review. |
| 9. Clean up | Deletes the temporary replica code. Your app's source is never touched. |

## How screens are made

1. Storify reads a screen's component tree, theme tokens, localized strings, and assets, and resolves every value to a literal.
2. It writes a self-contained HTML replica at the device's logical size (for example 402×874 for an iPhone), loading your real fonts, icons, and images straight from the repository.
3. `render_html.py` renders it at the device scale factor (3× gives 1206×2622) by driving a headless Chromium browser over the DevTools protocol, using only the Python standard library.
4. Storify compares the image with the code against a fidelity checklist and fixes differences.
5. The rendered screens are placed into the store compositions, and the replica code is deleted.

Demo content comes from fixtures, previews, and mock data already in your repository. Where there is none, Storify writes neutral sample content that fits your data model and lists it in the evidence map.

## What you get

```text
storify/
├── creative-brief.md        # app summary, brand references, screenshot sequence
├── listing/
│   ├── aso-research.md      # competitors, scored keyword table, dropped terms, test plan
│   ├── listing.json         # every text field, machine-checked
│   ├── app-store-<locale>.md      # name, subtitle, keywords, promo text, description
│   ├── google-play-<locale>.md    # title, short + full description, category, tags
│   └── submission-checklist.md    # every required and optional item, with status
├── device-matrix.md         # each store/device target and its exact dimensions
├── evidence-map.md          # every headline and screen traced to source files, plus approximations
├── alt-text.md              # alt text for each screenshot
├── validation-report.md     # pass/fail per device profile
├── screens/                 # app screens rendered from code, at device resolution
├── source/                  # editable HTML/CSS/SVG store compositions and the showcase kit
├── preview/contact-sheet.jpg
├── app-store/header/<locale>/header.png                  # product page header
├── app-store/search-results/<locale>/search-result.png   # search results image
├── app-store/header-video/<locale>/header.mp4            # when chosen: 5–30 s loop
├── app-store/search-results-video/<locale>/search-result.mp4
├── app-store/iphone/<locale>/01-hero.png, 02-...png
├── app-store/iphone-duo-outer/, iphone-duo-inner/, ipad-13/   # when chosen
├── google-play/feature-graphic/<locale>/feature-graphic.png
├── google-play/preview-video/<locale>/preview-video.mp4, thumbnail.jpg, youtube-upload.md   # when chosen
├── video/                   # plan, storyboards, briefs, and the editable Hyperframes projects
├── social/youtube/, tiktok/, instagram/, linkedin/   # from /storify:generate-video: the video and post.md
├── google-play/phone/<locale>/01-hero.png, 02-...png
└── google-play/tablet-7/, tablet-10/, foldable/               # when chosen
```

Each store/device/locale folder contains the story frames and its own showcase frames: an opening hero with one device tilted 45°, and a multi-screen frame, by default.

### Listing text and ASO

Storify fetches real competitor listings from both stores for your launch countries, then builds a keyword table scored on relevance, demand evidence, and competition. It does not invent search volumes: without data from an ASO tool, demand is described as inferred, and you can hand it an export from your own tool for real figures. Competitor brand names and third-party trademarks are never used in any field, including Apple's hidden keyword field, because both stores prohibit it. The trademark check is a screening step, not legal advice.

### Devices

Storify asks which devices you want before it designs anything, and tells you what your code supports. iPhone medium display is always produced because Apple requires it. Tablets, Chromebook, foldables, iPhone large display, iPhone Duo (outer and inner display), and iPad are produced when you choose them or when the store requires them for your app. Each size is rendered from the layout your code defines for that width, never from a stretched phone image.

### Store videos

Storify asks which videos you want and how long each should be, then makes them from the same rendered screens as the screenshots:

| Video | Canvas (px) | Length | Notes |
| --- | --- | --- | --- |
| App Store product page header | 3840×1646 | 5–30 s, you choose (15 s suggested) | Loops, muted by default, subject kept inside Apple's art safe area |
| App Store search results | 3840×2560 | 5–30 s, you choose | Loops, always muted |
| Google Play intro (preview) video | 1920×1080, or 1080×1920 | you choose (30 s suggested) | Uploaded by you to YouTube; the first 30 s autoplay muted |

The method is the one the [brag](https://github.com/latent-spaces/brag) skill uses for launch videos: a plan and storyboard, a composition brief, a [Hyperframes](https://hyperframes.heygen.com/) HTML composition, a `hyperframes check` gate, a local render, and a poster frame. Every scene shows your real screens, every transition follows a route your code has, and nothing is uploaded for you. Videos are silent on the App Store by default; the Google Play video can use a bundled track (credit required), your own track, or no sound.

Storify does not make App Store app previews (the 15–30 s per-device videos): Apple requires those to be captured from the running app.

### Generate a video on its own

`/storify:generate-video` is a standalone command that turns the repository into a video without the rest of the listing:

```text
/storify:generate-video
```

It asks what the video is for and suggests a length for that purpose. No video is longer than 60 seconds.

| Purpose | Canvas (px) | Suggested length | You can choose |
| --- | --- | --- | --- |
| App Store (header or search results) | 3840×1646, 3840×2560 | 15 s | 5–30 s |
| Google Play intro video | 1920×1080, or 1080×1920 | 30 s | 10–60 s |
| YouTube ads (in-stream, Shorts, bumper) | 1920×1080, or 1080×1920 | 15 s (6 s for a bumper) | 5–60 s |
| TikTok | 1080×1920 | 15 s | 5–60 s |
| Instagram (Reel or Story, feed) | 1080×1920, or 1080×1350 | 15 s | 5–60 s |
| LinkedIn | 1920×1080, 1080×1080, or 1080×1350 | 30 s | 5–60 s |

Store videos follow the store rules above. Videos for YouTube, TikTok, Instagram, and LinkedIn open with the app in the first three seconds, keep text clear of each platform's interface, may end on one call to action, and come with a `post.md` (caption, hashtags, music credit). Nothing is uploaded or posted for you. The platform limits are a baseline; check the platform's current specification before a paid campaign.

### Voice-over with ElevenLabs

Any video except the App Store ones (which play muted) can have a spoken voice-over. Storify asks whether you want one and whether the [ElevenLabs MCP server](https://elevenlabs.io/docs/eleven-api/resources/mcp-server) is connected to your Claude session, then checks the connection itself.

The voice stays in sync because the video is cut to it: Storify writes one line per scene, generates one clip per line with your ElevenLabs voice, measures the clips, and gives each scene exactly the time its line needs (`scripts/build_narration_timing.py`). Each spoken line is also shown as a caption, since feeds and store listings start muted. Generating the voice uses your ElevenLabs credits, so Storify shows you the script first.

If ElevenLabs is not connected, not authorized, or fails part-way, the run does not stop: you get the video without voice-over and a note saying what to fix. After fixing the connection, run `/storify:generate-video` again; it reuses the plan and the rendered screens and makes a new video with the voice.

### Featured badges and ratings

Storify cannot see your store listing, so it asks. If the app has been featured or you want the rating shown, give the exact wording and figures and Storify prints them as supplied. It never estimates them. They go in the App Store set only by default, because Google Play's policy does not allow awards, rankings, ratings, testimonials, or download counts in screenshots.


## Example prompts

```text
/storify:storify this Expo app for the App Store and Google Play
```

```text
Storify this app. We were App of the Day in March and we're at 4.8 stars, show that.
```

```text
Storify this app with the full listing: keywords, description, tags, feature graphic, phone and tablet screenshots.
```

```text
Do the ASO for this app. Study the competitors and write the App Store name, subtitle, and keywords.
```

```text
Add iPhone Duo and iPad screenshots to the set.
```

```text
/storify:generate-video a 15-second TikTok video with a voice-over
```

```text
Refresh the Play Store screenshots using the new onboarding and dashboard.
```

```text
Make localized iPhone screenshots in English and Swedish.
```

```text
Audit these store screenshots and fix the dimensions, typography, and sequence.
```

## Supported stores and devices

Storify ships with these validation profiles. Run `--list-profiles` (see [below](#validate-screenshots-yourself)) for the live list.

| Store | Device family | Export size (px) | Count |
| --- | --- | --- | --- |
| App Store | iPhone, medium display (required) | 1206×2622 or 1179×2556 | 1–10 |
| App Store | iPhone, large display | 1320×2868, 1290×2796, or 1260×2736 | 1–10 |
| App Store | iPhone Duo, outer display | 1398×2034 | 1–10 |
| App Store | iPhone Duo, inner display | 2007×2853 | 1–10 |
| App Store | iPad 13-inch | 2064×2752 or 2048×2732 | 1–10 |
| App Store | iPad 11-inch | 1668×2420 and four other accepted sizes | 1–10 |
| App Store | Product page header (optional, iOS 27+) | 3840×1646, PNG | 1 |
| App Store | Search results image (optional, iOS 27+) | 3840×2560, 3:2 | 1 |
| App Store | Universal creative asset (instead of the two above) | 5244×2950, PNG | 1 |
| Google Play | Feature graphic (required) | 1024×500 | 1 |
| Google Play | Phone | 1080×1920 | 2–8 |
| Google Play | 7-inch tablet | 1080×1920 | 4–8 |
| Google Play | 10-inch tablet / Chromebook | 1440×2560 | 4–8 |
| Google Play | Foldable, inner square | 1600×1600 | 1–8 |
| Google Play | Foldable, inner wide | 1920×1440 | 1–8 |
| Google Play | Foldable, outer | 1200×1920 | 1–8 |
| Google Play | Wear OS | 512×512 | 1–8 |
| Google Play | Android TV banner | 1280×720 | 1 |

Landscape profiles exist for every iPhone and iPad family and for Google Play phone and tablets. Apple requires the iPhone Duo sizes from April 2027 for apps built with the iOS 27.1 SDK or later. Google Play files are limited to 8 MB each.

Apple sizes are official accepted resolutions; for the search results image Apple accepts 3:2 from 1920×1280 to 3840×2560 and Storify exports the largest. The header, search results, and universal images each have an art safe area that the validator reports and `draw_safe_area.py` draws for review. Google Play sizes are canvases chosen to fit Google's allowed ranges, since Google does not mandate one exact resolution per device.

These profiles are baselines last checked on 2026-12-06. Store rules change, so Storify re-checks the official pages before each production export:

- [Apple screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)
- [Apple creative assets specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications) (header and search results)
- [Google Play preview asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151)

Video profiles (`validate_store_video.py --list-profiles`): `apple-product-page-header-video`, `apple-search-results-video`, `google-play-preview-video-landscape`, `google-play-preview-video-portrait`, `youtube-ad-landscape`, `youtube-ad-vertical`, `tiktok-video`, `instagram-reel`, `instagram-feed-video`, `linkedin-video-landscape`, `linkedin-video-square`, `linkedin-video-vertical`.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Python 3 with [Pillow](https://pypi.org/project/pillow/)
- Any Chromium-based browser: Chrome, Edge, Brave, or Chromium. If none is installed, `npx playwright install chromium` downloads a private copy.

That is the whole list for screenshots, graphics, and listing text. You do not need Xcode, Android Studio, an SDK, a simulator, an emulator, a device, Node.js, or a working build of your app.

The optional videos (in `/storify` and `/storify:generate-video`) also need:

- Node.js 22.19 or later
- [FFmpeg](https://ffmpeg.org/) on `PATH`
- The Hyperframes CLI, which `npx hyperframes` downloads on first use (check it with `npx hyperframes doctor`)

If these are missing, Storify still delivers everything else, plus the video plan and storyboards.

A voice-over also needs an ElevenLabs account and its MCP server connected to Claude Code. Without it the video is made without voice-over.

## Validate screenshots yourself

The renderer, validator, and contact-sheet scripts work on their own, with or without Claude. From this repository:

```bash
python skills/storify/scripts/render_html.py --check
```

```bash
python skills/storify/scripts/render_html.py frame.html -o 01-home.png --width 1206 --height 2622
```

```bash
python skills/storify/scripts/validate_store_screenshots.py --list-profiles
```

```bash
python skills/storify/scripts/validate_store_screenshots.py path/to/screenshots --profile apple-iphone-required-portrait
```

```bash
python skills/storify/scripts/make_contact_sheet.py path/to/screenshots --output contact-sheet.jpg --columns 3
```

```bash
python skills/storify/scripts/draw_safe_area.py path/to/header.png --profile apple-product-page-header -o header-safe-area.jpg
```

The validator checks image count, exact pixel dimensions, file type, file size, and that no image has an alpha channel. `draw_safe_area.py` writes a review copy of an App Store header, search results, or universal image with Apple's art safe area outlined.

```bash
python skills/storify/scripts/validate_listing.py path/to/listing.json
```

The listing checker needs no dependencies. It checks every field against the store character limits and flags wasted or repeated App Store keywords, wording Google's metadata policy excludes, emoji in titles, keyword stuffing, and more than five tags.

## Principles

- **Replicate, never invent.** Every screen is a translation of your real code. Storify never adds a screen, control, chart, metric, or testimonial that the code does not contain.
- **Honest about the method.** The report says the screens were rendered from code and lists every approximation, so you can check them against the real app.
- **No unsupported claims.** Every headline must be backed by the code, the shipped UI, or something you provided. Ratings, awards, and user counts appear only when you supply the exact facts.
- **Honest research.** Competitor facts come from store pages fetched during the run. Search volumes and ranks are never made up, and other companies' brand names are never used as keywords.
- **Your brand, not a template.** Compositions are built from your app's actual palette, typography, and assets.
- **Your project stays safe.** Replica code lives in a temporary work folder and is deleted at the end. Storify does not modify app source, commit, change dependencies, touch production accounts, or upload to the stores without your permission.
- **No approval promises.** Storify checks the published technical requirements. Only Apple and Google decide what gets accepted.

## FAQ

**Does Storify upload screenshots to App Store Connect or Google Play Console?**
No. It produces the files, the listing text laid out for copy-paste, and a validation report. You upload them.

**Where do the keywords come from?**
From your app's own vocabulary, the titles and descriptions of the competitors that rank for your search phrases, and store search suggestions. Each term is kept only if a feature in your code makes it true. If Storify has no web access, it asks you for competitor names or an ASO-tool export and says so in the report.

**Does it make tablet screenshots?**
It asks. If your code has tablet or adaptive layouts, Storify recommends them and renders those layouts. If it has none, it tells you the tablet set would show the phone layout at tablet width and lets you decide.

**Does it make an App Store feature graphic?**
The App Store has no feature graphic, but since iOS 27 it has two similar optional images: the product page header and the search results image. Storify makes both (or one universal image for both places) and keeps the subject inside Apple's art safe areas. It also makes the video versions (5–30 seconds, at the length you choose) when you ask for them.

**Which frameworks are supported?**
Any project whose UI is defined in code: SwiftUI, UIKit, Jetpack Compose, Android XML, Flutter, React Native, Expo, .NET MAUI, Kotlin Multiplatform, Ionic, and others. Storify reads the code instead of running it, so the framework and language do not matter.

**Can it generate localized screenshots?**
Yes. Ask for the locales you want. Each locale is exported as its own set, and the in-app UI language is kept consistent with the overlay copy.

**Do I need a Mac, Xcode, or Android Studio?**
No. Nothing is built or run. iOS screenshots can be made on Windows or Linux; the only difference is that Apple's San Francisco font is not available there, so Storify uses the closest substitute and tells you.

**Are these real screenshots?**
They are faithful renders of your screens made from your source code, not captures from a device. Both stores require screenshots to show the actual app experience, so compare the `screens/` images with your app before you submit. If something differs, tell Storify what to fix, or give it a genuine screenshot of that screen to use instead.

**What can't be rebuilt from code?**
Screens whose content only exists at runtime: server-driven UI, remote web views, maps, camera views, and game scenes built by an engine. Storify picks another screen for that part of the story or asks you for one real screenshot. Apple's SF Symbols cannot be loaded in a browser either, so those icons are drawn as close matches and listed in the report.

**Can I still use real device captures?**
Yes. Drop genuine screenshots into the conversation or ask for device captures explicitly. Storify uses them in place of the rendered screens.

**Can I edit the designs afterwards?**
Yes. The editable HTML/CSS/SVG store compositions are in `storify/source/`. Only the temporary screen replicas are deleted; ask Storify to keep them if you want them too.

**Will it change my app's code?**
No. Storify only reads your code. Everything it writes goes under `storify/`.

## Updating and uninstalling

```bash
claude plugin update storify@storify-marketplace
```

```bash
claude plugin uninstall storify@storify-marketplace
```

## Contributing

Issues and pull requests are welcome at [techtory-io/storify](https://github.com/techtory-io/storify).

To test changes locally:

```bash
claude plugin validate .
```

```bash
claude --plugin-dir .
```

Then run `/storify:storify` in that session. When you change anything under `skills/storify/`, bump `version` in `.claude-plugin/plugin.json`.

## Credits

- Video method: the plan → brief → Hyperframes workflow follows the [brag](https://github.com/latent-spaces/brag) skill (MIT).
- Video rendering: [Hyperframes](https://hyperframes.heygen.com/).
- Bundled music: "Happy Beats / Business Moves" Vol. 10 and 11 by Sascha Ende, [ende.app](https://ende.app/en), CC BY 4.0. A video that uses a track must carry the credit "Music: Sascha Ende, ende.app (CC BY 4.0)".

## License

[MIT](LICENSE). The bundled music in `skills/storify/assets/music/` is licensed separately under CC BY 4.0; see the README in that folder.
