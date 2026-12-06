---
name: storify
description: Turns any app codebase into a complete, store-ready App Store and Google Play listing. It renders faithful replicas of the app's screens from the UI code in a headless browser and produces the screenshot campaign for every device family (iPhone, iPhone Duo, iPad, Android phone, tablets, foldables), the App Store product page header and search results images, the Google Play feature graphic, the store videos (App Store header and search results videos of 5 to 30 seconds, and the Google Play intro video), and the full ASO package (competitor study, keyword research, name, subtitle, keyword field, descriptions, tags, and a required/optional submission checklist). No simulator, emulator, device, app build, or human capture is needed, and the repository's language or framework does not matter. Invoke when the user says “storify the codebase”, “let’s storify this app”, runs /storify, or asks to create, redesign, generate, localize, or export app-store screenshots, a feature graphic, a store video, store listing text, keywords, or ASO directly from a repository.
user-invocable: true
---

# Storify

## Mission

Turn an existing app into a complete, high-converting store listing using its source code: the screenshot campaign for every device family the app supports, the App Store product page header and search results images, the Google Play feature graphic, the store videos, and the listing text and metadata, written from competitor and keyword research. Read the repository, understand each screen's UI, rebuild those screens as temporary HTML/CSS/JS replicas, render them to images in a headless browser, compose the store frames around them, and then delete the temporary replica code.

Work as an App Store Optimization lead would: the listing has to be found (the right keywords in the indexed fields) and chosen (icon, name, first three screenshots, description). Every asset and every line of copy serves one of those two.

This makes Storify independent of the app's toolchain. It does not build or run the app, and it does not need Xcode, Android Studio, a simulator, an emulator, a connected device, free disk space for SDKs, or a person to tap through screens. The optional store videos are animated from the same rendered screens and need Node.js and FFmpeg, nothing from the app's toolchain. It works the same for Swift/SwiftUI, UIKit, Kotlin/Jetpack Compose, Android XML, Flutter, React Native, Expo, .NET MAUI, Kotlin Multiplatform, Ionic, or anything else whose UI is described in code.

The goal is not to make generic device mockups. The goal is to make a potential user understand the app's strongest real benefits in a few seconds, while making the screenshot sequence visually distinctive and credible.

## Invocation

This skill is named **Storify**. In Claude Code, invoke it directly with `/storify` at the start of a message, followed by the task, for example: `/storify the codebase`. It should also recognize natural-language requests such as “Let’s storify this codebase” or “Storify the app”. When invoked, do the screenshot-production workflow in this file rather than merely explaining how to do it.

Script paths in this file (`scripts/...`) and reference paths (`references/...`) are relative to this skill's directory.

## Non-negotiable principles

1. **Replicate, never invent.** Every screen replica is a translation of real code: the same layout, components, strings, colors, fonts, icons, images, and states that the source defines. Never add a screen, control, chart, metric, testimonial, or capability that the code does not contain. A replica that looks better than the app but differs from it is a failure.
2. **Do not make unsupported claims.** Every headline and feature claim must be supported by the codebase, product copy, or user-provided evidence. Do not invent rankings, awards, ratings, health outcomes, financial results, user counts, guarantees, or performance claims. Featured badges, star ratings, review counts, download counts, and press quotes appear only when the user supplied the exact wording and figures in the creative interview (Phase 2), and only on stores whose rules allow them.
3. **Do not depend on the app's toolchain.** Do not build, install, or launch the app, and do not start a simulator or emulator, unless the user explicitly asks for device captures. The only runtime the still assets need is the bundled renderer (`scripts/render_html.py`), which needs Python 3 and any Chromium-based browser. The store videos, when the user chooses them, also need Node.js 22.19 or later, FFmpeg, and the Hyperframes CLI (`npx hyperframes`); ask before the first download.
4. **Replica code is temporary.** Write screen replicas only inside the Storify work folder, never into the app's source tree, and delete them once the screen images are rendered and reviewed.
5. **Research honestly.** Competitor facts come from store pages fetched in this run or from the user, never from memory. Never invent search volumes, ranks, difficulty scores, or conversion numbers; describe demand by the evidence observed. Never use another company's brand, app name, or trademark in any listing field, visible or hidden.
6. **Preserve brand DNA.** Use the app's actual palette, typography, logo, iconography, illustration style, and spacing. Improve presentation without replacing the identity with a generic gradient/template aesthetic.
7. **Make each frame earn its place.** Each screenshot should communicate one primary idea. The set should tell a deliberate story, not repeat the same feature with different captions.
8. **Design for the store surface.** Keep text readable at thumbnail size, keep important content away from crop-sensitive edges, and verify each platform's current specifications before export.
9. **Be honest about the method.** State in the delivery report that the screens are rendered from source code, list every approximation and substitution, and tell the user to compare them with the real app before submitting. Never describe them as device captures.
10. **Protect the project.** Do not modify app source files, commit changes, change the project's dependencies, access production accounts, or upload assets to stores without explicit permission.

## Default behavior

- Produce the full store package by default: screenshots, App Store header and search results images (when the App Store is in scope and the user did not decline them), Google Play feature graphic (when Google Play is in scope), ASO research, listing text, and the submission checklist. If the user asks for only one part ("just the screenshots", "just the description"), do that part and skip the rest.
- If the user asks for both stores, create a shared creative direction with separate platform exports.
- If the platform is not specified but the codebase clearly targets iOS and Android, prepare both Apple App Store and Google Play phone sets.
- If orientation is not specified, prefer portrait for consumer mobile apps. For landscape-first games, use the app's real primary gameplay orientation.
- Aim for 5–7 strong frames per phone set unless the product has fewer defensible stories or the user requests a different count.
- Use the user's requested language. Otherwise use the primary language already present in the app's store copy or localization files; do not silently translate product UI.
- Use the app's default appearance (light or dark) as the code defines it, unless the user asks for the other one and the code implements it.
- Ask which device families to produce in the interview (Phase 2); never add tablet, iPad, iPhone Duo, or foldable sets silently, and never skip one the store requires for the app's targets. When nobody can answer, select the minimum required device families for the app. Use a named profile from `references/store-dimension-profiles.json`. Record the exact pixel dimensions, selected device family, orientation, source URL, and date checked in the delivery report. Do not treat a generic aspect-ratio check as proof of exact-size compliance.
- If the user supplies genuine screenshots of the current app, use them: as the screen images for those screens when they are good enough, and as fidelity references for the replicas of the others.
- Always run the creative interview (Phase 2) before designing anything. Outside that interview, ask a question only when a missing choice blocks safe or correct work; otherwise infer a sensible default, state it in the brief, and proceed.
- Ask which store videos to make and how long each should be (Phase 2); never choose a video length silently when someone can be asked. Videos are made only when chosen and when the video tooling is available (Phase 0).
- Every store/device/locale set gets showcase frames with devices tilted 45° (Phase 6) in addition to the story frames, unless the user declines them in the interview.

## Workflow

### Phase 0 — Check the renderer

Run this once before any other work:

```bash
python scripts/render_html.py --check
```

It prints the browser it will use and whether Pillow is installed. If no browser is found, tell the user the two options the error names (install any Chromium-based browser, or `npx playwright install chromium`) and continue with Phases 1–4 while they decide. If Pillow is missing, ask before installing it (`python -m pip install Pillow`).

Also note whether the video tooling is present, so the interview can offer videos honestly: `node --version` (22.19 or later) and `ffmpeg -version`. Do not download anything yet; `npx hyperframes doctor` runs in Phase 7b after the user has chosen a video and agreed to the download.

### Phase 1 — Understand the repository

1. Identify the repository root and inspect the project. Read; do not build.
2. Read the relevant manifests and configuration: `package.json`, Expo config, `Info.plist`, `AndroidManifest.xml`, Gradle files, `pubspec.yaml`, `.csproj`, app routing/navigation, localization setup, design tokens, theme files, as applicable.
3. Identify the actual platform targets and UI framework. Do not assume React Native or Expo.
4. Map the key user journeys and candidate features to their implementation and visible UI. Inspect screen components, navigation, strings, icons, images, and relevant assets. Avoid treating an unused component or abandoned route as a shipped feature: confirm each screen is reachable from the navigation graph.
5. Extract the existing visual language: brand colors, typography, logo, illustration style, corner radii, shadows, backgrounds, and component patterns. Record the file each value came from.
6. Find the data each candidate screen displays: mock/fixture/seed files, preview providers (`#Preview`, `@Preview`, Storybook stories, widgetbook), default and empty states, sample JSON, test factories, and localization files. This is the replica's content source.
7. Look for existing genuine screenshots (store assets, README images, design exports, snapshot-test references). They are valuable fidelity references.
8. Never dump secrets into logs or deliverables. Ignore `.env` values, credentials, private keys, tokens, signing files, user databases, and production personal data.

Create `storify/creative-brief.md` using `references/creative-brief-template.md`, with:
- App name and one-sentence purpose.
- Audience and primary use case, only when evidenced by the repository or user.
- Platform, device, orientation, language, and assumed export dimensions.
- Brand palette and typography references, including file paths where useful.
- A feature-to-evidence table: proposed message, source screen/route, source file or asset, and proof that it exists in the shipped experience.
- The proposed screenshot sequence and the role of each frame.
- Any uncertainties.

### Phase 2 — Creative interview

The repository cannot tell you whether the app has been featured, what its rating is, or how bold the user wants the campaign to look. Ask before designing. Do this after Phase 1 so the questions can be specific to the app, and before writing any headline or composition.

Ask with the `AskUserQuestion` tool when it is available (at most four questions per call, so use one call per round); otherwise ask the same questions as one short numbered list and wait for the reply. Skip any question the user already answered in their request. Put the recommended option first.

**Round 1 — look**

1. **Device style.** Realistic 3D phone (recommended) / flat device frame / no frame, just the screen as a rounded card. Applies to story and showcase frames alike.
2. **Visual mood.** Bold and expressive / editorial and premium / product-led and technical / let Storify choose from the brand. See the directions in `references/design-playbook.md`.
3. **Showcase frames.** How many extra frames with screens on devices tilted 45°: two per set (recommended: an opening hero and a multi-screen frame) / one / three / none.
4. **Background.** Brand-color gradients / dark and dramatic / light and clean / let Storify choose. Blurred pieces of the app's own UI float in the background by default; mention that the user can turn them off.

**Round 2 — social proof**

5. **Featured.** Has the app been featured or awarded? No / featured by Apple or Google (for example App of the Day, Editors' Choice) / press mention or award / more than one.
6. **Ratings.** Should the rating be shown? No / star rating only / rating with number of ratings / rating with downloads or user count.
7. **Other proof.** (Multi-select.) A real user review quote / a press quote / a headline number such as users or countries / none.

**Round 3 — devices and listing** (a third call, and a fourth when more than four questions remain; skip what the request or the code already settled)

8. **Stores and locales**, only when the request did not settle them.
9. **Android large screens.** (Ask whenever Google Play is in scope, even if the app is phone-first, because Google Play shows phone apps on tablets and ranks large-screen quality.) Phone only / phone + 7-inch and 10-inch tablets (recommended when the code has any tablet or adaptive layout) / tablets + Chromebook / tablets + foldables. Say what Phase 1 found: whether the code has layouts for those sizes. If it has none, tell the user that tablet screenshots would show the phone layout as the code renders it at that width, and let them decide.
10. **Apple devices.** (Multi-select.) iPhone medium display, which is required, is always produced. Offer: iPhone large display / iPhone Duo outer and inner displays (required from April 2027 for apps built with the iOS 27.1 SDK or later, and shown with a badge on the product page when supplied earlier) / iPad 13-inch (required when the app runs on iPad; say whether it does) / iPad 11-inch. Recommend the ones the app's targets make required, plus iPhone Duo when the code has adaptive layouts.
11. **App Store header and search result.** (Ask whenever the App Store is in scope.) Apple's two optional creative assets for iOS 27 and iPadOS 27 or later: the image at the top of the product page and the image shown with the app in search results. Both, as two dedicated images (recommended) / one universal image used in both places / header only / neither.
12. **Listing and ASO.** Full package (recommended: competitor study, keywords, all listing text, header and search result images, feature graphic, checklist) / listing text without web research / screenshots and graphics only. Then ask for what cannot be found in code: the launch countries, three to five competitors the user already knows (optional), any existing listing URL, an ASO-tool keyword export if they have one, and the support, marketing, and privacy-policy URLs.

**Round 4 — store videos** (ask whenever the user did not rule videos out; one call)

13. **Which videos.** (Multi-select; offer only the stores in scope.) App Store product page header video / App Store search results video / Google Play intro video / none. Say what each is: the two App Store videos replace the still header and search results images for people on iOS 27 or iPadOS 27 or later, loop, and play muted; the Google Play intro video is uploaded to the user's YouTube channel and its first 30 seconds autoplay muted on the listing. Say what Phase 0 found about Node.js and FFmpeg.
14. **App Store video length.** (When an App Store video was chosen.) Apple accepts 5 to 30 seconds. 15 seconds (recommended) / 8 seconds, a short loop / 20 seconds / 30 seconds, the maximum. Accept any whole number from 5 to 30 typed as another answer, and a different length for the header and the search results video if the user wants one; reject anything outside 5–30 and ask again.
15. **Google Play intro video length.** (When it was chosen.) 30 seconds (recommended: all of it autoplays) / 20 seconds / 45 seconds / 60 seconds. Accept another length from 10 to 60 seconds, which is the longest video Storify makes; say that only the first 30 seconds autoplay. Ask landscape or portrait only when the app is portrait-only; otherwise use landscape.
16. **Sound.** Both stores start videos muted. Silent on the App Store and bundled music on Google Play (recommended) / bundled music everywhere / my own track / silent everywhere. Say that the bundled tracks are CC BY 4.0 and need the credit "Music: Sascha Ende, ende.app (CC BY 4.0)" wherever the video is published, which the YouTube description can carry and the App Store placements cannot.
17. **Voice-over.** (When the Google Play intro video was chosen.) No voice-over (recommended: the listing plays it muted) / a spoken voice-over made with ElevenLabs. If yes, ask whether the ElevenLabs MCP server is connected in this session and which voice to use, then verify the connection yourself as `references/video-playbook.md` describes. App Store videos never get a voice-over: they play muted.

**Follow up for facts.** For every "yes" in round 2, ask for the exact text and figures and where they come from: the precise accolade wording and year, the rating to one decimal and which store and country it is from, the count as it should be printed, the quote verbatim with its attribution. Offer to read them from the public store listing if the user gives the URL. Never estimate, round up, or fill in a figure yourself. If the user cannot supply a fact, leave that element out and say so.

**Apply the store rules to the answers.**
- **Apple App Store:** badges, ratings, and quotes may be used when they are true and current. Use plain text and the kit's neutral laurel; never reproduce Apple's own award artwork, the Apple logo, or store badges.
- **Google Play:** the Metadata policy and preview-asset guidance do not allow screenshots that show or suggest store performance, rankings, awards, accolades, user testimonials, ratings, download counts, or price and promotion wording. Leave every social-proof element out of the Google Play sets by default, tell the user why, and replace it with a benefit headline. Add them to Google Play only if the user insists after hearing this, and record the policy risk in the delivery report.
- Google also discourages device imagery in Play screenshots. If the user chose a device style, use it on both stores and note this in the report; if they left it to you, use the 3D device for Apple story frames and the frameless card for Google Play story frames. Showcase frames use a device body on both stores (the user's chosen style, or 3D when they left it to you).

**When nobody can answer** (non-interactive run, or the user says to just proceed): use realistic 3D device, mood chosen from the brand, two showcase frames, brand-gradient background with floating app elements, no social proof, the device families the stores require for the app's targets plus any others the code has dedicated layouts for, the App Store header and search results images as two dedicated images, and the full listing package. For videos, when the request asked for them or for the complete package and the video tooling is present: the App Store header and search results videos at 15 seconds each, silent, and the Google Play intro video at 30 seconds, landscape, with bundled music and no voice-over; otherwise no video. Record that these were defaults, including each length.

Write the answers into the "Creative choices" section of `creative-brief.md`, with the source of every social-proof fact and the chosen videos with the length of each in seconds.

### Phase 3 — ASO research and store listing

Read `references/aso-playbook.md` and `references/store-listing-template.md`. Do this before the screenshot story, because the keywords chosen here drive the screenshot headlines.

1. **Study the competitors.** Search both stores for the app's seed phrases in each launch country, pick 5–8 real competitors (plus any the user named), and record their titles, subtitles or short descriptions, ratings, screenshot messages, repeated terms, and review complaints. Use the public endpoints in the playbook with whatever web tool is available (web fetch, web search, or `curl`). Send only generic search phrases, never the user's unreleased name or details. If the web is unavailable, say so, ask the user for competitor names or URLs, and mark the study as not performed rather than writing from memory.
2. **Research keywords.** Build the candidate list, score each term on relevance, demand signal, competition, and evidence in the app, and choose where each one goes. Demand is described by observed evidence (search suggestions, competitor usage, the user's tool export), not by invented numbers.
3. **Filter every term** through the legal and policy list in the playbook: no competitor or third-party brand names, no trademarks the developer does not own, no licensed names, no banned promotional wording. Screen doubtful terms against the trademark databases for the launch markets, record what was checked, and flag what remains uncertain for the user. State that this is a screening step, not legal advice.
4. **Write the listing** for each store and locale: App Store name, subtitle, keyword field, promotional text, description, What's New, categories; Google Play title, short description, full description, category, up to five tag proposals, release notes, alt text. Follow the field rules in the playbook. Every claim must be in the feature evidence table from Phase 1.
5. **Add the optional items that raise conversion** when they apply: in-app event text, custom product page or custom store listing ideas, a video shot list (only when no store video was chosen; chosen videos get a full storyboard in Phase 7b), and a post-launch test plan.
6. **Review what the code says about the rest of the listing:** the icon at small size against the competitors' icons, permissions and SDKs that will appear in the privacy label or Data safety form, whether a review prompt exists, bundle size. Report findings; do not change the app.
7. **Write the files** in `storify/listing/` as the template describes, then check them:

   ```bash
   python scripts/validate_listing.py storify/listing/listing.json
   ```

   Fix every failure and every warning that is not a deliberate choice, and re-run.
8. **Build `submission-checklist.md`:** every required and optional item for each store, marked ready, needed from you, not applicable, or recommended.

Show the user the proposed name/title, subtitle/short description, and keyword set before moving on when the session is interactive; these are the hardest things to change after launch.

### Phase 4 — Build the screenshot story

Create a sequence that has a clear beginning, middle, and end. A useful default narrative is:

1. **Hook:** the clearest real value proposition.
2. **Core experience:** the app's most recognizable or useful screen.
3. **Key workflow:** how the user accomplishes something.
4. **Differentiator:** a real feature that makes the app distinct.
5. **Depth or personalization:** another meaningful capability, if it exists.
6. **Confidence or continuity:** a real progress, organization, or support feature, if relevant.
7. **Close:** reinforce the product's overall value without repeating the opening.

For games, prioritize real gameplay, mechanics, progression, world, characters, and modes over generic feature copy. For utility or productivity apps, show the task and its payoff. For health, finance, or other sensitive categories, use careful factual wording and do not imply diagnosis, guaranteed outcomes, or individualized advice unless the product and applicable rules clearly support it.

Then plan the showcase frames chosen in the interview (see Phase 6 for what they are): decide which screens each one shows and where it sits in the sequence. The opening hero normally becomes frame 1, because it is the thumbnail most people see. Story frames plus showcase frames must fit the store limit: 10 per device size on the App Store, 8 on Google Play.

Read `references/hierarchy-and-copy.md` before writing any copy. Then, for each frame:

1. Take the search terms from the Phase 3 keyword table (when the listing phase was skipped, collect them from the app's own store description, keyword metadata, onboarding copy, and feature names). List them in the brief and assign the most important one to frame 1 and one distinct term to each later frame. The first three frames appear in search results, so they carry the three most valuable terms and the three strongest benefits.
2. Write the headline: two to five words, leading with a verb or outcome, benefit before feature, specific, containing that frame's term naturally. Write two or three options and pick the one that is clearest at a glance.
3. Add a supporting line only if it adds a fact. Decide the one word or number that gets the accent color.
4. Remove calls to action, price or promotion words, and empty superlatives; they are not allowed on Google Play and weaken the frame everywhere.
5. Record the reading order for the frame (headline, screen, supporting line, small proof) in the sequence table.

Never put a paragraph over the UI.

### Phase 5 — Rebuild the screens from code and render them

Read `references/screen-reconstruction.md` before starting this phase. It has the viewport table, the framework-to-CSS translation rules, and the fidelity checklist.

1. **Create the work folder** `storify/.storify-work/`. All temporary replica code lives here and nowhere else.
2. **For each screen in the sequence, read all of its code**, not just the top-level file: the screen component, every child component it renders, the theme/tokens it references, its strings in the target locale, and the data source it reads. Resolve every value to a literal (a color hex, a point size, a font weight, a string) before writing any HTML.
3. **Choose the state to show** from states the code actually produces: a populated list, a completed onboarding step, a selected tab. Fill it with the repository's own demo content where it exists. Where it does not, write neutral, realistic, non-personal demo content that fits the data model exactly (same fields, formats, units, and limits) and list it in the evidence map as synthetic.
4. **Write one self-contained replica per screen** as `.storify-work/screens/<nn>-<name>.html`, using plain HTML/CSS and, only where needed, a little JS (for example to draw a chart from the demo data). Reference the app's real image, icon, and font files by relative path to the repository; do not copy or re-draw them. Size the page to the device's logical viewport from the reference table so that points/dp map 1:1 to CSS pixels.
5. **Render every replica at device resolution** with one manifest:

   ```bash
   python scripts/render_html.py --manifest storify/.storify-work/screens/jobs.json
   ```

   Each job gives the logical viewport and the device scale factor, for example `{"html": "01-home.html", "output": "../../screens/iphone/en/01-home.png", "width": 402, "height": 874, "scale": 3}`. Fix every warning the renderer prints (missing asset, failed font, script error, unintended overflow) and re-render.
6. **Review each rendered screen against the code.** Open the PNG and go through the fidelity checklist element by element with the source open. Compare with any genuine screenshot you found. Iterate until nothing in the image contradicts the code.
7. **Render every required variant** as its own replica pass: each locale (using that locale's real strings, including right-to-left layout where the app supports it), each device family (using the layout the code defines for that size class, not a stretched phone layout), and each orientation.
8. **Render the extra states the videos need.** When a store video was chosen, read the flow in `references/video-playbook.md` (Step 1) now and render every additional state its storyboard will show: the screen before and after an action, a taller render of a scrolling screen, the next screen in a route. The replicas are deleted in Phase 9, so a state not rendered now cannot be shown later. Save them under `screens/<family>/<locale>/video/`.
9. **Note the components worth floating.** While the replicas still exist, record for each screen the position and size of three or four distinctive components (as percent of the viewport) and their corner radii in `evidence-map.md`. Phase 6 crops these from the rendered screens for the floating background elements.
10. **Log every approximation** in `evidence-map.md`: substituted fonts or icons, native controls drawn by hand, synthetic data, states assumed, and anything the code computes at runtime that could not be determined statically.

The rendered images in `storify/screens/` are the screen evidence for Phase 6. The replica HTML is deleted in Phase 9.

### Phase 6 — Art direct and compose

Read `references/design-playbook.md` and `references/showcase-kit.md`. Use the rendered screen as the central proof of the feature. Create a distinct visual system around it using the brand's visual language and the choices from the creative interview.

Set the hierarchy before decorating. Every frame has one headline that is by far the largest and highest-contrast text, the device as the largest object, at most one supporting line at about 40% of the headline size, and at most one small proof element. Use the kit's type scale (`sk-h1`, `sk-sub`, `sk-kicker`, `sk-note`, `sk-accent`), the font, color-role, margin, and contrast rules in `references/hierarchy-and-copy.md`, and define the campaign's font family, text color, and one accent color once in the shared CSS.

Copy `assets/storify-kit.css` and `assets/storify-kit.js` into `storify/source/kit/` and load them in every composition. The kit draws the realistic 3D device (any angle, iPhone, Android, or tablet body, several metal finishes), the flat and frameless styles, the blurred app elements that float in the background, the featured laurel, and the star-rating row. Do not hand-draw a device or paste in a device mockup image.

Preferred composition techniques:
- Oversized, high-contrast headline with clear hierarchy.
- Intentional asymmetry, whitespace, layered shapes, restrained texture, and depth.
- Brand-derived color fields, gradients, patterns, or subtle illustration.
- Cropped close-ups of the app UI when the important content remains understandable and the crop does not misrepresent the feature.
- Small annotations, callouts, or labels only when they improve comprehension.
- A consistent campaign grid and type scale, with enough variation that every frame does not look duplicated.

Use the app's supplied fonts and assets when licensing and file availability permit. If the original font is unavailable, choose a close system-safe alternative and document the substitution. Decorative artwork may be created programmatically or with an available image-generation tool, but it must never alter the rendered screen, the logo, product data, or actual feature behavior.

Use the device style the user chose in the interview. Match the device body to the store: `data-device="iphone"` in App Store iPhone sets, `"duo-outer"` in the iPhone Duo outer-display set, `"duo-inner"` in the iPhone Duo inner-display set, `"android"` in Google Play phone and foldable outer-display sets, `"tablet"` in iPad, Android tablet, and Chromebook sets, `"fold"` in Android foldable inner-display sets; the iPhone Duo is never drawn with the `iphone` or `fold` body; never show an iPhone in a Google Play set or the reverse. Keep the screen large enough to read in story frames. Do not use store badges or competitor logos. Do not use a device frame, headline, or showcase frame for Wear OS screenshots.

#### Showcase frames

Showcase frames are the eye-catching frames of the set. They are additional to the story frames and are made for **every store, every device family, and every locale** being exported, with that set's own screens and device body:

- Each one shows one or more rendered screens on devices rotated 45° in the plane of the canvas: `sk-pose-tilt` (top leaning left) or `sk-pose-tilt-right`. This is a flat tilt, not a perspective turn; the screen stays undistorted. At least one device in every showcase frame must be at this 45° tilt. With the 3D device style, `sk-pose-tilt-depth` adds a few degrees of perspective so the metal band shows; keep the 45° tilt.
- **Opening hero** (frame 1 by default): one large tilted device showing the app's most recognizable screen, the campaign's main headline, and the Apple-set social proof if the user supplied any.
- **Multi-screen frame** (when two or more were requested): two or three devices at the same 45° tilt showing different screens, arranged along the diagonal and bleeding off the canvas, with a short line that sums up the product.
- A third, when requested: a dramatic crop of one tilted device where a single feature fills the canvas, or a diagonal grid of four or more screens.
- Text on a tilted screen reads diagonally, so pick screens with large, bold shapes, and let the upright story frames carry the detail. Never let the tilt crop away what makes the screen understandable.
- **Floating app elements.** Behind the devices, every showcase frame has four to seven of the app's own components (cards, buttons, chips, list rows, icon tiles) cropped from the rendered screens, blurred, rotated, and scattered at different depths, some running off the canvas (`.sk-float`, see `references/showcase-kit.md`). They stay in the background, outside the device screens, and never cover a screen, the headline, or a badge. Story frames may carry two or three faint ones.
- Give the devices room: let them overlap the headline zone slightly or run off an edge instead of shrinking them to fit.
- Name them in sequence with the rest of the set (`01-hero.png`, … `07-showcase.png`) so the store order is the file order.

#### Google Play feature graphic

Google Play requires one 1024 × 500 feature graphic per listing. It is the banner at the top of the listing on many surfaces and the cover of the promo video. Make one per locale whenever Google Play is in scope:

- Build it as `source/feature-graphic-<locale>.html` at exactly 1024 × 500 and render it at scale 2 only for review; export at scale 1 to `google-play/feature-graphic/<locale>/feature-graphic.png`.
- Content: the brand's color field, the app name or logo, one short benefit line (the main keyword phrase, at most five words), and one supporting visual from the campaign (a cropped piece of real UI or the floating app elements). It must read at a width of 320 px.
- Keep the name, line, and focal visual inside the central 60% of the width and the central 70% of the height. Google overlays UI and crops the edges on some surfaces and gives no pixel values, so only background may touch the outer area.
- Follow Google's guidance: vivid color, not pure white, black, or dark gray; no device imagery; do not repeat the app icon as the main element; no fine detail; no store badges, third-party marks, rankings, awards, ratings, testimonials, price or promotion words, or calls to action; localize the text.
- Write its alt text (140 characters or fewer) in `alt-text.md` and `listing.json`.
- Android TV apps also need a 1280 × 720 banner (`google-play-tv-banner`); make it the same way when the app targets TV.

Apple has no feature graphic. Do not make one for the App Store; its counterparts are the header and search results images below.

#### App Store header and search results images

Apple calls these creative assets. They are optional, separate from screenshots, shown to people on iOS 27 or iPadOS 27 or later, and unlike screenshots they do not have to show the app in use: Apple describes them as showing the app's value, brand, or excitement. Make them per locale whenever the App Store is in scope and the user did not decline them:

| Asset | Profile | Canvas (px) | Art safe area (px, from top-left) | Format | Output |
|---|---|---|---|---|---|
| Product page header | `apple-product-page-header` | 3840 × 1646 (21:9), exact | 1646 × 661 at x 1097, y 493 | PNG only | `app-store/header/<locale>/header.png` |
| Search results | `apple-search-results` | 3840 × 2560 (3:2; Apple accepts 1920 × 1280 up to this) | 2168 × 1030 at x 836, y 765 | PNG (JPEG accepted) | `app-store/search-results/<locale>/search-result.png` |
| Universal (instead of the two above) | `apple-universal-creative-asset` | 5244 × 2950 (16:9), exact | 1402 × 962 at x 1921, y 660 | PNG only | `app-store/universal/<locale>/universal.png` |

- Build each as `source/app-store-header-<locale>.html`, `source/app-store-search-result-<locale>.html`, or `source/app-store-universal-<locale>.html` at the exact canvas and render at scale 1.
- **Two areas.** The store crops these images differently on each device and orientation; only the art safe area is always visible. Put the whole subject there: the hero device or UI crop, and any text. Fill the rest of the canvas with background that can be cut anywhere: the brand's color field, soft shapes, the floating app elements. Never leave the outer area empty or flat-edged, because on wide layouts much of it shows.
- **Subject.** One focal visual from the campaign: the hero screen on the 3D device, or a large crop of the app's most recognizable component. The safe areas are wide and short (about 5:2 for the header, 2:1 for search results, 3:2 for universal), so tilt or crop the device rather than shrinking a whole upright phone into the band.
- **Text.** The store shows the app's icon, name, and subtitle next to both placements, so do not repeat them. Use no text, or one line of at most four words in the campaign's headline style, inside the safe area. Apple publishes no figure for where its own interface overlaps the image; that is what the Preview button in App Store Connect is for, so tell the user to check there.
- **One campaign.** Use the screenshot set's palette, type, and background treatment, so the header, the search result, and frame 1 look like one family. The search results image appears beside competitors: make it the simplest and boldest of the three.
- **Universal.** Its safe area is a small part of a very large canvas (about a quarter of the width). Choose it only when the user asked for one image for both places, and say that two dedicated images frame the subject better.
- The same honesty rules apply: every screen shown is a rendered replica of the real app, every claim has evidence, and Apple's badges, logo, and award artwork are never reproduced. Social proof follows the Apple rules from the interview.
- After export, draw the safe area on each and look at the result (Phase 8).
- Apple also accepts video (5–30 s) in both places. When the user chose them, make the videos in Phase 7b; make the still images as well, since they are the fallback and the source of the videos' opening frame.

Build each composition as an HTML/CSS/SVG file in `storify/source/` that places the rendered screen image (`../screens/...png`) with an `<img>` tag. Compositions are sized in exact store pixels and rendered at scale 1. Set `overflow: hidden` on `body` when elements bleed off the canvas on purpose. Preserve a shared design system for the whole set (one shared CSS file), but allow individual frames to have different compositions when the story calls for it.

### Phase 7 — Build an explicit device/export matrix and export

Check the official current requirements immediately before exporting. Use `references/store-requirements.md` and `references/store-dimension-profiles.json` as working baselines, not as substitutes for live verification. Current official sources:
- Apple: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Google Play: https://support.google.com/googleplay/android-developer/answer/9866151
- Apple creative assets (header, search results): https://developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications

1. Take the device families from the interview answers, checked against the actual app targets, platform manifests, capabilities, and deployment settings. Do not generate watch, TV, car, or XR assets unless the app supports that target. Tablet, iPad, iPhone Duo, and foldable sets are produced when the user chose them or the store requires them for the app's targets.
2. Create `storify/device-matrix.md` before rendering. For each store/device family, record whether screenshots are required, minimum/maximum count, orientation, exact export dimensions or allowed size range/aspect ratio, format, file-size limit, whether overlays/device frames are allowed, the logical viewport and scale used for the screen replicas, official source URL, and date checked.
3. For Apple, select an exact pixel dimension from the current official accepted list for each submitted display family. The current required iPhone family is iPhone with Dynamic Island (medium display); iPad 13-inch screenshots are required when the app supports iPadOS. The iPhone large-display set is optional (App Store Connect scales the medium set). iPhone Duo has two sets, outer display (1398 × 2034) and inner display (2007 × 2853), required from April 2027 for apps built with the iOS 27.1 SDK or later; produce both when the user chose them, using the layouts the code defines for those widths, and re-check the live page for the dates. The inner display is close to a small tablet: replicate the adaptive layout the code produces at that width (split view, wider grids), and if the code has none, say that the inner-display set shows the phone layout at that width. Other Apple targets (Mac, Apple TV, Vision Pro, Apple Watch) require their own current matrix and profiles when the app supports them.
4. For Google Play phone screenshots, Google specifies a range and aspect-ratio rules, not a unique exact pixel resolution for every handset model. Choose a precise export canvas (default portrait 1080x1920 or landscape 1920x1080), record that it is a chosen compliant canvas, and satisfy the live official minimum/maximum dimensions, ratio (longer side at most 2.3 times the shorter), count, and 8 MB file limit. Export at least four, so the listing is eligible for Google's recommendation surfaces. Do not describe the chosen canvas as a Google-mandated device resolution.
5. For Google Play tablets/Chromebooks, use the large-screen requirements: at least four screenshots, currently 1080–7680 px dimensions and 9:16 portrait or 16:9 landscape. Play Console has separate upload slots for 7-inch tablets, 10-inch tablets, and Chromebooks with one shared rule set; export a folder per chosen slot (`google-play-tablet-7-*`, `google-play-tablet-10-*`, `google-play-chromebook-landscape`), each from replicas at that slot's own viewport so the layouts differ where the code's breakpoints differ. The canvases in the profile file are production choices within Google’s limits, not model-specific mandated resolutions. Keep extra text minimal on large-screen screenshots, as Google asks.
6. For Google Play foldables, replicate the layouts the code defines for the unfolded and folded window sizes. For apps, include square 1:1 inner, 4:3 landscape unfolded-wide, and 10:16 portrait folded-outer screenshots (3–8 images total, 960–3840 px per side, max 8 MB). If the code has no adaptive layout for those sizes, say so and do not resize/crop a phone UI and claim it represents the foldable UI.
7. For Wear OS, use only the app interface, no device frame, marketing headline, extra graphics, or decorative background; use a square opaque image at least 384x384 px. For Android TV, Automotive, and Android XR, read and apply their specific live rules before creating those target groups.
8. For each profile, set the composition canvas to the exact dimensions recorded in the matrix and render with `scripts/render_html.py` (one manifest for the whole export). Never stretch the app UI; scale the screen image proportionally and crop only when the important content remains visible.
9. Export separate device-family folders, each containing its story frames and its own showcase frames. Confirm the total per folder is within the store's maximum.
10. Do not reuse one phone image as the tablet or foldable experience unless the app's code and official device requirements genuinely support that same presentation.
11. The renderer flattens every export to an opaque image with no alpha channel. Localize overlay copy as separate export sets when requested and keep the in-app UI language consistent with the selected locale. Create alt text for each screenshot; Google Play guidance is currently 140 characters or less.

### Phase 7b — Store videos

Do this phase only for the videos the user chose in the interview. Read `references/video-playbook.md` first and follow it; this is the summary.

The method is plan → storyboard → composition brief → Hyperframes → check → render → poster: Storify decides the story, the source material, the lengths, and the store rules, and Hyperframes (HTML compositions animated with GSAP, rendered to MP4 in headless Chrome) builds and renders.

| Video | Profile | Canvas (px) | Length | Output |
|---|---|---|---|---|
| App Store product page header | `apple-product-page-header-video` | 3840 × 1646, exact | 5–30 s, as chosen | `app-store/header-video/<locale>/header.mp4` |
| App Store search results | `apple-search-results-video` | 3840 × 2560 (1920 × 1280 accepted) | 5–30 s, as chosen | `app-store/search-results-video/<locale>/search-result.mp4` |
| Google Play intro video | `google-play-preview-video-landscape` or `-portrait` | 1920 × 1080 or 1080 × 1920 | as chosen, 30 s by default | `google-play/preview-video/<locale>/preview-video.mp4` |

1. **Check the tooling.** Node.js 22.19 or later, FFmpeg, then, with the user's agreement to the download, `npx hyperframes doctor`. If it cannot be met, write the plan and storyboard, skip the render, and say so.
2. **Plan.** Write `storify/video/video-plan.md`: the flow worth showing (entry → key action → result, each beat mapped to a rendered screen and a real route in the code), the sound choice, and one storyboard per video whose scene durations sum exactly to the chosen length.
3. **Brief.** Write one `storify/video/composition-brief-<asset>-<locale>.md` per video.
4. **Compose.** Scaffold one Hyperframes project per video in `storify/video/source/<asset>-<locale>/`, at the exact store canvas, using the rendered screens, the kit, and the campaign's shared CSS. Load the Hyperframes skills when they are installed.
5. **Voice-over, when chosen.** Before composing that video: check the ElevenLabs MCP connection with one short test call, generate one clip per narrated scene, and run `scripts/build_narration_timing.py` so the scenes are cut to the voice. If ElevenLabs is not connected or fails at any point, make the video without voice-over, record the reason in `storify/video/voiceover-status.md`, and carry on; never stop the run for it.
6. **Gate and render.** `npx hyperframes check` must pass with zero errors; look at `snapshot --review` stills; render a draft, then `--quality delivery --fps 30`.
7. **Finish.** App Store videos: confirm the loop (last frame equals frame 0), save frame 0 as the poster, and check frames against the art safe area. Google Play video: pick the strongest settled frame as `thumbnail.jpg`, bake it as frame 0, and write `youtube-upload.md` with the title, description, music credit, and the required YouTube settings.

Rules that hold for every video:
- Every scene shows rendered screens of the real app. Every transition between screens follows a route the code has. No invented UI, interaction, or in-app animation.
- Every line of copy is in the feature evidence table, holds long enough to read, and contains no call to action, price, promotion, ranking, or superlative.
- The video works with the sound off.
- App Store: subject and text inside the art safe area for the whole timeline; a seamless loop; no repetition of the name, icon, or subtitle; social proof only as supplied in the interview.
- Google Play: the app on screen within the first 10 seconds; at least 80% of the running time shows the app; nothing essential after 30 seconds; no hands or fingers; no social proof, ratings, or awards other than a Google Play award the user holds.
- No video is longer than 60 seconds.
- Never upload, share, or publish a video. Rendering stays on this machine.

Videos for YouTube ads, TikTok, Instagram, and LinkedIn, and a video on its own without the rest of the listing, are made by the standalone command `/storify:generate-video`, which follows the same playbook. Mention it in the final report; when the user asks for one of those during a Storify run, make it here with that skill's interview questions (purpose, length, voice-over).

### Phase 8 — Validate and review

Use the explicit profile validator; do not rely on visual inspection alone:

```bash
python scripts/validate_store_screenshots.py --list-profiles
python scripts/validate_store_screenshots.py storify/app-store/iphone/<locale> --profile apple-iphone-required-portrait
python scripts/validate_store_screenshots.py storify/google-play/phone/<locale> --profile google-play-phone-portrait
```

Also validate the feature graphic and the listing text:

```bash
python scripts/validate_store_screenshots.py storify/google-play/feature-graphic/<locale> --profile google-play-feature-graphic
python scripts/validate_listing.py storify/listing/listing.json
```

And the App Store header and search results images, each with a safe-area review copy:

```bash
python scripts/validate_store_screenshots.py storify/app-store/header/<locale> --profile apple-product-page-header
python scripts/validate_store_screenshots.py storify/app-store/search-results/<locale> --profile apple-search-results
python scripts/draw_safe_area.py storify/app-store/header/<locale>/header.png --profile apple-product-page-header -o storify/preview/header-safe-area-<locale>.jpg
python scripts/draw_safe_area.py storify/app-store/search-results/<locale>/search-result.png --profile apple-search-results -o storify/preview/search-result-safe-area-<locale>.jpg
```

And every store video, with the length the user chose:

```bash
python scripts/validate_store_video.py --list-profiles
python scripts/validate_store_video.py storify/app-store/header-video/<locale> --profile apple-product-page-header-video --expect-duration <seconds>
python scripts/validate_store_video.py storify/app-store/search-results-video/<locale> --profile apple-search-results-video --expect-duration <seconds>
python scripts/validate_store_video.py storify/google-play/preview-video/<locale> --profile google-play-preview-video-landscape --expect-duration <seconds>
```

Use the corresponding profile for every device family and orientation. Profiles containing a list of Apple dimensions accept only one of the official exact sizes; Google profiles enforce the selected exact export canvas plus the live platform constraints encoded in the profile. If the live official requirements change, update the profile JSON first and then validate against the new profile. A legacy `--expected-size` check is not enough to establish store/device compliance.

After the profile check:
- Create a contact sheet with `scripts/make_contact_sheet.py` and visually inspect the full sequence at once.
- Open and inspect every final image at full size. Check for clipped text, awkward line breaks, tiny labels, stretched UI, inconsistent margins, repeated composition, visual imbalance, low contrast, missing glyphs or icons, placeholder boxes, and unintended personal information.
- Review the sequence at thumbnail size (`make_contact_sheet.py --thumb-width 120`). The headline of each frame must be readable and its screen recognizable.
- Run the hierarchy checks in `references/hierarchy-and-copy.md` on every frame: one-second, squint, order, and delete tests. Fix any frame where something other than the headline is seen first, where two text elements compete, or where text is under the minimum size or contrast.
- Recheck every headline against the evidence table, and every screen against the fidelity checklist one last time. Remove or rewrite any claim that cannot be substantiated.
- Confirm every store/device/locale folder has its showcase frames, that each shows at least one device tilted 45°, and that the device body matches the store.
- Confirm the floating app elements are real crops of the rendered screens, sit behind the devices and text, and show no personal-looking data.
- Confirm every social-proof element matches the facts recorded in the brief character for character, and that none appears in a Google Play set unless the user accepted the policy risk.
- Check the feature graphic at 320 px wide: the name and line are readable, nothing important is near an edge, and it contains none of the content Google's guidance excludes.
- Open each safe-area review copy from `draw_safe_area.py`: the whole subject and all text are inside the outlined box, and the dimmed area outside it is finished background, with no cut-off text and no empty band. Then look at the header and search results images at 400 px wide: the subject is still recognizable.
- Watch every store video once with the sound off and go through the review checklist in `references/video-playbook.md`: the chosen length, real screens and real routes only, readable copy, the safe area and the loop on the App Store videos, the first 10 and first 30 seconds on the Google Play video.
- Re-read every listing field against the evidence table and the legal and policy filter: no unsupported claim, no third-party brand or trademark, no banned wording, no keyword in the Apple keyword field that repeats the name or subtitle.
- Confirm every row of `submission-checklist.md` has a status, and that everything marked ready exists at the path given.
- Verify counts at the device-family level, including combined foldable image count and per-locale consistency.
- Report each profile's pass/fail result. If any target fails, fix and re-export before calling the set complete.

Do not state that assets are “store-approved”. The Skill can check published technical requirements and visible policy risks, but only the store can decide acceptance.

### Phase 9 — Clean up and deliver

1. Delete the temporary replica code: remove `storify/.storify-work/` entirely and confirm it is gone. Keep it only if the user asked to keep the replicas.
2. Confirm that nothing outside `storify/` was created or changed (`git status` when the project is a git repository).

Use this output structure unless the user has an existing preferred destination:

```text
storify/
├── creative-brief.md
├── listing/
│   ├── aso-research.md          # competitors, keyword table, dropped terms, test plan
│   ├── listing.json             # every text field, checked by validate_listing.py
│   ├── app-store-<locale>.md    # copy-paste sheet for App Store Connect
│   ├── google-play-<locale>.md  # copy-paste sheet for Play Console
│   └── submission-checklist.md  # every required and optional item, with status
├── device-matrix.md
├── evidence-map.md          # per screen: source files, data source, approximations
├── alt-text.md
├── validation-report.md
├── screens/                 # app screens rendered from code, at device resolution
│   └── iphone/<locale>/01-...png
├── source/                  # editable store compositions (HTML/CSS/SVG)
│   └── kit/                 # copy of the showcase kit used by the compositions
├── preview/
│   └── contact-sheet.jpg
├── video/                   # when a store video was chosen
│   ├── video-plan.md        # flow, sound, and one storyboard per video
│   ├── composition-brief-<asset>-<locale>.md
│   ├── voice/<asset>-<locale>/      # when a voice-over was chosen: clips, narration-script.json, narration.json
│   ├── voiceover-status.md          # made, or skipped and why
│   └── source/<asset>-<locale>/   # editable Hyperframes project per video
├── app-store/
│   ├── header/<locale>/header.png                  # product page header, 3840 × 1646
│   ├── search-results/<locale>/search-result.png   # search results image, 3840 × 2560
│   ├── header-video/<locale>/header.mp4            # 5–30 s loop, 3840 × 1646
│   ├── search-results-video/<locale>/search-result.mp4
│   ├── iphone/<locale>/01-hero.png, 02-...png, …
│   ├── iphone-duo-outer/<locale>/…      # when chosen
│   ├── iphone-duo-inner/<locale>/…
│   └── ipad-13/<locale>/…
└── google-play/
    ├── feature-graphic/<locale>/feature-graphic.png
    ├── preview-video/<locale>/preview-video.mp4, thumbnail.jpg, youtube-upload.md
    ├── phone/<locale>/01-hero.png, 02-...png, …
    ├── tablet-7/<locale>/…              # when chosen
    ├── tablet-10/<locale>/…
    └── foldable/<locale>/…
```

Adapt folder names for iPad, tablet, foldable, landscape, or additional locales when requested. The compositions in `source/` reference only the rendered images in `screens/`, so they stay editable after the replica code is deleted. Each video project in `video/source/` carries its own copies of the screens, kit, fonts, and music it uses. Before delivery, delete the renderer's working folders inside them (`.hyperframes/`, `renders/`, `node_modules/`) and keep the composition files.

The final response should state:
- What was created and for which platforms/devices/locales.
- The output directory and a short inventory of deliverables.
- A device matrix listing each target store/device/orientation and exact exported dimensions, and which device families were left out and why.
- The proposed name/title, subtitle/short description, and keyword set for each store, with character counts, and where the full listing files are.
- How the competitor and keyword research was done (which storefronts, which sources, the date), that demand levels are inferred rather than measured unless the user supplied tool data, and which terms were dropped or flagged in the trademark screening.
- The submission checklist summary: what is ready, and exactly what is still needed from the user.
- Each profile validator result, plus the official URLs and date checked.
- The creative choices from the interview, which were defaults, and which frames are showcase frames.
- Each store video: its path, canvas, length in seconds (and that the user chose it, or that it was a default), frame rate, whether it has sound and the credit that sound requires, the poster timestamp to set in App Store Connect, and for Google Play that the user must upload it to YouTube with the settings in `youtube-upload.md` and paste the URL into Play Console. If a chosen video was not rendered, say why. If a voice-over was chosen and not made, say why, what to fix, and that `/storify:generate-video` will redo the video with it.
- Every social-proof element used, its source as given by the user, and where it was left out because of store policy.
- That the screens were rendered from the source code rather than captured from a running app, with the list of approximations, substitutions, and synthetic data.
- That the temporary replica code was deleted and the app source was not changed.
- A recommendation to compare the screens with the real app before submission, because both stores require screenshots to depict the actual app experience.
- Any technical or policy checks that remain unresolved.

Do not claim technical compliance unless validation actually ran and its results are available.

## Failure handling

- **No browser for the renderer:** finish the brief, story, and replica HTML, then report the exact fix the renderer printed. Do not fall back to a simulator or to installing the app's toolchain.
- **A screen cannot be determined from code** (server-driven UI, remote config, a WebView of a remote site, layouts produced by a closed-source SDK, game scenes built at runtime): do not guess. Choose a different screen for that story beat, or ask the user for one genuine screenshot of that screen, and record the gap.
- **Asset cannot be loaded in a browser** (Android vector drawable XML, PDF or HEIC asset, Lottie/Rive animation, asset-catalog symbol): convert it faithfully inside the work folder as described in `references/screen-reconstruction.md`, or omit the element's screen from the set. Do not substitute unrelated artwork.
- **Platform font or icon set unavailable** (SF Pro or SF Symbols on a non-Apple machine, a font fetched at runtime): use the documented nearest substitute and record it as an approximation.
- **Missing brand assets:** derive conservative colors from the actual app styles. Do not invent a new logo or pretend a guessed font is the brand font.
- **No web access for the competitor study:** ask for competitor names, listing URLs, or an ASO-tool export. Without them, write the listing from the app's own vocabulary, mark the study as not performed, and never describe competitors or search demand from memory.
- **The user wants a competitor's or other brand's name as a keyword:** explain that both stores prohibit it and that it risks rejection or removal, and leave it out. Offer the generic term for what that product does instead.
- **The code has no layout for a chosen tablet, iPhone Duo, or foldable size:** render what the code produces at that viewport, tell the user it is the phone layout at a larger width, and let them decide whether to ship that set.
- **User asks for an App Store "feature graphic", banner, or cover image:** make the product page header and search results images; say that these are Apple's names for them and that they reach people on iOS 27 or iPadOS 27 or later.
- **Video tooling missing** (Node.js older than 22.19, no FFmpeg, or the Hyperframes download is declined or blocked): deliver the still assets, `video/video-plan.md`, and the composition briefs, and report that no video was rendered and what is needed to render it. Do not record a simulator instead.
- **A voice-over was chosen but ElevenLabs is not connected or fails:** deliver the video without voice-over and tell the user to fix the ElevenLabs MCP connection and run `/storify:generate-video`, which reuses the plan and rendered screens and makes a new video with the voice.
- **User asks for an App Store app preview** (the 15–30 s per-device video): explain that Apple requires app previews to be captured footage of the app in use, so Storify does not make them from rendered screens, and offer the header and search results videos.
- **User wants a video length outside the store's range:** say the range (5–30 seconds on the App Store) and ask again; do not trim or pad silently.
- **User wants a rating, award, or quote but cannot give the exact fact:** leave it out. Do not look for a plausible number.
- **Unclear feature or claim:** omit it or label it as requiring product confirmation.
- **Store rules changed:** follow the current official documentation, note the date checked in the validation report, and update the export target accordingly.
- **User wants real device captures instead:** that is a supported exception, not the default. Use the project's own run workflow only on their explicit request, save the captures under `screens/`, and continue from Phase 6.

## Example user requests

- “Let’s storify the codebase.”
- “/storify this Expo app for the App Store and Google Play.”
- “Storify this SwiftUI app. I don't have Xcode on this machine.”
- “Make a complete App Store and Google Play screenshot set for this Flutter repository.”
- “Create a premium, editorial screenshot campaign from the current app.”
- “Refresh the Play Store screenshots using the new onboarding and dashboard.”
- “Make localized iPhone screenshots in English and Swedish.”
- “Storify this app. We were App of the Day in March and we're at 4.8 stars, show that.”
- “Storify this app with the full listing: keywords, description, tags, feature graphic, phone and tablet screenshots.”
- “Do the ASO for this app. Study the competitors and write the App Store name, subtitle, and keywords.”
- “Add iPhone Duo and iPad screenshots to the set.”
- “Make the Google Play feature graphic for this app.”
- “Make the App Store header and search result images for this app.”
- “Make a 12-second App Store header video and a 30-second Google Play intro video for this app.”
- “Storify this app with videos.”
- “Audit these store screenshots and fix the dimensions, typography, and sequence.”
