# Store screenshot requirements and official references

**Working baseline checked 6 December 2026.** Store specifications change. Re-open every official page immediately before production, record the date checked in `device-matrix.md` and `validation-report.md`, and update `store-dimension-profiles.json` when a requirement changes. Never treat this file as the final authority for acceptance.

## Apple App Store

Official source: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications

Current baseline from the official page:

- At least one screenshot and up to 10 screenshots per device size.
- `.jpeg`, `.jpg`, or `.png`; screenshots cannot contain alpha channels or transparency.
- Required iPhone display family: iPhone with Dynamic Island (medium display). Accepted portrait sizes currently include 1179 × 2556 and 1206 × 2622 pixels; landscape counterparts are 2556 × 1179 and 2622 × 1206.
- If the app supports iPadOS, at least one 13-inch iPad display screenshot is required. Accepted portrait sizes currently include 2064 × 2752 and 2048 × 2732; landscape counterparts are 2752 × 2064 and 2732 × 2048.
- Apple lists accepted exact dimensions for other iPhone and iPad display families. Use the exact selected tuple from the live table; do not infer a size from a device name or use arbitrary scaling dimensions.
- If UI is consistent across sizes/localizations, App Store Connect can scale screenshots down from the highest required resolution. This Skill still exports exact-target files when separate device sets are requested.
- iPhone Duo screenshot sizes are listed on the current page. The page says these become required starting April 2027 for apps using the iOS 27.1 SDK or later. Re-check when relevant.
- Mac, Apple TV, Apple Vision Pro, and Apple Watch apps have separate screenshot requirements; fetch the current exact requirements if those targets are present.

## Google Play phone screenshots

Official source: https://support.google.com/googleplay/android-developer/answer/9866151

Current baseline from the official page:

- Upload 2–8 phone screenshots.
- PNG or JPEG, up to 8 MB each.
- Each side must be between 320 px and 3,840 px.
- The longest side must not be more than twice the shortest side.
- Use 9:16 portrait and/or 16:9 landscape to show the app experience.
- For apps, Google highly recommends at least four screenshots with minimum 1080 × 1920 portrait or 1920 × 1080 landscape resolution to be eligible for recommendation surfaces.
- Google does **not** prescribe one unique exact pixel resolution for every phone model. The Skill selects a repeatable exact export canvas such as 1080 × 1920 and validates that it falls within the live rules. It must not claim that this is the mandated native resolution for every Android device.

## Google Play tablets and Chromebooks

- For Chromebook and tablet large-screen listings, add at least four screenshots.
- Each side is currently between 1,080 px and 7,680 px.
- Use 9:16 portrait or 16:9 landscape.
- Keep additional headline text toward the central safe area because it may be cropped in some Play surfaces.
- Google does not prescribe one unique exact pixel resolution per tablet model. The Skill selects and documents a fixed canvas inside these constraints (baseline 1440 × 2560 portrait or 2560 × 1440 landscape).

## Google Play foldables

- Upload 3–8 foldable screenshots, PNG/JPEG, up to 8 MB each, with each side 960–3,840 px.
- For apps, include at least one square 1:1 unfolded inner-screen image, at least one 4:3 landscape unfolded-wide inner-screen image, and at least one 10:16 portrait folded outer-screen image.
- Replicate the adaptive layout the code defines for foldable window sizes. Do not simply stretch or crop the phone screenshot to fake a foldable layout.
- Game aspect-ratio requirements differ; consult the live page for the supported orientation and ratios.

## Google Play other device types

- Wear OS: at least one current app screenshot, square 1:1, minimum 384 × 384 px, app interface only—no device frame, marketing overlays, external graphics, or decorative background.
- Android TV: at least one screenshot is required before publishing; check the current Android TV asset guidance.
- Android Automotive OS: screenshot requirements depend on app category. When screenshots are required/provided, the current guidance calls for at least two 800 × 1280 portrait and two 1024 × 768 landscape screenshots.
- Android XR: 4–8 screenshots, 8:5 aspect ratio, up to 8 MB each; recommended 3840 × 2400, minimum 1920 × 1200.

## Content and presentation guidance

Official source: https://support.google.com/googleplay/android-developer/answer/13393723

- Screenshots must accurately depict the current in-app/in-game experience. Storify's screens are rendered from source code, so this depends on replica fidelity: the user should compare them with the real app before submitting.
- Use taglines only when necessary and keep extra text minimal.
- Do not claim rankings, awards, store performance, or price/promotional claims. Google's Metadata policy (https://support.google.com/googleplay/android-developer/answer/9898842) also lists user testimonials and award or ranking imagery as violations, so Storify keeps featured badges, ratings, counts, and review quotes out of Google Play sets by default.
- Apple has no equivalent blanket rule for screenshots, but every claim must be accurate and current, and Apple's own badges, logos, and award artwork must not be reproduced.
- Localize extra overlay copy for each target language.
- Avoid stretched, blurry, or distorted imagery, inappropriate third-party marks, and unnecessary device imagery/store badges.
- Create useful alt text; Google recommends 140 characters or fewer.

## Key distinction

A **device screen size** and a **store export canvas** are not always the same thing. Render each screen replica at a real target device's logical size and scale factor (see `screen-reconstruction.md`), then compose the creative at an exact accepted store canvas. Never distort the UI to fit. For Google Play, some categories specify ranges and aspect ratios rather than per-model exact pixel dimensions; document the chosen export canvas accurately.
