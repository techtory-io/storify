# Visual hierarchy and conversion copy

A store screenshot is read in about a second, usually as a thumbnail a third of a phone screen wide. The viewer does not choose what to read; size, weight, color, and position choose for them. Decide the reading order first, then pick words, then set the type so the order cannot be missed.

## 1. Decide the reading order of every frame

Give each frame exactly this order, and nothing else:

| Order | Element | Job | How it wins attention |
|---:|---|---|---|
| 1 | **Headline** | The one benefit. Must make sense alone. | Largest, heaviest, highest contrast, top of the canvas |
| 2 | **The screen** (on its device) | Proof that the benefit is real | Largest object, strongest color and detail |
| 3 | **Supporting line** | One fact that makes the headline concrete | About 40% of headline size, lighter weight, lower contrast |
| 4 | **Small proof** (optional) | Rating, laurel, a short label or callout | Smallest, placed apart, accent color allowed |

Rules:

- **Three text levels at most** (headline, supporting line, small proof). If a fourth is needed, the frame has two messages; split it.
- **Each level must differ clearly from the next**: at least 2× in size between headline and supporting line, plus a change of weight or color. Two elements of similar size and weight compete, and the viewer reads neither.
- **Only the headline survives the thumbnail.** At search-result size a supporting line is a grey bar. Never put information the viewer needs in level 3 or 4.
- **One accent per frame.** Use the accent color on the one word or number that carries the benefit, or on the small proof; not both, and never on a whole sentence.
- **Position follows reading direction.** Top-left to bottom-right for left-to-right locales; mirror for right-to-left. Headline at the top (where store crops and overlays are least likely), device below or beside it, small proof near the headline or in a quiet corner.
- **Background elements are level zero.** Floating pieces, shapes, and patterns must be lower in contrast than everything above. If one catches the eye before the headline, blur or fade it more.

## 2. Write copy that converts

### What goes on which frame

- **Frame 1 answers "what is this and why do I want it?"** It is often the only frame seen. Use the app's core benefit in the words people search with.
- **Frames 2–3 carry the two strongest features.** Search results and listing headers show roughly the first three portrait frames; everything important goes there.
- **Later frames each add one new reason**: a differentiator, depth, trust, then a close. Never repeat a benefit in different words.

### Headline rules

- **Two to five words. Three lines at most.** If it needs a comma, it is two headlines.
- **Lead with a verb or the outcome**, addressed to the viewer: "Track every expense", "Sleep better tonight", "Plan trips together". Not the feature's name ("Expense Tracking Module"), not the company's voice ("We help you…").
- **Benefit first, feature second.** The headline says what the user gets; the supporting line may say how ("Track every expense" / "Scan a receipt and it files itself").
- **Be specific.** Numbers, time, and concrete nouns beat adjectives: "Budget in 5 minutes a week" beats "Easy budgeting". Use a number only when the code or the user supports it.
- **Use the searcher's words.** Take the category terms people type to find this kind of app (from the app's own store description, keywords field, onboarding copy, and feature names in the code) and use the most important one in the frame 1 headline and one distinct term in each later headline. This keeps the message matched to the search that brought the viewer, and store search is reported to read text in screenshots, so it may help discovery too; treat that as a possible bonus, not a reason to stuff keywords.
- **One keyword per headline, used naturally.** A headline that reads like a tag list converts worse than one without keywords.
- **Match the app's voice** as found in its own UI strings: playful apps can be playful, a banking app should not be.

### Words that help, when they are true

| Intent | Words |
|---|---|
| Speed and ease | instantly, in seconds, one tap, automatic, effortless, simple |
| Control | track, plan, organize, manage, customize, your way |
| Outcome | save, learn, sleep, focus, earn, finish, never miss |
| Completeness | every, all your, in one place, anywhere, offline |
| Trust | private, secure, on your device, no account needed |
| Togetherness | share, together, with friends, family |

Use a word only when the code proves it ("offline" needs an offline mode; "private" needs the data model to support the claim).

### Words to avoid

- **Empty superlatives:** best, ultimate, revolutionary, amazing, next-gen, powerful, smart.
- **Calls to action and store talk:** "Download now", "Install now", "Try it", "Get it today". Google Play does not allow them in screenshots, and they waste the headline on both stores.
- **Price and promotion:** free, sale, discount, % off, new, limited time. Not allowed on Google Play; on the App Store they go stale and may be wrong per country.
- **Rankings and counts** unless supplied in the creative interview, and never on Google Play.
- **Jargon and internal names** the viewer has not learned yet, unless the feature name is itself the search term.
- **Health, money, or safety promises** the product cannot guarantee.

### Supporting line

Optional. One short sentence or fragment, at most about eight words, that adds a fact: the how, the scope, or the number. If it only rephrases the headline, delete it.

### Localization

Rewrite headlines per locale; do not translate word for word. Use that market's search terms, keep the word count rule (German and Finnish need shorter ideas, not smaller type), and re-check line breaks in every language.

## 3. Set the type

The kit provides the scale as classes sized in `vw`, so the same markup works on every canvas (a composition's viewport width is the canvas width).

| Class | Role | Size | Weight | Tracking | Line height | Color |
|---|---|---|---|---|---|---|
| `sk-h1` | Headline | 12vw (range 10–15vw) | 800–900 | −0.035em | 0.98 | Strongest contrast with the background |
| `sk-h1 sk-h1-long` | Headline of 5+ words or long words | 9.5vw | 800 | −0.03em | 1.02 | same |
| `sk-sub` | Supporting line | 4.4vw | 500 | −0.005em | 1.25 | Same hue, about 70–75% opacity |
| `sk-kicker` | Small label above the headline | 2.9vw | 700 | 0.14em, uppercase | 1.2 | Accent or 70% opacity |
| `sk-note` | Callout or annotation | 2.9vw | 600 | 0 | 1.25 | 80% opacity |
| `sk-accent` | The one emphasized word | inherits | inherits | inherits | inherits | `--sk-accent` |

Rules:

- **Font:** the app's own brand typeface for the headline when the repository contains it and its license allows; otherwise the platform face the app uses. One family for everything is safest; a second family only if the brand uses two. Never more.
- **Headline size:** fit the longest word on one line at the largest size in the range. Shorten the words before shrinking the type. On landscape and tablet canvases use about 60% of the phone values (`sk-landscape` on `body` does this).
- **Minimum size for any text: 2.6vw.** Smaller than that is illegible on the listing page.
- **Line breaks are design.** Break by meaning ("Track every / expense"), never leave one short word alone on the last line, and keep each line under about 14 characters at headline size.
- **Alignment:** left-align (right-align for RTL) beside or above an off-center device; center only when the device is centered. Do not mix alignments within a frame.
- **Margins:** keep text at least 7% of the canvas width from the side edges and 5% of the height from the top, and keep the headline block in the top 30% of a portrait canvas.
- **Contrast:** headline at least 7:1 against the area behind it, supporting line at least 4.5:1. On gradients or busy areas, move the text or calm the background; do not add outlines or heavy text shadows.
- **Color roles, used the same way on every frame:** one background field, one text color, one accent. The accent is the brand's most saturated color that contrasts with the field; if the field is that color, the accent is white or the brand's secondary.
- **Do not let type touch the device** unless it is a deliberate overlap, and then only the device may cover the type, never the reverse.

## 4. Check the hierarchy

Before export, for every frame:

1. **Thumbnail test.** View the frame about 120 px wide (the contact sheet at a small thumb width does this). The headline must be readable and the screen recognizable. Nothing else needs to be.
2. **One-second test.** Look away, look back for a second. Say what the frame is about. If the answer is not the headline's benefit, the hierarchy is wrong.
3. **Squint test.** Blur your view. The darkest or brightest blob should be the headline, the next the device.
4. **Order test.** Name what the eye lands on first, second, third. It must match the table in section 1.
5. **Delete test.** Remove each remaining element in turn. If nothing is lost, leave it out.
