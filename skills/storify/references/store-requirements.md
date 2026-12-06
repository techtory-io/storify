# Store asset and listing requirements and official references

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
- Optional iPhone large display (Dynamic Island): 1320 × 2868, 1290 × 2796, or 1260 × 2736. When absent, App Store Connect scales the medium set.
- iPhone Duo has two display sets: outer display 1398 × 2034 (landscape 2034 × 1398) and inner display 2007 × 2853 (landscape 2853 × 2007). The page says these become required starting April 2027 for apps built with the iOS 27.1 SDK or later, and that submitting them earlier shows a badge on the product page. Re-check the dates on every run.
- Optional iPad 11-inch: 1668 × 2420, 1668 × 2388, 1640 × 2360, 1512 × 2316, or 1488 × 2266. It falls back to the 13-inch set.
- Older families (Face ID, Home Button iPhones; 12.9-, 10.5-, 9.7-inch iPads) are scaled from the sets above; produce them only on request, from the live table.
- Mac, Apple TV, Apple Vision Pro, and Apple Watch apps have separate screenshot requirements; fetch the current exact requirements if those targets are present.

## Apple App Store header and search results images (creative assets)

Official sources: https://developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications and https://developer.apple.com/help/app-store-connect/manage-app-information/manage-your-app-store-assets

Current baseline from the official pages:

- Creative assets are optional and separate from screenshots and app previews. They are available for iOS and iPadOS apps and games, to people running iOS 27 or iPadOS 27 or later. Apple describes them as showing the app's overall value, brand, or excitement, "distinct from the in-use functionality requirement" of screenshots and previews.
- In App Store Connect they are under Product Page Information, in the **Header and Search Results** tab (then **Header** or **Search Results**). They can also be uploaded in Asset Library and from custom product pages, product page optimization tests, and in-app events. Approved assets can replace the live ones without a new app version.

| Placement | Aspect ratio | Resolution (px) | Art safe area (px) | Formats |
|---|---|---|---|---|
| Product page header | 21:9 | 3840 × 1646 | 1646 × 661 (x: 1097, y: 493) | .png |
| Search results | 3:2 | min 1920 × 1280, max 3840 × 2560 | max 2168 × 1030 (x: 836, y: 765) | .jpeg, .jpg, .png |
| Universal asset (both placements) | 16:9 | 5244 × 2950 | 1402 × 962 (x: 1921, y: 660) | .png |

- Images cannot contain alpha channels or transparency.
- Apple's layout guidance: keep key artwork inside the art safe area so it stays visible on every device and orientation, and extend background art across the full canvas. Apple offers downloadable templates on the specifications page.
- "Use header asset in search results" is available only for a universal asset. Otherwise each placement needs its own image.
- Apple publishes no file-size limit, count, or text rule for these images. Storify makes one per placement per locale and keeps text to one short line or none. The search results safe area is Apple's figure for the maximum resolution; Storify exports that size.
- Both placements also accept video: same aspect ratios and resolutions, 30 or 60 fps, 5–30 seconds, .mov, .m4v, or .mp4. Videos loop continuously in both placements. They are muted by default: in search results they cannot be unmuted, on the product page people can unmute them. A poster frame is set in App Store Connect and applies everywhere the asset is used. Apple publishes no codec, bit rate, file size, or audio rule, and states the art safe area for images only. The universal asset is image-only. Storify makes both videos when the user chooses them, at a length the user picks inside 5–30 seconds, as H.264 .mp4 at 30 fps, and applies the image safe areas to them (`references/video-playbook.md`; profiles `apple-product-page-header-video` and `apple-search-results-video`).
- The App Store Connect Preview button shows the assets on iPhone and iPad in each orientation and language. Storify cannot reproduce that preview; the user should check it before submitting.

## Google Play phone screenshots

Official source: https://support.google.com/googleplay/android-developer/answer/9866151

Current baseline from the official page:

- Upload 2–8 phone screenshots.
- PNG or JPEG, up to 8 MB each.
- Each side must be between 320 px and 3,840 px.
- For standard phone and tablet screenshots, the longer side cannot exceed 2.3 times the shorter side.
- At least two screenshots across device types are needed to publish.
- Use 9:16 portrait and/or 16:9 landscape to show the app experience.
- For apps, Google highly recommends at least four screenshots with minimum 1080 × 1920 portrait or 1920 × 1080 landscape resolution to be eligible for recommendation surfaces.
- Google does **not** prescribe one unique exact pixel resolution for every phone model. The Skill selects a repeatable exact export canvas such as 1080 × 1920 and validates that it falls within the live rules. It must not claim that this is the mandated native resolution for every Android device.

## Google Play feature graphic, icon, and video

- **Feature graphic: required to publish.** 1024 × 500 px, JPEG or 24-bit PNG, no alpha. It is also the cover image of the preview video.
- Google gives no pixel values for the cutoff zones: keep the logo, name, line, and main visual near the center and let only background reach the edges. Storify keeps key content inside the central 60% of the width and 70% of the height.
- Guidance for its content: vivid colors, not pure white, black, or dark gray; do not reuse prominent app-icon branding; no fine detail; no device imagery; no third-party trademarks; no store badges; no ranking, award, testimonial, price, or promotional wording ("Best", "#1", "Top", "New", "Free", "Sale", "Discount", "Million Downloads"); localize the text; alt text of 140 characters or fewer.
- **App icon: required.** 512 × 512 px, 32-bit PNG with alpha, at most 1,024 KB, no badges or text suggesting rank, price, or category. Storify reviews the existing icon; it does not create one unless asked.
- **Preview video (the intro video): optional, recommended, important for games.** One public or unlisted YouTube video URL (not a playlist or channel, no time parameter), ads off, not age-restricted, embeddable. Only the first 30 seconds autoplay, muted; show the real experience as early as possible within the first 10 seconds, and aim for at least 80% of the video to represent the user experience. Limit title screens, logos, and promotional content. No people interacting with the device, including fingers tapping. Copy may give context while muted but must not contain ranking, price, or promotional terms or a call to action; Google Play awards may be shown. Landscape and portrait are both supported; no black bars beside a portrait video. Localize the UI, copy, and audio, and add captions. Google gives no pixel size or length. Storify renders the file (1920 × 1080 by default, at the length the user picks, 30 seconds by default), a thumbnail, and an upload sheet; the user uploads it to YouTube (`references/video-playbook.md`; profiles `google-play-preview-video-landscape` and `-portrait`).
- **Android TV banner:** 1280 × 720 px, JPEG or 24-bit PNG, required for TV-enabled apps.

## Google Play tablets and Chromebooks

- Play Console has separate slots for 7-inch tablets, 10-inch tablets, and Chromebooks. The help page groups them as large screens with one rule set and gives no per-slot sizes.

- For Chromebook and tablet large-screen listings, add at least four screenshots.
- Each side is currently between 1,080 px and 7,680 px.
- Use 9:16 portrait or 16:9 landscape.
- Keep additional headline text toward the central safe area because it may be cropped in some Play surfaces.
- Google does not prescribe one unique exact pixel resolution per tablet model. The Skill selects and documents a fixed canvas inside these constraints (baseline 1440 × 2560 portrait or 2560 × 1440 landscape).

## Google Play foldables

- Upload 3–8 foldable screenshots, PNG/JPEG, up to 8 MB each, with each side 960–3,840 px.
- For apps, include at least one square 1:1 unfolded inner-screen image, at least one 4:3 landscape unfolded-wide inner-screen image, and at least one 10:16 portrait folded outer-screen image.
- Replicate the adaptive layout the code defines for foldable window sizes. Do not simply stretch or crop the phone screenshot to fake a foldable layout.
- Up to five further foldable screenshots may use 4:3, 3:4, 16:10, 10:16, 1:1, 16:9, or 9:16.
- Games: at least one 1:1 inner, one 4:3 or 3:4 inner, and one 16:10 or 10:16 outer screenshot.

## Google Play other device types

- Wear OS: at least one current app screenshot, square 1:1, minimum 384 × 384 px, app interface only—no device frame, marketing overlays, external graphics, or decorative background.
- Android TV: at least one screenshot is required before publishing; check the current Android TV asset guidance.
- Android Automotive OS: screenshot requirements depend on app category. When screenshots are required/provided, the current guidance calls for at least two 800 × 1280 portrait and two 1024 × 768 landscape screenshots.
- Android XR: 4–8 screenshots, 8:5 aspect ratio, up to 8 MB each; recommended 3840 × 2400, minimum 1920 × 1200.

## Listing text limits

Apple sources: https://developer.apple.com/help/app-store-connect/reference/app-information/app-information and https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
Google sources: https://support.google.com/googleplay/android-developer/answer/9859152 , https://support.google.com/googleplay/android-developer/answer/9898842 (Metadata policy), https://support.google.com/googleplay/android-developer/answer/9859673 (category and tags)

| Store | Field | Limit | Notes |
|---|---|---|---|
| App Store | Name | 2–30 characters | |
| App Store | Subtitle | 30 | |
| App Store | Keywords | 100 bytes | comma-separated; each keyword longer than two characters |
| App Store | Promotional text | 170 | can change without a new version |
| App Store | Description | 4,000 | required |
| App Store | What's New | 4,000 | required from the second version |
| App Store | App previews | up to 3 per device size and locale | 15–30 s, at most 500 MB, .mov/.m4v/.mp4; resolutions per family at https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications |
| Google Play | App name | 30 | no emoji, no repeated special characters, no ALL CAPS unless the brand, no rank/price/promotion wording |
| Google Play | Short description | 80 | no promotional wording, no call to action, no unnecessary keywords |
| Google Play | Full description | 4,000 | repetitive or irrelevant keywords can lead to suspension; no unattributed or anonymous testimonials |
| Google Play | Tags | up to 5 | chosen from Google's list in Play Console, not free text |
| Google Play | Alt text | 140 | per graphic |

`scripts/validate_listing.py` checks these limits. The full required/optional item list is in `store-listing-template.md`.

## Content and presentation guidance

Official source: https://support.google.com/googleplay/android-developer/answer/13393723

- Screenshots must accurately depict the current in-app/in-game experience. Storify's screens are rendered from source code, so this depends on replica fidelity: the user should compare them with the real app before submitting.
- Use taglines only when necessary and keep extra text minimal; Google's guidance is that taglines take no more than 20% of the image, that the first three screenshots prioritize the UI, and that screenshots carry no calls to action ("Download now", "Install now", "Try now").
- Do not claim rankings, awards, store performance, or price/promotional claims. Google's Metadata policy (https://support.google.com/googleplay/android-developer/answer/9898842) also lists user testimonials and award or ranking imagery as violations, so Storify keeps featured badges, ratings, counts, and review quotes out of Google Play sets by default.
- Apple has no equivalent blanket rule for screenshots, but every claim must be accurate and current, and Apple's own badges, logos, and award artwork must not be reproduced.
- Localize extra overlay copy for each target language.
- Avoid stretched, blurry, or distorted imagery, inappropriate third-party marks, and unnecessary device imagery/store badges.
- Create useful alt text; Google recommends 140 characters or fewer.

## Key distinction

A **device screen size** and a **store export canvas** are not always the same thing. Render each screen replica at a real target device's logical size and scale factor (see `screen-reconstruction.md`), then compose the creative at an exact accepted store canvas. Never distort the UI to fit. For Google Play, some categories specify ranges and aspect ratios rather than per-model exact pixel dimensions; document the chosen export canvas accurately.
