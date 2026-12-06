# Showcase kit

`assets/storify-kit.css` and `assets/storify-kit.js` draw the presentation elements that make a set eye-catching: a realistic 3D device that can be tilted or turned to any angle, blurred app components floating in the background, a featured laurel, and a star-rating row. Everything is plain DOM and CSS, so the bundled renderer draws it with no external images, fonts, or network access.

Copy both files to `storify/source/kit/` and load them in every composition:

```html
<link rel="stylesheet" href="kit/storify-kit.css">
...
<script src="kit/storify-kit.js"></script>   <!-- at the end of body -->
```

## Device

```html
<div class="sk-device sk-pose-right"
     data-screen="../screens/iphone/en/01-home.png"
     data-device="iphone" data-finish="natural"
     style="position:absolute; left:330px; top:980px; width:760px"></div>
```

Set only the **width**; the height follows from the screen image's aspect ratio. The screen image is placed untouched. The kit adds the hardware cutout and a faint glass reflection on top, nothing else.

| Attribute | Values | Default |
|---|---|---|
| `data-screen` | path to a rendered screen in `../screens/...` | required |
| `data-device` | `iphone`, `android`, `tablet`, `duo-outer` (iPhone Duo closed, outer display), `duo-inner` (iPhone Duo opened, inner display), `fold` (an opened Android foldable) | `iphone` |
| `data-style` | `3d` (extruded metal band, buttons, back), `flat` (frame with no thickness), `none` (screen as a rounded card) | `3d` |
| `data-finish` | `natural`, `black`, `silver`, `gold`, `blue`, `white`, and the iPhone Duo's own `star-white` and `night-sky` | `natural` |
| `data-cutout` | `island`, `punch`, `punch-corner` (hole-punch in the top-right corner), `none` | by device |
| `data-glare` | `off` to remove the glass reflection | on |
| `data-shadow` | `off` to remove the soft shadow | on |
| `data-crease` | `off` to remove the faint fold line on `duo-inner` | on |
| `data-aspect` | `width/height`, only to override the image's own ratio | from image |

Angles are CSS custom properties, set inline or through a pose class:

| Property | Meaning |
|---|---|
| `--sk-ry` | turn around the vertical axis. Positive shows the left band, negative the right band. |
| `--sk-rx` | tip around the horizontal axis. Positive leans the top away. |
| `--sk-rz` | tilt in the plane of the canvas. |
| `--sk-perspective` | camera distance, default `2600px`. Lower is more dramatic. |
| `--sk-shadow` | shadow color, default `rgba(0,0,0,.42)`. Lighten it on pale backgrounds. |

| Pose class | Angles | Use |
|---|---|---|
| `sk-pose-tilt` | rz −45° | **the showcase pose**: flat on the canvas, rotated 45°, top leaning left |
| `sk-pose-tilt-right` | rz 45° | its mirror |
| `sk-pose-tilt-depth` | rz −45°, rx 10°, ry −12° | the 45° tilt with a little perspective so the 3D band shows |
| `sk-pose-flat` | none | straight on, for story frames |
| `sk-pose-hero` | ry −32°, rx 14°, rz 9° | a gentle perspective turn for story frames |
| `sk-pose-right` / `sk-pose-left` | ry ∓45°, rx 6° | perspective turn, optional variety |
| `sk-pose-iso` | ry −38°, rx 38°, rz 28° | isometric, lying back |

Rules:

- Do not put `filter`, `opacity` below 1, `overflow`, or `mix-blend-mode` on `.sk-device` or its ancestors' 3D context; browsers flatten 3D when those are present and the band disappears.
- Later elements paint over earlier ones. Order overlapping devices back to front in the HTML.
- Pick the finish from the brand: `black` or `natural` on vivid backgrounds, `silver` or `white` on dark ones. Do not use a finish as a claim about which phone the app supports.
- Match the body to the set: `iphone` for App Store iPhone, `duo-outer` for the iPhone Duo outer display, `duo-inner` for the iPhone Duo inner display, `android` for Google Play phone and foldable outer display, `tablet` for iPad, Android tablets, and Chromebooks, `fold` for Android foldable inner displays. Never use `iphone` or `fold` for an iPhone Duo set: the Duo is a different shape from both.
- **`duo-outer`** is the closed Duo: a short passport-shaped body (84.1 × 117.8 mm) with the matte hinge spine down the left edge and near-square corners there, large round corners on the right, a hole-punch camera in the top-right corner of the screen, and in 3D the two stacked halves with a seam between them. Give it a 1398 × 2034 screen. The camera covers the top-right corner of the screen image, so keep that corner of the replica free of content, as the app's safe area does.
- **`duo-inner`** is the opened Duo: a thin slab (164.6 × 117.8 mm) with an even bezel, four round corners, no cutout (the camera is under the display), hinge-cover ends breaking the rim at the fold, and a barely visible fold line. A landscape screen (2853 × 2007) draws it in the book pose with the fold vertical; a portrait screen (2007 × 2853) draws the same device turned a quarter turn, fold horizontal, with the buttons moved to match. The fold line is the only thing besides the glass reflection drawn over the screen; remove it with `data-crease="off"`.
- The `fold` body is a generic opened Android foldable; it does not draw a hinge or crease and is not a likeness of a specific product.
- A device tilted 45° occupies a square of about (width + height) × 0.71 on each side, roughly 2.3 × its width for a phone. A single hero works at 50–60% of the canvas width; let corners bleed off the canvas rather than shrinking it.

### Showcase recipes

Canvas sizes below are for a 1206 × 2622 iPhone canvas; scale positions for other canvases.

`left`/`top` position the device's unrotated box; it rotates around its center.

**Opening hero**: one tilted device under the headline, lower corners off-canvas.

```html
<h1>Own your focus.</h1>
<div class="sk-device sk-pose-tilt" data-screen="../screens/iphone/en/01-today.png"
     style="position:absolute; left:330px; top:1010px; width:700px"></div>
```

**Diagonal row**: two or three screens at the same tilt, stepped along the diagonal.

```html
<div class="sk-device sk-pose-tilt" data-finish="black" data-screen="../screens/iphone/en/03-stats.png"
     style="position:absolute; left:-40px; top:1420px; width:560px"></div>
<div class="sk-device sk-pose-tilt" data-screen="../screens/iphone/en/01-today.png"
     style="position:absolute; left:520px; top:860px; width:560px"></div>
```

For a device tilted −45°, stepping the next one by equal amounts right and up (or left and down) keeps them in a clean column along the diagonal; stepping right and down by about 1.1 × the device width places them side by side.

**Diagonal grid**: four to six smaller devices (30–36% of canvas width) in two diagonal columns, all at the same tilt, filling the lower two-thirds of the canvas.

**Dramatic crop**: one device at about canvas width with `sk-pose-tilt-depth`, positioned so a single feature fills the frame.

## Floating app elements

Pieces of the app's own UI (a card, a button, a chip, a list row, an icon tile) drifting, blurred, in the background behind the devices. They give depth and motion and make the frame recognizably this app's, not a template.

```html
<div class="sk-float sk-float-far" data-screen="../screens/iphone/en/01-today.png"
     data-crop="4.5 18.5 91 20"
     style="left:-120px; top:760px; width:460px; border-radius:56px; --sk-rot:-22deg"></div>
```

Each one is a crop of a rendered screen, so its pixels are the app's real component.

| Setting | Meaning |
|---|---|
| `data-screen` | the rendered screen to cut from |
| `data-crop` | `x y w h` in **percent of that screen image**. Work it out from the replica's layout: a card at x 18, y 162, 366 × 175 on a 402 × 874 viewport is `4.5 18.5 91 20`. Do this while the replica HTML still exists. |
| `width` (style) | size on the canvas; the height follows the crop |
| `border-radius` (style) | set it to the component's own corner radius, scaled by canvas width ÷ crop width in points |
| `--sk-rot` | rotation. Match the devices' 45° tilt for some pieces and vary the rest. |
| `--sk-blur`, `--sk-float-opacity` | override the depth preset |

| Depth class | Look | Typical width (phone canvas) |
|---|---|---|
| `sk-float-far` | very soft, faint | 25–40% of canvas |
| `sk-float-mid` | soft | 40–55% |
| `sk-float-near` | lightly blurred, almost solid | 55–80%, partly off-canvas |

Rules:

- **Background only.** Put every `.sk-float` before the headline and the devices in the HTML so it paints underneath them. Nothing floats over a device screen, the headline, or a badge.
- **Real components only.** Crop tightly to one whole component with its own background. Never crop a region containing personal-looking data, and never assemble or recolor pieces into something the app does not have.
- **Four to seven per frame**, at mixed depths, sizes and rotations, spread into the corners and edges with several bleeding off the canvas. Leave the headline zone calm: at most one far piece near it.
- Use components from the screens in that frame or their neighbors in the story, and pieces that contrast with the background (a light card on a dark field, a brand-colored button on a pale one). A piece the same color as the background disappears.
- A component with no background of its own (plain text, a bare icon) crops as a rectangle of the screen background; pick something with a visible shape instead.
- Use them on every showcase frame. On story frames use two or three far pieces at most, or none when the frame is already busy. Not for Wear OS.

## Featured laurel

Only with facts the user supplied in the creative interview, and not in Google Play sets (see SKILL.md Phase 2).

```html
<div class="sk-laurel" style="--sk-laurel-size:170px"
     data-kicker="Apple" data-title="App of the Day" data-sub="March 2026"></div>
```

`data-kicker`, `data-title`, and `data-sub` are each optional. For custom content, put your own markup inside the element instead of the data attributes. The laurel takes the current text color. It is a neutral ornament: never imitate a store's or publication's own award artwork or logo.

## Rating

Only with the exact figures the user supplied, and not in Google Play sets.

```html
<div class="sk-rating" style="--sk-rating-size:56px"
     data-value="4.8" data-count="12.4K ratings"></div>
```

`data-value` is printed exactly as written and fills the stars proportionally. `data-count` is optional and printed as written. Change the star color with `--sk-star`.

## Type scale

`sk-h1`, `sk-h1-long`, `sk-sub`, `sk-kicker`, `sk-note`, and `sk-accent` set the text hierarchy in `vw` so it holds on every canvas; `sk-copy` is a text block with the standard safe margins. Sizes, weights, and when to use each are in `hierarchy-and-copy.md`.

```html
<body style="font-family:'Inter',sans-serif; --sk-ink:#fff; --sk-accent:#ffd84d">
<div class="sk-copy">
  <p class="sk-kicker">Focus timer</p>
  <h1 class="sk-h1">Own your <span class="sk-accent">focus.</span></h1>
  <p class="sk-sub">See where every hour of deep work goes.</p>
</div>
```

## Quotes and numbers

There is no component for these; set them in the campaign's own type. Print a review or press quote verbatim, in quotation marks, with its attribution, and keep it short enough to read at thumbnail size.
