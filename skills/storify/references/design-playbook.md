# Screenshot design playbook

## Strategic hierarchy

A store screenshot is a small advertising surface, not a product manual. A viewer should understand the main promise quickly, then see evidence in the app's UI, rendered faithfully from its code.

Use this hierarchy in most frames:

1. **One message:** one benefit, feature, or moment.
2. **One proof point:** a real screen or product detail that demonstrates the message.
3. **One visual anchor:** a bold shape, image crop, illustration, or color field that creates distinction.
4. **One short supporting line:** optional, only when it adds information rather than repeating the headline.

## Three creative directions to explore

Develop at least two internally distinct directions before choosing a final campaign when time and repository evidence allow.

### A. Editorial / premium
- Strong typography, generous whitespace, precise alignment.
- Large-scale type paired with one focused app screen.
- Restrained colors and a confident visual rhythm.
- Best for productivity, finance, health, lifestyle, and premium utilities.

### B. Bold / expressive
- Oversized type, strong color blocking, dynamic cropping, graphic shapes.
- High energy but readable and controlled.
- Best for entertainment, social, fitness, consumer lifestyle, and games.

### C. Product-led / technical
- UI takes most of the canvas.
- Annotations identify a real workflow or useful detail.
- Clear grid, restrained labels, crisp typography.
- Best for developer tools, B2B, analytics, and feature-rich utilities.

Choose based on the actual brand and audience rather than forcing all apps into one direction.

## Making the set eye-catching

A set that is correct but plain loses the scroll. After the story is right, push the presentation:

- **Scale.** Make the headline or the device much bigger than feels safe. Let devices bleed off the canvas and overlap the headline zone.
- **Depth.** Use the kit's 3D device and a soft shadow, and scatter blurred pieces of the app's own UI in the background at different sizes and blur levels (`.sk-float`), so the frame is not a flat poster.
- **Angle.** Showcase frames tilt devices 45° in the plane of the canvas (see `showcase-kit.md`). Story frames can use a gentle turn (`sk-pose-hero`) or stay straight when the screen detail matters.
- **Color.** Commit to the brand's strongest color as a full field, with one contrasting accent. Avoid pale, evenly lit backgrounds on every frame.
- **Rhythm.** Alternate dark and light frames, device left and right, close crop and full device. The opening hero and the multi-screen showcase should look different from every story frame.
- **Proof.** When the user supplied them, a laurel or rating near the headline of the opening hero adds credibility at thumbnail size. Apple sets only, unless the user accepted the Google Play policy risk.

## Typography and legibility

The full rules for reading order, headline copy, keywords, type sizes, color roles, and placement are in `hierarchy-and-copy.md`. In short:

- Keep the headline short enough to read in a quick scroll.
- Use no more than two type families unless the product's identity clearly uses more.
- Prefer a clear display face plus a highly legible text face.
- Use strong contrast and comfortable line spacing.
- Avoid placing text over busy UI or detailed artwork.
- Inspect at reduced thumbnail size; if the headline or key UI disappears, simplify.
- Never use tiny footnotes to smuggle in qualifications or claims.

## Sequence quality

- The first 2–3 frames should communicate the app's primary use case and strongest proof.
- Make every frame add a new piece of information.
- Alternate compositions and crops without losing campaign consistency.
- Avoid making every screenshot a centered phone mockup with a headline above it.
- Open with the hero showcase frame unless the user asked otherwise; it is the thumbnail shown in search results.
- The final frame should add value, not merely repeat the app name.

## Product authenticity

- The rendered screen is evidence. It must match the code; never alter it in the composition to change functionality.
- Featured badges, ratings, counts, and quotes are printed exactly as the user supplied them in the creative interview, outside the device screen, never inside the app UI.
- Do not insert fabricated notifications, ratings, charts, transaction values, user avatars, messages, achievements, or health data.
- Synthetic demo data is acceptable only when it accurately reflects supported functionality and is clearly non-personal.
- If a chart or data visualization is shown, verify the labels and values come from a repository fixture or a documented synthetic dataset, and that the drawing matches them.
- Do not include third-party trademarks, recognizable characters, or stock imagery without rights/permission.

## Common mistakes to reject

- Too much text or multiple competing messages.
- Decorative gradients unrelated to the app's identity.
- Screens that are too small to read.
- Repeated layouts that make a set feel templated.
- Claims such as “#1”, “best”, “award-winning”, guaranteed results, or user counts that the user did not supply with a source.
- Any award, rating, testimonial, or download count in a Google Play set.
- Screens, controls, or states that are not in the current code.
- Tiny legal disclaimers, misleading before/after comparisons, or unclear feature descriptions.
- UI crops that remove the context needed to understand the feature.

## Useful final review questions

- Can a new user explain what the app does after seeing the first two frames?
- Does every frame show a real capability?
- Is the most important UI large enough to understand?
- Does the set feel like one brand but not seven copies of one layout?
- Is every claim traceable to product evidence?
- Does the artwork still work at a small store-listing size?
- Would the first frame stop someone scrolling past it?
