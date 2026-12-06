# Storify — App Store & Google Play screenshot generator for Claude Code

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-2.0.0-informational)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2)

**Storify is a Claude Code plugin that turns your app's codebase into a finished set of store screenshots for the Apple App Store and Google Play, without running the app.**

Open your app repository in Claude Code, say *"storify the codebase"*, and Storify will read the UI code, rebuild each screen as a temporary HTML replica, render it in a headless browser, design a screenshot campaign around your brand, export every required size, validate the files against the store rules, and delete the temporary code.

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

Storify writes everything to `output/store-screenshots/` in your project.

## What Storify does

| Step | What happens |
| --- | --- |
| 1. Understand | Reads manifests, navigation, screens, strings, and theme files to find the features your app really ships. |
| 2. Ask you | Runs a short creative interview: device style (realistic 3D phone, flat frame, or frameless), visual mood, background, how many 45° showcase frames, and whether the app has been featured or has a rating worth showing. |
| 3. Plan the story | Picks 5–7 frames that each make one point, and writes short, benefit-led headlines using the terms people search for, backed by evidence in the code. Sets a strict visual hierarchy: one dominant headline, the screen as proof, one supporting line. |
| 4. Rebuild screens | Translates each screen's code (layout, tokens, strings, assets, demo data) into a temporary HTML/CSS/JS replica and renders it at device resolution in a headless browser. |
| 5. Art direct | Composes each frame in editable HTML/CSS/SVG using your app's own colors, fonts, and logo, plus showcase frames for every store and device with screens on devices tilted 45° and blurred pieces of your app's own UI floating in the background. |
| 6. Export | Renders each device family at exact pixel dimensions, flattened with no alpha channel. |
| 7. Validate | Checks every file against a named store/device profile and builds a contact sheet for review. |
| 8. Clean up | Deletes the temporary replica code. Your app's source is never touched. |

## How screens are made

1. Storify reads a screen's component tree, theme tokens, localized strings, and assets, and resolves every value to a literal.
2. It writes a self-contained HTML replica at the device's logical size (for example 402×874 for an iPhone), loading your real fonts, icons, and images straight from the repository.
3. `render_html.py` renders it at the device scale factor (3× gives 1206×2622) by driving a headless Chromium browser over the DevTools protocol, using only the Python standard library.
4. Storify compares the image with the code against a fidelity checklist and fixes differences.
5. The rendered screens are placed into the store compositions, and the replica code is deleted.

Demo content comes from fixtures, previews, and mock data already in your repository. Where there is none, Storify writes neutral sample content that fits your data model and lists it in the evidence map.

## What you get

```text
output/store-screenshots/
├── creative-brief.md        # app summary, brand references, screenshot sequence
├── device-matrix.md         # each store/device target and its exact dimensions
├── evidence-map.md          # every headline and screen traced to source files, plus approximations
├── alt-text.md              # alt text for each screenshot
├── validation-report.md     # pass/fail per device profile
├── screens/                 # app screens rendered from code, at device resolution
├── source/                  # editable HTML/CSS/SVG store compositions and the showcase kit
├── preview/contact-sheet.jpg
├── app-store/iphone/<locale>/01-hero.png, 02-...png
└── google-play/phone/<locale>/01-hero.png, 02-...png
```

Each store/device/locale folder contains the story frames and its own showcase frames: an opening hero with one device tilted 45°, and a multi-screen frame, by default.

### Featured badges and ratings

Storify cannot see your store listing, so it asks. If the app has been featured or you want the rating shown, give the exact wording and figures and Storify prints them as supplied. It never estimates them. They go in the App Store set only by default, because Google Play's policy does not allow awards, rankings, ratings, testimonials, or download counts in screenshots.

iPad, tablet, foldable, landscape, and extra-locale folders are added when your app supports them or you ask for them.

## Example prompts

```text
/storify:storify this Expo app for the App Store and Google Play
```

```text
Storify this app. We were App of the Day in March and we're at 4.8 stars, show that.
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
| App Store | iPad 13-inch | 2064×2752 or 2048×2732 | 1–10 |
| Google Play | Phone | 1080×1920 | 2–8 |
| Google Play | Tablet / Chromebook | 1440×2560 | 4–8 |
| Google Play | Foldable, inner square | 1600×1600 | 1–8 |
| Google Play | Foldable, inner wide | 1920×1440 | 1–8 |
| Google Play | Foldable, outer | 1200×1920 | 1–8 |
| Google Play | Wear OS | 512×512 | 1–8 |

Landscape profiles exist for iPhone (medium display), iPad, and Google Play phone and tablet. Google Play files are limited to 8 MB each.

Apple sizes are official accepted resolutions. Google Play sizes are canvases chosen to fit Google's allowed ranges, since Google does not mandate one exact resolution per device.

These profiles are baselines last checked on 2026-12-06. Store rules change, so Storify re-checks the official pages before each production export:

- [Apple screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)
- [Google Play preview asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151)

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Python 3 with [Pillow](https://pypi.org/project/pillow/)
- Any Chromium-based browser: Chrome, Edge, Brave, or Chromium. If none is installed, `npx playwright install chromium` downloads a private copy.

That is the whole list. You do not need Xcode, Android Studio, an SDK, a simulator, an emulator, a device, Node.js, or a working build of your app.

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

The validator checks image count, exact pixel dimensions, file size, and that no image has an alpha channel.

## Principles

- **Replicate, never invent.** Every screen is a translation of your real code. Storify never adds a screen, control, chart, metric, or testimonial that the code does not contain.
- **Honest about the method.** The report says the screens were rendered from code and lists every approximation, so you can check them against the real app.
- **No unsupported claims.** Every headline must be backed by the code, the shipped UI, or something you provided. Ratings, awards, and user counts appear only when you supply the exact facts.
- **Your brand, not a template.** Compositions are built from your app's actual palette, typography, and assets.
- **Your project stays safe.** Replica code lives in a temporary work folder and is deleted at the end. Storify does not modify app source, commit, change dependencies, touch production accounts, or upload to the stores without your permission.
- **No approval promises.** Storify checks the published technical requirements. Only Apple and Google decide what gets accepted.

## FAQ

**Does Storify upload screenshots to App Store Connect or Google Play Console?**
No. It produces the files and a validation report. You upload them.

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
Yes. The editable HTML/CSS/SVG store compositions are in `output/store-screenshots/source/`. Only the temporary screen replicas are deleted; ask Storify to keep them if you want them too.

**Will it change my app's code?**
No. Storify only reads your code. Everything it writes goes under `output/store-screenshots/`.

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

## License

[MIT](LICENSE)
