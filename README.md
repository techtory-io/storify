# Storify — Claude Code Plugin

Storify turns a mobile application repository into a polished screenshot campaign for the Apple App Store and Google Play.

It inspects the codebase, identifies real product features, captures genuine app screens when a runnable environment is available, art-directs the compositions, exports device-specific assets, and validates the final files against explicit store/device profiles.

## Install from this GitHub repository

After publishing this repository to GitHub, users can install it from Claude Code:

```bash
claude plugin marketplace add YOUR_GITHUB_OWNER/storify
claude plugin install storify@storify-marketplace
```

Replace `YOUR_GITHUB_OWNER` with the GitHub account or organization that owns the repository.

Inside Claude Code, the plugin skill is invoked as:

```text
/storify:storify the codebase
```

Plugin skills are namespaced by the plugin name. The natural-language phrase also works:

```text
Let's storify the codebase.
```

## Test locally before publishing

From this directory:

```bash
claude plugin validate .
claude --plugin-dir .
```

Then invoke `/storify:storify` in the Claude Code session.

## Runtime dependencies

The included screenshot validator and contact-sheet generator use Python Pillow:

```bash
python -m pip install Pillow
```

Actual app capture also depends on the target project's build tools and available simulators/emulators. Storify inspects the repository and uses its existing build/capture workflow where possible; it does not fabricate app screens if the app cannot be run.

## Update the plugin

1. Make changes to `skills/storify/`.
2. Increment `version` in `.claude-plugin/plugin.json`.
3. Commit and push to GitHub.
4. Users can run `claude plugin update storify@storify-marketplace`.

## Store specifications

The bundled device profiles are baselines, not a substitute for current verification. Storify is instructed to re-check the official Apple and Google Play documentation before each production export.

- Apple: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- Google Play: https://support.google.com/googleplay/android-developer/answer/9866151
