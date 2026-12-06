# App capture toolbox

This is a discovery checklist, not a list of commands to run blindly. Inspect the repository and installed tooling before choosing a path.

## Before attempting a build

- Read the repository's own development documentation and package scripts.
- Identify the exact app target and build configuration.
- Check whether the project already contains UI tests, seeded test accounts, demo fixtures, deep links, screenshot scripts, or a development build.
- Confirm that the required SDKs, simulators/emulators, runtimes, and native dependencies are installed.
- Prefer existing project workflows. Do not modify lockfiles or install packages just to make a screenshot unless the user authorizes it.

## React Native / Expo

- Inspect Expo config, `package.json`, native `ios/` and `android/` folders, config plugins, and existing EAS profiles.
- Do not assume Expo Go can run the app; native modules may require a development or production build.
- Prefer an existing development build and existing E2E test flow.
- Use seeded demo accounts and deterministic fixtures. Never use a real customer's account as a screenshot fixture.
- Deep-link or navigate to the actual implemented route. Avoid injecting a fake React component solely to imitate a screen.

## iOS / iPadOS

- Prefer the repository's supported Xcode scheme and an appropriate Simulator device.
- Verify app state, orientation, dynamic type/layout behavior, and status-bar appearance.
- Capture through Simulator or `xcrun simctl io <device> screenshot <file>` when available.
- Check that the simulator model/resolution maps to a currently accepted App Store Connect display size.

## Android

- Prefer the existing Gradle variant and Android Emulator profile.
- Use `adb devices` to identify the intended emulator and target it explicitly if more than one device is connected.
- Capture only after the app is fully loaded and all system prompts are dismissed.
- Google recommends genuine app experience screenshots and provides guidance for phone, tablet, and foldable emulator profiles.

## Flutter, native, and web apps

- Use the project's documented build/run process and capture on a real supported target.
- For web apps, use a real running build in a browser at the intended viewport, not a static redraw of components.
- For Flutter and native apps, use the actual runtime UI and platform simulator/emulator.

## Capture manifest

Maintain a small manifest for each raw capture with:

- File name.
- Device or viewport and pixel dimensions.
- OS/platform and app build/commit when known.
- Route or user journey used to reach the screen.
- Locale.
- Demo fixture identifier (never credentials).
- Date captured.
- Any known differences from production.

If the running app differs from the intended production release, state that in the manifest and delivery report.
