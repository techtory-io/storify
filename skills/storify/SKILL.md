---
name: storify
description: Turns a mobile app codebase into an artistic, informative, store-ready screenshot campaign for Apple App Store and Google Play using genuine app screens. Invoke when the user says “storify the codebase”, “let’s storify this app”, runs /storify, or asks to create, redesign, generate, localize, or export app-store screenshots directly from a repository.
user-invocable: true
---

# Storify

## Mission

Turn an existing app into a coherent, high-quality store screenshot campaign. Work from the repository, real product behavior, real app UI captures, and the app's existing brand assets. Deliver finished image files plus editable composition sources and a concise evidence/validation report.

The goal is not to make generic device mockups. The goal is to make a potential user understand the app's strongest real benefits in a few seconds, while making the screenshot sequence visually distinctive and credible.

## Invocation

This skill is named **Storify**. In Claude Code, invoke it directly with `/storify` at the start of a message, followed by the task, for example: `/storify the codebase`. It should also recognize natural-language requests such as “Let’s storify this codebase” or “Storify the app”. When invoked, do the screenshot-production workflow in this file rather than merely explaining how to do it.


## Non-negotiable principles

1. **Show the real product.** Capture the running app or use genuine, current screenshots supplied by the user. Never fabricate app screens, controls, charts, metrics, content, testimonials, or product capabilities.
2. **Do not make unsupported claims.** Every headline and feature claim must be supported by the codebase, shipped UI, product copy, or user-provided evidence. Do not invent rankings, awards, ratings, health outcomes, financial results, user counts, guarantees, or performance claims.
3. **Preserve brand DNA.** Inspect the app's actual palette, typography, logo, iconography, illustration style, and spacing before designing. Improve presentation without replacing the identity with a generic gradient/template aesthetic.
4. **Make each frame earn its place.** Each screenshot should communicate one primary idea. The set should tell a deliberate story, not repeat the same feature with different captions.
5. **Design for the store surface.** Keep text readable at thumbnail size, keep important content away from crop-sensitive edges, and verify each platform's current specifications before export.
6. **Keep source and output together.** Deliver editable composition files (prefer HTML/CSS/SVG or the project's existing design tooling), final flattened PNG/JPEG exports, a contact sheet, and validation notes.
7. **Protect the project.** Do not overwrite app source files, commit changes, change dependencies, access production accounts, or upload assets to stores without explicit permission.

## Default behavior

- If the user asks for both stores, create a shared creative direction with separate platform exports.
- If the platform is not specified but the codebase clearly targets iOS and Android, prepare both Apple App Store and Google Play phone sets.
- If orientation is not specified, prefer portrait for consumer mobile apps. For landscape-first games, use the app's real primary gameplay orientation.
- Aim for 5–7 strong frames per phone set unless the product has fewer defensible stories or the user requests a different count.
- Use the user's requested language. Otherwise use the primary language already present in the app's store copy or localization files; do not silently translate product UI.
- When the target export device is unclear, select the minimum required device families for the app and use a named profile from `references/store-dimension-profiles.json`. Record the exact pixel dimensions, selected device family, orientation, source URL, and date checked in the delivery report. Do not treat a generic aspect-ratio check as proof of exact-size compliance.
- Ask a question only when a missing choice blocks safe or correct work. Otherwise infer a sensible default, state it in the brief, and proceed.

## Workflow

### Phase 1 — Understand the repository

1. Identify the repository root and inspect the project before running commands.
2. Read the relevant manifests and configuration: `package.json`, Expo config, native iOS/Android project files, Flutter files, app routing/navigation, localization setup, design tokens, theme files, and build scripts as applicable.
3. Identify the actual platform targets and framework. Do not assume React Native or Expo.
4. Map the key user journeys and candidate features to their implementation and visible UI. Inspect screen components, navigation, strings, icons, images, and relevant assets. Avoid treating an unused component or abandoned route as a shipped feature.
5. Extract the existing visual language: brand colors, typography, logo, illustration style, corner radii, shadows, backgrounds, and component patterns.
6. Look for existing app screenshots, preview builds, demo data, test accounts, E2E tests, Maestro/Detox/Appium scripts, deep links, and app-specific development instructions.
7. Never dump secrets into logs or deliverables. Ignore `.env` values, credentials, private keys, tokens, signing files, user databases, and production personal data.

Create `output/store-screenshots/creative-brief.md` with:
- App name and one-sentence purpose.
- Audience and primary use case, only when evidenced by the repository or user.
- Platform, device, orientation, language, and assumed export dimensions.
- Brand palette and typography references, including file paths where useful.
- A feature-to-evidence table: proposed message, source screen/route, source file or asset, and proof that it exists in the shipped experience.
- The proposed screenshot sequence and the role of each frame.
- Any uncertainties or unavailable capture paths.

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

### Phase 3 — Capture genuine app screens

Preferred capture order:

1. Capture the running app on the relevant simulator/emulator or physical test device.
2. Use the project's existing UI automation or screenshot workflow.
3. Reuse existing screenshots only after confirming they match the current app version and are high enough quality.
4. If the app cannot be run, explain the blocker and produce only what can be supported by verified existing captures. Do not reconstruct a fake screen from JSX, SwiftUI, XML, or design files and present it as a real capture.

Before capture:
- Use a dedicated demo/test environment and synthetic data wherever possible.
- Ensure the relevant screen is fully loaded and stable; dismiss dev menus, dialogs, permission prompts, keyboards, and debug overlays.
- Remove notifications and personal account data. Keep status bars clean and consistent where the platform permits.
- Use repeatable navigation, seeded fixtures, and deterministic dates/content where available.
- Capture the full app UI at native resolution. Keep the original raw captures unchanged in a `raw/` folder.

For React Native/Expo projects, inspect the scripts and native projects first. Use the project's established workflow (for example, an existing EAS development build, Expo dev client, Android emulator, or iOS Simulator). Do not assume Expo Go is compatible with native modules. Prefer existing Maestro/Detox flows when present. For iOS Simulator and Android Emulator, use their existing screenshot commands or `simctl`/`adb` only after confirming the correct device and app state. For Flutter, native iOS/Android, or web apps, use the repository's own build/run/test workflow and the appropriate simulator or browser capture tooling.

If a screen needs a demo route or fixture and none exists, make the smallest temporary, isolated change only with permission. Do not modify production behavior merely to create marketing images.

### Phase 4 — Art direct and compose

Use the authentic app capture as the central proof of the feature. Create a distinct visual system around it using the brand's visual language.

Preferred composition techniques:
- Oversized, high-contrast headline with clear hierarchy.
- Intentional asymmetry, whitespace, layered shapes, restrained texture, and depth.
- Brand-derived color fields, gradients, patterns, or subtle illustration.
- Cropped close-ups of real app UI when the important content remains understandable and the crop does not misrepresent the feature.
- Small annotations, callouts, or labels only when they improve comprehension.
- A consistent campaign grid and type scale, with enough variation that every frame does not look duplicated.

Use the app's supplied fonts and assets when licensing and file availability permit. If the original font is unavailable, choose a close system-safe alternative and document the substitution. Decorative artwork may be created programmatically or with an available image-generation tool, but it must never replace, redraw, or falsify the app interface, its logo, product data, or actual feature behavior.

Google Play phone screenshots should generally avoid device frames and keep the product experience prominent. Do not use store badges, competitor logos, or decorative device imagery. For Apple, a device frame is optional; use it only when it strengthens the concept and does not make the UI too small. Do not use a device frame for Wear OS screenshots.

Build compositions with editable HTML/CSS/SVG or the design tooling already used in the repository. If using HTML/CSS, render at the exact target pixel dimensions using the available browser automation/screenshot tool. Preserve a shared design system for the whole set, but allow individual frames to have different compositions when the story calls for it.

### Phase 5 — Build an explicit device/export matrix

Check the official current requirements immediately before exporting. Use `references/store-requirements.md` and `references/store-dimension-profiles.json` as working baselines, not as substitutes for live verification. Current official sources:
- Apple: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Google Play: https://support.google.com/googleplay/android-developer/answer/9866151

1. Derive the target device families from the actual app targets, platform manifests, capabilities, deployment settings, and user request. Do not generate iPad, tablet, foldable, watch, TV, car, or XR assets unless the app supports that target or the user requests it.
2. Create `output/store-screenshots/device-matrix.md` before rendering. For each store/device family, record whether screenshots are required, minimum/maximum count, orientation, exact export dimensions or allowed size range/aspect ratio, format, file-size limit, whether overlays/device frames are allowed, official source URL, and date checked.
3. For Apple, select an exact pixel dimension from the current official accepted list for each submitted display family. The current required iPhone family is iPhone with Dynamic Island (medium display); iPad 13-inch screenshots are required when the app supports iPadOS. If using the iOS 27.1 SDK or later from April 2027 onward, re-check the iPhone Duo requirement and add its outer/inner display profiles when applicable. Other Apple targets (Mac, Apple TV, Vision Pro, Apple Watch) require their own current matrix and profiles when the app supports them.
4. For Google Play phone screenshots, Google specifies a range and aspect-ratio rules, not a unique exact pixel resolution for every handset model. Choose a precise export canvas (default portrait 1080x1920 or landscape 1920x1080), record that it is a chosen compliant canvas, and satisfy the live official minimum/maximum dimensions, ratio, count, and 8 MB file limit. Do not describe the chosen canvas as a Google-mandated device resolution.
5. For Google Play tablets/Chromebooks, use the large-screen requirements: at least four screenshots, currently 1080–7680 px dimensions and 9:16 portrait or 16:9 landscape. The default chosen canvases in the profile file are 1440x2560 or 2560x1440; these are production choices within Google’s limits, not model-specific mandated resolutions.
6. For Google Play foldables, build real app captures for the unfolded and folded layouts. For apps, include square 1:1 inner, 4:3 landscape unfolded-wide, and 10:16 portrait folded-outer screenshots (3–8 images total, 960–3840 px per side, max 8 MB). Do not resize/crop a phone UI and claim it represents the foldable UI.
7. For Wear OS, use only the actual app interface, no device frame, marketing headline, extra graphics, or decorative background; use a square opaque image at least 384x384 px. For Android TV, Automotive, and Android XR, read and apply their specific live rules before creating those target groups.
8. For each profile, set the output canvas to the exact dimensions recorded in the matrix. Capture the app at the actual target device size where possible, and compose at the target output size. Never stretch the app UI; scale proportionally and crop only when the important content remains visible.
9. Export separate device-family folders. Do not reuse one phone image as the tablet or foldable experience unless the app's actual UI and official device requirements genuinely support that same presentation.
10. Flatten all final exports to an opaque background; no alpha channel. Localize overlay copy as separate export sets when requested and keep the in-app UI language consistent with the selected locale. Create alt text for each screenshot; Google Play guidance is currently 140 characters or less.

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
- Open and inspect every final image at full size. Check for clipped text, awkward line breaks, tiny labels, stretched UI, inconsistent margins, repeated composition, visual imbalance, low contrast, accidental alpha, stale app content, and unintended personal information.
- Review the sequence at thumbnail size. The main idea of each frame should remain obvious.
- Recheck every headline against the evidence table. Remove or rewrite any claim that cannot be substantiated.
- Verify counts at the device-family level, including combined foldable image count and per-locale consistency.
- Report each profile's pass/fail result. If any target fails, fix and re-export before calling the set complete.

Do not state that assets are “store-approved”. The Skill can check published technical requirements and visible policy risks, but only the store can decide acceptance.

### Phase 7 — Final visual QA

1. Run `scripts/validate_store_screenshots.py` on each final device set. Use `--help` first if the interface is unfamiliar.
2. Create a contact sheet with `scripts/make_contact_sheet.py` and visually inspect the full sequence at once.
3. Open and inspect every final image at full size. Check for clipped text, awkward line breaks, tiny labels, stretched UI, inconsistent margins, repeated composition, visual imbalance, low contrast, accidental alpha, stale app content, and unintended personal information.
4. Review the sequence at thumbnail size. The main idea of each frame should remain obvious.
5. Recheck every headline against the evidence table. Remove or rewrite any claim that cannot be substantiated.
6. Confirm the image count, format, pixel dimensions, aspect ratio, alpha channel, file size, and locale against the official requirements checked during this run.
7. If any check fails, fix and re-export before calling the set complete.

### Phase 8 — Deliver

Use this output structure unless the user has an existing preferred destination:

```text
output/store-screenshots/
├── creative-brief.md
├── evidence-map.md
├── alt-text.md
├── validation-report.md
├── raw/
│   └── ... genuine original app captures ...
├── source/
│   ├── ... editable HTML/CSS/SVG or project source ...
│   └── ... local assets used by compositions ...
├── preview/
│   └── contact-sheet.jpg
├── app-store/
│   └── iphone/<locale>/01-...jpg
└── google-play/
    └── phone/<locale>/01-...png
```

Adapt folder names for iPad, tablet, foldable, landscape, or additional locales when requested. Keep `raw/` separate from final store-ready assets.

The final response should state:
- What was created and for which platforms/devices/locales.
- The output directory and a short inventory of deliverables.
- A device matrix listing each target store/device/orientation and exact exported dimensions.
- Each profile validator result, plus the official URLs and date checked.
- Whether the app was actually run and captured, or whether existing captures were reused.
- Any technical or policy checks that remain unresolved.
- The location of the editable source files.

Do not claim a screenshot was captured from a running build unless it was. Do not claim technical compliance unless validation actually ran and its results are available.

## Failure handling

- **No runnable build:** inspect the codebase, create the evidence-backed creative brief, and report exactly what prevents real captures. Do not fabricate UI.
- **No emulator/simulator:** check for existing genuine screenshots or a connected device; if unavailable, provide a capture checklist and do not call a mock UI a screenshot.
- **No image tooling:** compose with available HTML/CSS/SVG/browser tooling. If none is available, deliver the design source and clearly state that raster exports could not be rendered.
- **Missing brand assets:** derive conservative colors from the actual app styles. Do not invent a new logo or pretend a guessed font is the brand font.
- **Unclear feature or claim:** omit it or label it as requiring product confirmation.
- **Store rules changed:** follow the current official documentation, note the date checked in the validation report, and update the export target accordingly.

## Example user requests

- “Let’s storify the codebase.”
- “/storify this Expo app for the App Store and Google Play.”
- “Storify the current app and create a full screenshot campaign.”
- “Make a complete App Store and Google Play screenshot set for this repository.”
- “Create a premium, editorial screenshot campaign from the current Expo app.”
- “Refresh the Play Store screenshots using the new onboarding and dashboard.”
- “Make localized iPhone screenshots in English and Swedish.”
- “Audit these store screenshots and fix the dimensions, typography, and sequence.”
