# Storify — App Store & Google Play screenshot generator for Claude Code

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-1.0.0-informational)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2)

**Storify is a Claude Code plugin that turns your mobile app's codebase into a finished set of store screenshots for the Apple App Store and Google Play.**

Open your app repository in Claude Code, say *"storify the codebase"*, and Storify will read the code, capture real screens from the running app, design a screenshot campaign around your brand, export every required size, and validate the files against the store rules.

It works with React Native, Expo, Flutter, and native iOS and Android projects.

## Contents

- [Quick start](#quick-start)
- [What Storify does](#what-storify-does)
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

**2. Install the one Python dependency** (used to validate and preview the exports)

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
| 2. Plan the story | Picks 5–7 frames that each make one point, and writes short headlines backed by evidence in the code. |
| 3. Capture | Runs the app on a simulator or emulator and captures genuine screens, using your existing Maestro, Detox, or build workflow where there is one. |
| 4. Art direct | Composes each frame in editable HTML/CSS/SVG using your app's own colors, fonts, and logo. |
| 5. Export | Renders each device family at exact pixel dimensions, flattened with no alpha channel. |
| 6. Validate | Checks every file against a named store/device profile and builds a contact sheet for review. |

## What you get

```text
output/store-screenshots/
├── creative-brief.md        # app summary, brand references, screenshot sequence
├── evidence-map.md          # every headline traced to a real screen or file
├── alt-text.md              # alt text for each screenshot
├── validation-report.md     # pass/fail per device profile
├── raw/                     # untouched original app captures
├── source/                  # editable HTML/CSS/SVG compositions
├── preview/contact-sheet.jpg
├── app-store/iphone/<locale>/01-...jpg
└── google-play/phone/<locale>/01-...png
```

iPad, tablet, foldable, landscape, and extra-locale folders are added when your app supports them or you ask for them.

## Example prompts

```text
/storify:storify this Expo app for the App Store and Google Play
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
- A way to run your app: the iOS Simulator, an Android emulator, or a connected test device, plus your project's normal build tools

If the app cannot be run, Storify still produces the creative brief and tells you exactly what blocked the capture. It will not invent screens to fill the gap.

## Validate screenshots yourself

The validator and contact-sheet scripts work on their own, with or without Claude. From this repository:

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

- **Real screens only.** Storify captures the running app. It never fabricates UI, charts, metrics, or testimonials.
- **No unsupported claims.** Every headline must be backed by the code, the shipped UI, or something you provided. No invented ratings, awards, or user counts.
- **Your brand, not a template.** Compositions are built from your app's actual palette, typography, and assets.
- **Your project stays safe.** Storify does not overwrite app source, commit, change dependencies, touch production accounts, or upload to the stores without your permission.
- **No approval promises.** Storify checks the published technical requirements. Only Apple and Google decide what gets accepted.

## FAQ

**Does Storify upload screenshots to App Store Connect or Google Play Console?**
No. It produces the files and a validation report. You upload them.

**Which frameworks are supported?**
Any mobile project Claude Code can build and run locally, including React Native, Expo, Flutter, native iOS (Swift/SwiftUI), and native Android (Kotlin/Java). Storify inspects the project first and does not assume a framework.

**Can it generate localized screenshots?**
Yes. Ask for the locales you want. Each locale is exported as its own set, and the in-app UI language is kept consistent with the overlay copy.

**Do I need a Mac?**
Only for iOS captures, since the iOS Simulator requires macOS. Android captures work anywhere the Android emulator runs.

**Can I edit the designs afterwards?**
Yes. The editable HTML/CSS/SVG sources are in `output/store-screenshots/source/`.

**Will it change my app's code?**
Not without asking. If a screen needs a demo route or fixture, Storify proposes the smallest temporary change and waits for your permission.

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
