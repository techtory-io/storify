# ASO playbook: competitors, keywords, and listing copy

This is the method for Phase 3 of `SKILL.md`. It produces `listing/aso-research.md` and the listing files. Work like an App Store Optimization lead: every choice is tied to evidence, and every number you write down is one you actually observed.

Two things decide installs: **being found** (keywords in the indexed fields) and **being chosen** (icon, name, subtitle or short description, first three screenshots, rating). Do both, in that order.

## 1. What each store indexes

| Field | App Store | Google Play |
|---|---|---|
| Name / title (30) | indexed, strongest weight | indexed, strongest weight |
| Subtitle (30) | indexed | not a field |
| Keyword field (100) | indexed, hidden from users | not a field |
| Short description (80) | not a field | indexed, shown under the title |
| Description (4,000) | **not indexed** for search; written for people | **indexed**; written for people and for search |
| Promotional text (170) | not indexed; editable without a new version | not a field |
| In-app purchase names, in-app event names | indexed | n/a |
| Developer name | indexed | indexed |
| Screenshot caption text | Apple reads text in screenshots for search; treat as a weak, unconfirmed signal | not confirmed |

Consequence: on Apple, put search terms in the name, subtitle, and keyword field, and never repeat a word across them (a word counts once). On Google, put the main terms in the title and short description and use them naturally a few times in the full description.

## 2. Competitor study

1. **Seed.** From Phase 1 you know what the app does. Write five to eight plain search phrases a person would type to find it ("habit tracker", "split bills with friends").
2. **Find the competitors.** For each phrase, look at the top results in both stores and keep the 5–8 apps that solve the same job for the same person. Include the category leaders and one or two smaller apps that rank well, because those show what works without a big brand.
   - App Store, no key needed: `https://itunes.apple.com/search?term=<phrase>&entity=software&country=<cc>&limit=25` returns name, description, rating, rating count, genres, screenshots, and price as JSON. `https://itunes.apple.com/lookup?id=<id>&country=<cc>` returns one app.
   - Google Play: fetch `https://play.google.com/store/search?q=<phrase>&c=apps&hl=<lang>&gl=<cc>` and each `https://play.google.com/store/apps/details?id=<package>&hl=<lang>&gl=<cc>` page.
   - Use the country and language of each market the user is launching in. Rankings differ by storefront.
   - Send only the generic search phrase. Do not put the user's app name, unreleased features, or anything from the repository into a request unless the app is already public under that name.
3. **Record for each competitor** in `aso-research.md`: name/title, subtitle or short description, rating and rating count, price model, category, the first three screenshot messages, whether it has a video, the words repeated in its title + subtitle/short description, its last update date, and what its low-star reviews complain about (those complaints are your differentiators when the app genuinely solves them).
4. **Read the pattern.** Which terms does every leader use (table stakes)? Which user need is described by nobody (the gap)? Which visual style do all of their screenshots share (so the campaign can look different)?

**If there is no network or the stores block the fetch:** ask the user for competitor names or listing URLs, or for an export from their ASO tool. If they have none, do the keyword work from the app's own vocabulary and write "competitor study not performed" at the top of `aso-research.md` and in the delivery report. Never describe a competitor's listing from memory.

## 3. Keyword research

### Build the candidate list

Collect terms from: the app's own UI strings, onboarding, and feature names; competitor titles, subtitles, and short descriptions; store search suggestions for each seed phrase (type-ahead suggestions are real queries); category and subcategory names; the problem, the outcome, the audience, the action verb, and common synonyms and misspellings.

### Score each term

| Column | How to fill it |
|---|---|
| Relevance (1–5) | Would a person searching this be satisfied by this app? Below 4, drop it. |
| Demand signal | Evidence only: it appears as a search suggestion; several ranking competitors use it in titles; the user's ASO tool gives a volume. Write which. |
| Competition | How many of the top 10 results have the exact term in the title, and how large they are (rating counts). |
| Evidence in app | The screen or feature that makes the term true. No evidence, no keyword. |
| Decision | title / subtitle / keyword field / short description / full description / screenshot headline / dropped |

**Do not invent search volumes, difficulty scores, or ranks.** Without a paid ASO tool there are no exact numbers; say "high / medium / low, inferred from …". If the user has AppTweak, Sensor Tower, AppFigures, MobileAction, Astro, or Apple Search Ads / Google Ads keyword data, ask for an export and use the real figures.

**"Hot" terms** are the ones with a demand signal and a small or weak set of title competitors, and long-tail phrases (three or more words) that leaders ignore. A new app wins long-tail first: prefer five specific phrases it can rank top-5 for over one head term it will rank 80th for.

### Terms that must not be used (legal and policy filter)

Run every candidate through this filter before it goes anywhere. This is what "safe to use" means; single words and short phrases are not protected by copyright, the real risks are trademark and store policy.

- **No other company's brand, app name, or product name** in any field, visible or hidden, including the Apple keyword field ("alternative to X", "like X", misspellings of X). Apple's guideline 2.3.7 and Google's impersonation and intellectual-property policies both prohibit it, and it gets listings rejected or removed.
- **No trademarked terms the developer does not own**, including ones that feel generic (many do: check). When a term might be a registered mark in the app's class, search it in the trademark database for each launch market (USPTO, EUIPO, WIPO Global Brand Database) and record the result. Storify's check is a screening step, not legal advice; say so in the report and flag any doubtful term for the user's decision.
- **No celebrity, character, franchise, song, film, or sports-league names** unless the user confirms they hold a license.
- **No Apple or Google product names used as if they were features of the app** beyond a factual compatibility statement (for example "Works with Apple Health"), and never in the name or icon.
- **No category the app does not belong to, and no feature it does not have.**
- **Apple keyword field:** no "app", no category name, no words already in the name or subtitle, no competitor names, no "free", no offensive terms.
- **Google Play, all text and graphics:** no "best", "#1", "top", "new", "free", "sale", "discount", "million downloads", no rankings, awards, or testimonials, no calls to action ("download now"), no emoji or repeated special characters in the title, no ALL CAPS unless it is the brand, no keyword lists or repeated terms.

Record the dropped terms and the reason in `aso-research.md`, so nobody re-adds them later.

## 4. Writing each field

Write per store and per locale. Count characters with `scripts/validate_listing.py`, not by eye.

### App Store

- **Name (30).** `Brand: Main Keyword Phrase` or `Brand - Main Keyword`. The brand stays readable in search results (they truncate), and the phrase carries the highest-value term.
- **Subtitle (30).** The benefit, using the second and third most valuable terms. No words from the name. Not a slogan that contains no search term.
- **Keyword field (100).** Comma-separated, no spaces after commas, singular forms, no repeats of words in the name or subtitle, no phrases that the store can build itself from single words (it combines words across name, subtitle, and keywords). Fill it to 95–100 characters. Each localization has its own field; some storefronts also index a second locale (for example the US store indexes English (US) and Spanish (Mexico)), which is extra keyword space for apps that are not localized into it. Note the opportunity; verify the current locale pairs before relying on it.
- **Promotional text (170).** The timely line: what is new, a seasonal use, a current offer where allowed. It sits above the description and can change without review of a new version.
- **Description (4,000).** Not indexed, so write for conversion. The first two or three lines are all most people read before "more": state who it is for, what it does, and the main outcome. Then short feature sections with plain headings, each a benefit followed by how it works; then trust (privacy, sync, platforms, support), then subscription terms where the app sells one (price, period, renewal, links to terms and privacy), which Apple requires.
- **What's New (4,000).** Lead with the user-visible change; one line of fixes. Draft it from the changelog or recent commits when the user asks.
- **Categories.** Primary category decides the charts the app can enter and affects browse traffic. Pick the one that matches what the app is; when two fit, prefer the less crowded one where the top apps have smaller rating counts. Secondary category is free extra coverage.
- **Also draft when relevant:** in-app purchase display names and descriptions (indexed), in-app event names (30), short (50) and long (120) descriptions, and custom product page ideas (one per audience or keyword theme).

### Google Play

- **Title (30).** Brand plus the main keyword phrase.
- **Short description (80).** One sentence: outcome plus the second keyword phrase. It shows in search and decides the tap. No promotional words, no call to action.
- **Full description (4,000).** Indexed. Open with a two-sentence summary that contains the main phrase. Use each primary term three to five times across the text in natural sentences, and secondary terms once or twice. Short paragraphs and simple lists with plain-text headings. Never a keyword list, never repeated blocks, never another app's name, never an unattributed testimonial.
- **Category and tags.** One category, and up to five tags chosen from Google's own list in Play Console (Store presence → Store settings → Manage tags). Tags are not free text: propose the five most likely names in priority order with the reason for each, and tell the user to pick the closest ones Play Console offers. Only tags that an unfamiliar user would find obviously true.
- **Also draft:** alt text for every graphic (140), release notes (500 per language), the promo video brief, and custom store listing ideas (by country, by pre-registration state, by ad campaign URL).

### Voice

Match the voice of the app's own copy found in Phase 1. Short sentences. Concrete nouns and verbs. One idea per sentence. No superlatives the product cannot prove, no health, financial, or legal promises, nothing the evidence table does not support.

## 5. Conversion checklist

What a person sees before they decide, in order of effect:

1. **Icon.** Recognizable at 60 px, one shape, no words, distinct from the competitors found in section 2. Storify reviews the existing icon and reports problems; it does not redesign it unless asked.
2. **Name + subtitle / short description.** Says what the app does without the screenshots.
3. **First three screenshots.** They appear in search results. Frame 1 states the main benefit with the main keyword; frames 2 and 3 show the core experience. In portrait, three are visible on iPhone search results; a landscape first screenshot shows alone.
4. **Rating and reviews.** At least 4.4 keeps conversion from dropping. Recommend the native review prompt after a success moment and replies to low-star reviews. Check whether the code already calls the review API and report what you find.
5. **Video.** Storify makes the App Store header and search results videos (5–30 s, looping, muted by default) and the Google Play intro video (YouTube, first 30 s autoplay muted) when the user chooses them: see `video-playbook.md`. An App Store app preview (15–30 s, autoplays muted) must be captured from the real app, so Storify does not make it. When no video was chosen, provide a shot list built from the same story as the screenshots: the first three seconds show the result, no logo intro, captions because sound is off.
6. **Feature graphic (Google Play), and header and search results images (App Store, iOS 27 or later).** See `store-requirements.md`. The App Store search results image is shown with the app in search, so test it together with the first screenshots.
7. **Localization.** Translate the listing and the screenshot headlines for each market, with keyword research redone per language: translated keywords are rarely the searched ones.
8. **Size, price, permissions, privacy labels.** Report anything in the code that will look bad on the listing (large bundle, broad permissions, tracking SDKs that affect the privacy label).

### After launch

Give the user a short testing plan in `aso-research.md`: one variable per test, in this order: icon, first screenshot, subtitle or short description, screenshot order, video. Apple: Product Page Optimization (up to three treatments) and custom product pages. Google: Store listing experiments. Review keyword ranks every two to four weeks and replace keyword-field terms that never rank.
