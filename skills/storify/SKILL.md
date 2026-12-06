---
name: storify
description: Turns any app codebase into an artistic, informative, store-ready screenshot campaign for Apple App Store and Google Play by reading the UI code and rendering faithful replicas of the app's screens in a headless browser. No simulator, emulator, device, app build, or human capture is needed, and the repository's language or framework does not matter. Invoke when the user says “storify the codebase”, “let’s storify this app”, runs /storify, or asks to create, redesign, generate, localize, or export app-store screenshots directly from a repository.
user-invocable: true
---

# Storify

## Mission

Turn an existing app into a coherent, high-quality store screenshot campaign using nothing but its source code. Read the repository, understand each screen's UI, rebuild those screens as temporary HTML/CSS/JS replicas, render them to images in a headless browser, compose the store frames around them, and then delete the temporary replica code.

This makes Storify independent of the app's toolchain. It does not build or run the app, and it does not need Xcode, Android Studio, a simulator, an emulator, a connected device, free disk space for SDKs, or a person to tap through screens. It works the same for Swift/SwiftUI, UIKit, Kotlin/Jetpack Compose, Android XML, Flutter, React Native, Expo, .NET MAUI, Kotlin Multiplatform, Ionic, or anything else whose UI is described in code.

The goal is not to make generic device mockups. The goal is to make a potential user understand the app's strongest real benefits in a few seconds, while making the screenshot sequence visually distinctive and credible.

## Invocation

This skill is named **Storify**. In Claude Code, invoke it directly with `/storify` at the start of a message, followed by the task, for example: `/storify the codebase`. It should also recognize natural-language requests such as “Let’s storify this codebase” or “Storify the app”. When invoked, do the screenshot-production workflow in this file rather than merely explaining how to do it.

Script paths in this file (`scripts/...`) and reference paths (`references/...`) are relative to this skill's directory.

## Non-negotiable principles

1. **Replicate, never invent.** Every screen replica is a translation of real code: the same layout, components, strings, colors, fonts, icons, images, and states that the source defines. Never add a screen, control, chart, metric, testimonial, or capability that the code does not contain. A replica that looks better than the app but differs from it is a failure.
2. **Do not make unsupported claims.** Every headline and feature claim must be supported by the codebase, product copy, or user-provided evidence. Do not invent rankings, awards, ratings, health outcomes, financial results, user counts, guarantees, or performance claims.
3. **Do not depend on the app's toolchain.** Do not build, install, or launch the app, and do not start a simulator or emulator, unless the user explicitly asks for device captures. The only runtime needed is the bundled renderer (`scripts/render_html.py`), which needs Python 3 and any Chromium-based browser.
4. **Replica code is temporary.** Write screen replicas only inside the Storify work folder, never into the app's source tree, and delete them once the screen images are rendered and reviewed.
5. **Preserve brand DNA.** Use the app's actual palette, typography, logo, iconography, illustration style, and spacing. Improve presentation without replacing the identity with a generic gradient/template aesthetic.
6. **Make each frame earn its place.** Each screenshot should communicate one primary idea. The set should tell a deliberate story, not repeat the same feature with different captions.
7. **Design for the store surface.** Keep text readable at thumbnail size, keep important content away from crop-sensitive edges, and verify each platform's current specifications before export.
8. **Be honest about the method.** State in the delivery report that the screens are rendered from source code, list every approximation and substitution, and tell the user to compare them with the real app before submitting. Never describe them as device captures.
9. **Protect the project.** Do not modify app source files, commit changes, change the project's dependencies, access production accounts, or upload assets to stores without explicit permission.

## Default behavior

- If the user asks for both stores, create a shared creative direction with separate platform exports.
- If the platform is not specified but the codebase clearly targets iOS and Android, prepare both Apple App Store and Google Play phone sets.
- If orientation is not specified, prefer portrait for consumer mobile apps. For landscape-first games, use the app's real primary gameplay orientation.
- Aim for 5–7 strong frames per phone set unless the product has fewer defensible stories or the user requests a different count.
- Use the user's requested language. Otherwise use the primary language already present in the app's store copy or localization files; do not silently translate product UI.
- Use the app's default appearance (light or dark) as the code defines it, unless the user asks for the other one and the code implements it.
- When the target export device is unclear, select the minimum required device families for the app and use a named profile from `references/store-dimension-profiles.json`. Record the exact pixel dimensions, selected device family, orientation, source URL, and date checked in the delivery report. Do not treat a generic aspect-ratio check as proof of exact-size compliance.
- If the user supplies genuine screenshots of the current app, use them: as the screen images for those screens when they are good enough, and as fidelity references for the replicas of the others.
- Ask a question only when a missing choice blocks safe or correct work. Otherwise infer a sensible default, state it in the brief, and proceed.

## Workflow

### Phase 0 — Check the renderer

Run this once before any other work:

```bash
python scripts/render_html.py --check
```

It prints the browser it will use and whether Pillow is installed. If no browser is found, tell the user the two options the error names (install any Chromium-based browser, or `npx playwright install chromium`) and continue with Phases 1–2 while they decide. If Pillow is missing, ask before installing it (`python -m pip install Pillow`).

### Phase 1 — Understand the repository

1. Identify the repository root and inspect the project. Read; do not build.
2. Read the relevant manifests and configuration: `package.json`, Expo config, `Info.plist`, `AndroidManifest.xml`, Gradle files, `pubspec.yaml`, `.csproj`, app routing/navigation, localization setup, design tokens, theme files, as applicable.
3. Identify the actual platform targets and UI framework. Do not assume React Native or Expo.
4. Map the key user journeys and candidate features to their implementation and visible UI. Inspect screen components, navigation, strings, icons, images, and relevant assets. Avoid treating an unused component or abandoned route as a shipped feature: confirm each screen is reachable from the navigation graph.
5. Extract the existing visual language: brand colors, typography, logo, illustration style, corner radii, shadows, backgrounds, and component patterns. Record the file each value came from.
6. Find the data each candidate screen displays: mock/fixture/seed files, preview providers (`#Preview`, `@Preview`, Storybook stories, widgetbook), default and empty states, sample JSON, test factories, and localization files. This is the replica's content source.
7. Look for existing genuine screenshots (store assets, README images, design exports, snapshot-test references). They are valuable fidelity references.
8. Never dump secrets into logs or deliverables. Ignore `.env` values, credentials, private keys, tokens, signing files, user databases, and production personal data.

Create `output/store-screenshots/creative-brief.md` using `references/creative-brief-template.md`, with:
- App name and one-sentence purpose.
- Audience and primary use case, only when evidenced by the repository or user.
- Platform, device, orientation, language, and assumed export dimensions.
- Brand palette and typography references, including file paths where useful.
- A feature-to-evidence table: proposed message, source screen/route, source file or asset, and proof that it exists in the shipped experience.
- The proposed screenshot sequence and the role of each frame.
- Any uncertainties.

### Phase 2 — Build the screenshot story

Create a sequence that has a clear beginning, middle, and end. A useful default narrative is:

1. **Hook:** the clearest real value proposition.
2. **Core experience:** the app's most recognizable or useful screen.
3. **Key workflow:** how the user accomplishes something.
4. **Differentiator:** a real feature that makes the app distinct.
5. **Depth or personalization:** another meaningful capability, if it exists.
6. **Confidence or continuity:** a real progress, organization, or support feature, if relevant.
7. **Close:** reinforce the product's overall value without repeating the opening.

For games, prioritize real gameplay, mechanics, progression, world, characters, and modes over generic feature copy. For utility or productivity apps, show the task and its payoff. For health, finance, or other sensitive categories, use careful factual wording and do not imply diagnosis, guaranteed outcomes, or individualized advice unless the product and applicable rules clearly support it.

Write concise headline and subheadline options for each frame. Prefer concrete verbs and plain language. Avoid vague superlatives such as “revolutionary”, “ultimate”, or “best ever”. Keep overlays short enough to scan quickly. Never put a paragraph over the UI.

### Phase 3 — Rebuild the screens from code and render them

Read `references/screen-reconstruction.md` before starting this phase. It has the viewport table, the framework-to-CSS translation rules, and the fidelity checklist.

1. **Create the work folder** `output/store-screenshots/.storify-work/`. All temporary replica code lives here and nowhere else.
2. **For each screen in the sequence, read all of its code**, not just the top-level file: the screen component, every child component it renders, the theme/tokens it references, its strings in the target locale, and the data source it reads. Resolve every value to a literal (a color hex, a point size, a font weight, a string) before writing any HTML.
3. **Choose the state to show** from states the code actually produces: a populated list, a completed onboarding step, a selected tab. Fill it with the repository's own demo content where it exists. Where it does not, write neutral, realistic, non-personal demo content that fits the data model exactly (same fields, formats, units, and limits) and list it in the evidence map as synthetic.
4. **Write one self-contained replica per screen** as `.storify-work/screens/<nn>-<name>.html`, using plain HTML/CSS and, only where needed, a little JS (for example to draw a chart from the demo data). Reference the app's real image, icon, and font files by relative path to the repository; do not copy or re-draw them. Size the page to the device's logical viewport from the reference table so that points/dp map 1:1 to CSS pixels.
5. **Render every replica at device resolution** with one manifest:

   ```bash
   python scripts/render_html.py --manifest output/store-screenshots/.storify-work/screens/jobs.json
   ```

   Each job gives the logical viewport and the device scale factor, for example `{"html": "01-home.html", "output": "../../screens/iphone/en/01-home.png", "width": 402, "height": 874, "scale": 3}`. Fix every warning the renderer prints (missing asset, failed font, script error, unintended overflow) and re-render.
6. **Review each rendered screen against the code.** Open the PNG and go through the fidelity checklist element by element with the source open. Compare with any genuine screenshot you found. Iterate until nothing in the image contradicts the code.
7. **Render every required variant** as its own replica pass: each locale (using that locale's real strings, including right-to-left layout where the app supports it), each device family (using the layout the code defines for that size class, not a stretched phone layout), and each orientation.
8. **Log every approximation** in `evidence-map.md`: substituted fonts or icons, native controls drawn by hand, synthetic data, states assumed, and anything the code computes at runtime that could not be determined statically.

The rendered images in `output/store-screenshots/screens/` are the screen evidence for Phase 4. The replica HTML is deleted in Phase 7.

### Phase 4 — Art direct and compose

Read `references/design-playbook.md`. Use the rendered screen as the central proof of the feature. Create a distinct visual system around it using the brand's visual language.

Preferred composition techniques:
- Oversized, high-contrast headline with clear hierarchy.
- Intentional asymmetry, whitespace, layered shapes, restrained texture, and depth.
- Brand-derived color fields, gradients, patterns, or subtle illustration.
- Cropped close-ups of the app UI when the important content remains understandable and the crop does not misrepresent the feature.
- Small annotations, callouts, or labels only when they improve comprehension.
- A consistent campaign grid and type scale, with enough variation that every frame does not look duplicated.

Use the app's supplied fonts and assets when licensing and file availability permit. If the original font is unavailable, choose a close system-safe alternative and document the substitution. Decorative artwork may be created programmatically or with an available image-generation tool, but it must never alter the rendered screen, the logo, product data, or actual feature behavior.

Google Play phone screenshots should generally avoid device frames and keep the product experience prominent. Do not use store badges, competitor logos, or decorative device imagery. For Apple, a device frame is optional; draw it in CSS and use it only when it strengthens the concept and does not make the UI too small. Do not use a device frame for Wear OS screenshots.

Build each composition as an HTML/CSS/SVG file in `output/store-screenshots/source/` that places the rendered screen image (`../screens/...png`) with an `<img>` tag. Compositions are sized in exact store pixels and rendered at scale 1. Set `overflow: hidden` on `body` when elements bleed off the canvas on purpose. Preserve a shared design system for the whole set (one shared CSS file), but allow individual frames to have different compositions when the story calls for it.

### Phase 5 — Build an explicit device/export matrix and export

Check the official current requirements immediately before exporting. Use `references/store-requirements.md` and `references/store-dimension-profiles.json` as working baselines, not as substitutes for live verification. Current official sources:
- Apple: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Google Play: https://support.google.com/googleplay/android-developer/answer/9866151

1. Derive the target device families from the actual app targets, platform manifests, capabilities, deployment settings, and user request. Do not generate iPad, tablet, foldable, watch, TV, car, or XR assets unless the app supports that target or the user requests it.
2. Create `output/store-screenshots/device-matrix.md` before rendering. For each store/device family, record whether screenshots are required, minimum/maximum count, orientation, exact export dimensions or allowed size range/aspect ratio, format, file-size limit, whether overlays/device frames are allowed, the logical viewport and scale used for the screen replicas, official source URL, and date checked.
3. For Apple, select an exact pixel dimension from the current official accepted list for each submitted display family. The current required iPhone family is iPhone with Dynamic Island (medium display); iPad 13-inch screenshots are required when the app supports iPadOS. If using the iOS 27.1 SDK or later from April 2027 onward, re-check the iPhone Duo requirement and add its outer/inner display profiles when applicable. Other Apple targets (Mac, Apple TV, Vision Pro, Apple Watch) require their own current matrix and profiles when the app supports them.
4. For Google Play phone screenshots, Google specifies a range and aspect-ratio rules, not a unique exact pixel resolution for every handset model. Choose a precise export canvas (default portrait 1080x1920 or landscape 1920x1080), record that it is a chosen compliant canvas, and satisfy the live official minimum/maximum dimensions, ratio, count, and 8 MB file limit. Do not describe the chosen canvas as a Google-mandated device resolution.
5. For Google Play tablets/Chromebooks, use the large-screen requirements: at least four screenshots, currently 1080–7680 px dimensions and 9:16 portrait or 16:9 landscape. The default chosen canvases in the profile file are 1440x2560 or 2560x1440; these are production choices within Google’s limits, not model-specific mandated resolutions.
6. For Google Play foldables, replicate the layouts the code defines for the unfolded and folded window sizes. For apps, include square 1:1 inner, 4:3 landscape unfolded-wide, and 10:16 portrait folded-outer screenshots (3–8 images total, 960–3840 px per side, max 8 MB). If the code has no adaptive layout for those sizes, say so and do not resize/crop a phone UI and claim it represents the foldable UI.
7. For Wear OS, use only the app interface, no device frame, marketing headline, extra graphics, or decorative background; use a square opaque image at least 384x384 px. For Android TV, Automotive, and Android XR, read and apply their specific live rules before creating those target groups.
8. For each profile, set the composition canvas to the exact dimensions recorded in the matrix and render with `scripts/render_html.py` (one manifest for the whole export). Never stretch the app UI; scale the screen image proportionally and crop only when the important content remains visible.
9. Export separate device-family folders. Do not reuse one phone image as the tablet or foldable experience unless the app's code and official device requirements genuinely support that same presentation.
10. The renderer flattens every export to an opaque image with no alpha channel. Localize overlay copy as separate export sets when requested and keep the in-app UI language consistent with the selected locale. Create alt text for each screenshot; Google Play guidance is currently 140 characters or less.

### Phase 6 — Validate and review

Use the explicit profile validator; do not rely on visual inspection alone:

```bash
python scripts/validate_store_screenshots.py --list-profiles
python scripts/validate_store_screenshots.py output/store-screenshots/app-store/iphone/<locale> --profile apple-iphone-required-portrait
python scripts/validate_store_screenshots.py output/store-screenshots/google-play/phone/<locale> --profile google-play-phone-portrait
```

Use the corresponding profile for every device family and orientation. Profiles containing a list of Apple dimensions accept only one of the official exact sizes; Google profiles enforce the selected exact export canvas plus the live platform constraints encoded in the profile. If the live official requirements change, update the profile JSON first and then validate against the new profile. A legacy `--expected-size` check is not enough to establish store/device compliance.

After the profile check:
- Create a contact sheet with `scripts/make_contact_sheet.py` and visually inspect the full sequence at once.
- Open and inspect every final image at full size. Check for clipped text, awkward line breaks, tiny labels, stretched UI, inconsistent margins, repeated composition, visual imbalance, low contrast, missing glyphs or icons, placeholder boxes, and unintended personal information.
- Review the sequence at thumbnail size. The main idea of each frame should remain obvious.
- Recheck every headline against the evidence table, and every screen against the fidelity checklist one last time. Remove or rewrite any claim that cannot be substantiated.
- Verify counts at the device-family level, including combined foldable image count and per-locale consistency.
- Report each profile's pass/fail result. If any target fails, fix and re-export before calling the set complete.

Do not state that assets are “store-approved”. The Skill can check published technical requirements and visible policy risks, but only the store can decide acceptance.

### Phase 7 — Clean up and deliver

1. Delete the temporary replica code: remove `output/store-screenshots/.storify-work/` entirely and confirm it is gone. Keep it only if the user asked to keep the replicas.
2. Confirm that nothing outside `output/store-screenshots/` was created or changed (`git status` when the project is a git repository).

Use this output structure unless the user has an existing preferred destination:

```text
output/store-screenshots/
├── creative-brief.md
├── device-matrix.md
├── evidence-map.md          # per screen: source files, data source, approximations
├── alt-text.md
├── validation-report.md
├── screens/                 # app screens rendered from code, at device resolution
│   └── iphone/<locale>/01-...png
├── source/                  # editable store compositions (HTML/CSS/SVG)
├── preview/
│   └── contact-sheet.jpg
├── app-store/
│   └── iphone/<locale>/01-...png
└── google-play/
    └── phone/<locale>/01-...png
```

Adapt folder names for iPad, tablet, foldable, landscape, or additional locales when requested. The compositions in `source/` reference only the rendered images in `screens/`, so they stay editable after the replica code is deleted.

The final response should state:
- What was created and for which platforms/devices/locales.
- The output directory and a short inventory of deliverables.
- A device matrix listing each target store/device/orientation and exact exported dimensions.
- Each profile validator result, plus the official URLs and date checked.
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
- **Unclear feature or claim:** omit it or label it as requiring product confirmation.
- **Store rules changed:** follow the current official documentation, note the date checked in the validation report, and update the export target accordingly.
- **User wants real device captures instead:** that is a supported exception, not the default. Use the project's own run workflow only on their explicit request, save the captures under `screens/`, and continue from Phase 4.

## Example user requests

- “Let’s storify the codebase.”
- “/storify this Expo app for the App Store and Google Play.”
- “Storify this SwiftUI app. I don't have Xcode on this machine.”
- “Make a complete App Store and Google Play screenshot set for this Flutter repository.”
- “Create a premium, editorial screenshot campaign from the current app.”
- “Refresh the Play Store screenshots using the new onboarding and dashboard.”
- “Make localized iPhone screenshots in English and Swedish.”
- “Audit these store screenshots and fix the dimensions, typography, and sequence.”
