# Store listing files

Phase 3 writes these files under `storify/listing/`:

```text
listing/
├── aso-research.md                 # competitors, keyword table, dropped terms, testing plan
├── listing.json                    # every text field, machine-checkable (format below)
├── app-store-<locale>.md           # the same fields, laid out for copy-paste into App Store Connect
├── google-play-<locale>.md         # the same fields, laid out for copy-paste into Play Console
└── submission-checklist.md         # every required and optional item, with status
```

## listing.json

`scripts/validate_listing.py` reads this file. One entry per store and locale. Leave a field out when it does not apply; do not write placeholder text.

```json
{
  "app_store": {
    "en-US": {
      "name": "",
      "subtitle": "",
      "keywords": "",
      "promotional_text": "",
      "description": "",
      "whats_new": "",
      "primary_category": "",
      "secondary_category": "",
      "support_url": "",
      "marketing_url": "",
      "privacy_policy_url": "",
      "copyright": "",
      "in_app_events": [{"name": "", "short_description": "", "long_description": ""}]
    }
  },
  "google_play": {
    "en-US": {
      "title": "",
      "short_description": "",
      "full_description": "",
      "category": "",
      "tags": [],
      "release_notes": "",
      "feature_graphic_alt": "",
      "video_url": "",
      "contact_email": "",
      "website": "",
      "privacy_policy_url": ""
    }
  }
}
```

URLs, email, and copyright come from the repository or the user. Never invent them; leave them out and mark them "needed from you" in the checklist.

## Per-store markdown

Each field gets its text in a fenced block (so it copies cleanly), the character count against the limit, and one line saying which keywords it carries and why. End each file with the alternatives that were considered for the name/title and subtitle/short description (two each), so the user can A/B test them.

## submission-checklist.md

One table per store. Status is one of: **ready** (file or text produced, with its path), **needed from you** (say exactly what), **not applicable** (say why), **recommended** (optional, with the expected benefit).

### App Store Connect

| Item | Required? | Limit / spec |
|---|---|---|
| Name | required | 2–30 characters |
| Subtitle | optional, strongly recommended | 30 |
| Keywords | required | 100 (bytes), comma-separated |
| Description | required | 4,000 |
| Promotional text | optional | 170 |
| What's New | required from the second version | 4,000 |
| Screenshots, iPhone medium display | required | 1–10, exact sizes |
| Screenshots, iPhone large display | optional (scaled from medium if absent) | 1–10 |
| Screenshots, iPhone Duo outer + inner | required from April 2027 with the iOS 27.1 SDK; optional before | 1–10 each |
| Screenshots, iPad 13-inch | required if the app runs on iPad | 1–10 |
| Screenshots, iPad 11-inch and older sizes | optional (scaled from 13-inch) | 1–10 |
| Screenshots, Mac / Apple TV / Vision Pro / Watch | required if the app runs there | per family |
| Product page header image | optional, recommended (shown on iOS 27 / iPadOS 27 or later) | 3840 × 1646, PNG, no alpha; key art inside the 1646 × 661 safe area |
| Product page header video / search results video | optional, in place of the image | 5–30 s, 30 or 60 fps, .mov/.m4v/.mp4, same canvas as the image; loops, muted by default; set the poster frame in App Store Connect |
| Search results image | optional, recommended (as above) | 3:2, 1920 × 1280 to 3840 × 2560, PNG or JPEG, no alpha; key art inside the safe area |
| Universal creative asset | optional, replaces the two above | 5244 × 2950, PNG, no alpha |
| App previews | optional | up to 3 per size and locale, 15–30 s, ≤ 500 MB |
| App icon | required (in the build, 1024 × 1024, no alpha) | |
| Primary category | required | |
| Secondary category | optional | |
| Age rating questionnaire | required | |
| Privacy policy URL | required | |
| App privacy ("nutrition label") answers | required | derived from the SDKs and data use found in code; user confirms |
| Support URL | required | must lead to contact information |
| Marketing URL | optional | |
| Copyright | required | |
| Price and availability, tax category | required | |
| App Review contact, notes, demo account | required when sign-in is needed | |
| Export compliance (encryption) | required | |
| Content rights declaration | required when third-party content is shown | |
| In-app purchases / subscriptions metadata and review screenshot | required when sold | |
| In-app events | optional | name 30, short 50, long 120 |
| Custom product pages | optional | |
| Product page optimization test | optional | up to 3 treatments |
| Localizations | optional, recommended per market | |

### Google Play Console

| Item | Required? | Limit / spec |
|---|---|---|
| App name | required | 30 |
| Short description | required | 80 |
| Full description | required | 4,000 |
| App icon | required | 512 × 512, 32-bit PNG, ≤ 1,024 KB |
| Feature graphic | required | 1024 × 500, JPEG or 24-bit PNG, no alpha |
| Phone screenshots | required | 2–8; 4+ at 1080 × 1920 or larger for recommendation surfaces |
| 7-inch tablet screenshots | optional, needed for large-screen quality surfaces | 4–8, 9:16 or 16:9, 1,080–7,680 px |
| 10-inch tablet screenshots | optional, as above | 4–8 |
| Chromebook screenshots | optional | 4–8 |
| Foldable screenshots | optional | 3–8: 1:1 inner, 4:3 inner, 10:16 outer |
| Wear OS / Android TV (+ 1280 × 720 banner) / Automotive / XR | required if the app targets them | per form factor |
| Preview video (intro video) | optional, recommended (important for games) | public or unlisted YouTube URL, ads off; Storify renders the file, the user uploads it |
| Alt text for graphics | optional, recommended | 140 each |
| App category | required | |
| Tags | optional, recommended | up to 5 from Google's list |
| Contact email | required | |
| Website, phone | optional | |
| Privacy policy URL | required | |
| Data safety form | required | derived from code; user confirms |
| Content rating questionnaire | required | |
| Target audience and content | required | |
| Ads declaration | required | |
| App access (test credentials for review) | required when sign-in is needed | |
| Government, financial, health declarations | required when applicable | |
| Release notes | optional, recommended | 500 per language |
| Custom store listings | optional | |
| Store listing experiments | optional | |
| Localized listings | optional, recommended per market | |

Re-check both tables against the live console help pages listed in `store-requirements.md` on every run; add or remove rows when the stores change them.
