# Rebuilding app screens from source code

Storify does not run the app. It reads the UI code and writes a temporary HTML/CSS/JS replica of each screen, renders it with `scripts/render_html.py`, reviews the image against the code, and deletes the replica. This file is the method.

The standard is strict: **someone holding the real app next to the rendered image should not find a difference that the code could have told you about.**

## 1. Viewports

Write each replica at the device's logical size so that 1 pt / dp / logical pixel in the source equals 1 CSS pixel. The renderer multiplies by the scale factor.

| Target | Replica viewport (CSS px) | Scale | Rendered pixels |
| --- | --- | --- | --- |
| iPhone, medium display | 402 × 874 | 3 | 1206 × 2622 |
| iPhone, medium display (alt) | 393 × 852 | 3 | 1179 × 2556 |
| iPhone, large display | 440 × 956 | 3 | 1320 × 2868 |
| iPhone, large display (alt) | 430 × 932 | 3 | 1290 × 2796 |
| iPhone Duo, outer display | 466 × 678 | 3 | 1398 × 2034 |
| iPhone Duo, inner display | 669 × 951 | 3 | 2007 × 2853 |
| iPad 13-inch | 1032 × 1376 | 2 | 2064 × 2752 |
| iPad 13-inch (alt) | 1024 × 1366 | 2 | 2048 × 2732 |
| iPad 11-inch | 834 × 1210 | 2 | 1668 × 2420 |
| Android phone (typical 20:9) | 360 × 800 | 3 | 1080 × 2400 |
| Android phone (exact 9:16, full-bleed frames) | 360 × 640 | 3 | 1080 × 1920 |
| Android 7-inch tablet | 600 × 960 | 2 | 1200 × 1920 |
| Android 10-inch tablet | 800 × 1280 | 2 | 1600 × 2560 |
| Chromebook (landscape) | 1366 × 768 | 2 | 2732 × 1536 |
| Foldable, inner square | 800 × 800 | 2 | 1600 × 1600 |
| Foldable, inner wide | 960 × 720 | 2 | 1920 × 1440 |
| Foldable, outer | 400 × 640 | 3 | 1200 × 1920 |
| Wear OS | 256 × 256 | 2 | 512 × 512 |

The iPhone Duo viewports are Apple's screenshot pixel sizes divided by an assumed 3× scale; confirm the point sizes and safe areas against Apple's current device documentation before relying on them, and record what you used. Do not assume which size class the inner display reports: read the code's size-class, breakpoint, and width-based branches and apply the ones that are true at that width, and say in the evidence map which branch you took. Android tablets are 600 dp wide (medium window size class) and 800 dp wide (expanded); use the layout the code selects at each.

Swap width and height for landscape. A screen image does not have to match the store canvas: it is placed inside a composition that is rendered at exact store pixels. Only frames where the UI fills the whole canvas need a replica with the canvas's aspect ratio.

System areas to reserve (unless the code draws under them):

- iPhone with Dynamic Island: 59 pt top safe area (62 pt on the 402- and 440-wide devices), 34 pt home-indicator area at the bottom.
- iPad: 24 pt status bar, 20 pt home-indicator area.
- Android: 24 dp status bar, 24 dp gesture-navigation area (48 dp for three-button navigation).

Draw a clean status bar: time 9:41 on iOS, full signal, Wi-Fi, full battery, in the content color the screen's code or theme specifies (light or dark). Draw the home indicator on iOS. Do not draw notifications, carrier names, or debug banners.

## 2. Read before you write

For each screen, collect all of this from the code first, and resolve each to a literal value:

- **Structure:** the full component tree as rendered, including shared components, navigation bars, tab bars, sheets, and floating buttons contributed by parent navigators or scaffolds.
- **Layout:** stack direction, alignment, spacing, padding, fixed sizes, flex/weight, aspect ratios, scroll direction, safe-area handling, grid column counts.
- **Tokens:** every color, font family, size, weight, line height, letter spacing, radius, border, shadow/elevation, opacity. Follow references through the theme to the hex or number. Use the correct light/dark variant.
- **Content:** every visible string from the localization file for the target locale, including plurals and formatted values (dates, currency, units) in that locale's format.
- **Assets:** the exact file for every image, icon, illustration, and font.
- **State:** which conditional branches render for the state you chose, and which do not.

If a value is computed at runtime and cannot be derived (remote config, server-driven layout, user-generated content), stop and treat it as described under "Failure handling" in `SKILL.md`. Do not guess.

## 3. Translating layout to CSS

Start every replica from this base so that sizes behave like native layout:

```html
<!doctype html>
<meta charset="utf-8">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { width: 100%; height: 100%; overflow: hidden; }
  body { -webkit-font-smoothing: antialiased; text-rendering: geometricPrecision; }
  img, svg { display: block; }
</style>
```

| Source concept | CSS |
| --- | --- |
| SwiftUI `VStack` / Compose `Column` / Flutter `Column` / RN `View` (default) / Android vertical `LinearLayout` | `display:flex; flex-direction:column` |
| `HStack` / `Row` / horizontal `LinearLayout` / RN `flexDirection:'row'` | `display:flex; flex-direction:row` |
| `ZStack` / `Box` / `Stack` / `FrameLayout` | `display:grid` with children in `grid-area:1/1`, or `position:relative` + absolute children |
| `Spacer()` / `Expanded` / `weight(1f)` / `layout_weight` / RN `flex:1` | `flex:1 1 0; min-width:0; min-height:0` |
| `spacing:` / `Arrangement.spacedBy` / RN `gap` | `gap` |
| `.padding()` with no value (SwiftUI) | `16px` |
| `LazyVGrid` / `LazyVerticalGrid` / `GridView` | `display:grid; grid-template-columns: repeat(n, 1fr)` |
| `ConstraintLayout` / Auto Layout constraints | absolute positioning or grid computed from the constraints |
| `ScrollView` / `LazyColumn` / `ListView` / `FlatList` | a flex column with `overflow:hidden`; show the top of the content, cut off at the viewport like the real screen |
| `.cornerRadius` / `RoundedCornerShape` / `BorderRadius.circular` | `border-radius` (iOS continuous corners: same radius is close enough) |
| iOS `.shadow(radius:r, x:, y:)` | `box-shadow: x y (r*2) color` |
| Android/Compose/Flutter `elevation: e` | `box-shadow: 0 (e/2) e rgba(0,0,0,.2), 0 0 (e/4) rgba(0,0,0,.12)` |
| SwiftUI materials / `BlurView` | `backdrop-filter: blur(20px) saturate(180%)` over a translucent fill |
| RN text defaults | 14 px, no extra line height; RN `View` defaults to `flex-direction:column`, `align-items:stretch`, `flex-shrink:0` |
| Flutter `EdgeInsets`, Compose `dp`, iOS `pt` | px, 1:1 |
| Compose/Android `sp`, Flutter font sizes, iOS font points | px, 1:1 (default text scale) |

Native text and CSS text differ mostly in line height. Always set `line-height` explicitly: use the value in the code when present; otherwise roughly 1.19 × font size for SF Pro, 1.17 for Roboto, and the font's own metrics (`line-height: normal`) for custom fonts.

### Native components

When the code uses a stock platform component, draw it at its standard metrics in the app's tint/theme colors:

- **iOS navigation bar:** 44 pt tall below the status bar; inline title 17 px semibold centered; large title 34 px bold, left aligned, 16 px inset.
- **iOS tab bar:** 49 pt plus the 34 pt home-indicator area; icons about 25 pt, labels 10 px medium; selected item in the tint color, others `#999`.
- **iOS list (inset grouped):** rows at least 44 pt, 16 px side inset, 10 px corner radius groups on `#F2F2F7`, 0.5 px separators `#C6C6C8` inset to the text.
- **iOS buttons, toggles, segmented controls:** toggle 51 × 31, segmented control 32 pt tall with 9 px radius (7 px selected segment); filled button 50 pt tall, 12–14 px radius.
- **Material 3 top app bar:** 64 dp; title 22 px. **Navigation bar:** 80 dp, 24 dp icons in a 64 × 32 pill when selected, 12 px labels. **FAB:** 56 dp, 16 dp radius. **Buttons:** 40 dp tall, fully rounded. **Cards:** 12 dp radius. **List items:** 56/72/88 dp.
- **Material 2 / older Android themes:** 56 dp app bar and bottom navigation, 4 dp radii. Check which Material version the theme extends.
- **Flutter:** follows Material unless the code uses Cupertino widgets; check `useMaterial3` in `ThemeData`.

Use the theme's actual color roles (`primary`, `surface`, `onSurface`, tint/accent color); never the platform's default blue or purple unless the app really leaves the default in place.

## 4. Fonts

- **Bundled fonts:** load the app's own font files with `@font-face` and a relative `src: url(...)` to the file in the repository. Declare every weight the screen uses.
- **iOS system font:** `font-family: -apple-system, "SF Pro Text", "SF Pro Display", system-ui`. On macOS this renders as San Francisco. On other systems it does not exist: use Inter (if installed or bundled in the repo) and record the substitution.
- **Android system font:** `font-family: Roboto, "Noto Sans", system-ui`. If Roboto is not installed, record the fallback that was used.
- **Fonts fetched at runtime** (for example Google Fonts packages): use the same family only if it is installed locally or vendored in the repository; otherwise use the closest available and record it. Do not add network font links without the user's agreement.

After rendering, check that the font really applied: the renderer warns when a declared font file failed to load, and a fallback font is usually visible in letter shapes and line widths.

## 5. Icons and images

- **Project image files** (PNG, JPEG, WebP, SVG, GIF): reference them directly with a relative path. Pick the highest-resolution variant (`@3x`, `xxxhdpi`, Flutter `3.0x/`).
- **iOS asset catalogs:** the files are inside `Assets.xcassets/<name>.imageset/`; read `Contents.json` to choose the file. Color sets (`.colorset`) give the exact color values, including dark variants.
- **Icon fonts** (`@expo/vector-icons`, `react-native-vector-icons`, Flutter `MaterialIcons`, Font Awesome): load the TTF from the project's dependencies if it is on disk and use the glyph's codepoint from the package's glyph map. If dependencies are not installed, use the identical icon from the same open-source set as inline SVG.
- **Android vector drawables** (`res/drawable/*.xml`): convert to SVG by hand inside the replica. `android:viewportWidth/Height` becomes `viewBox`, each `<path android:pathData>` becomes `<path d>`, `fillColor` becomes `fill`, `<group>` transforms become `transform`.
- **Compose `Icons.*` / Material Symbols:** use the same-named Material icon path as inline SVG.
- **SF Symbols:** they cannot be loaded on the web. Draw the closest matching glyph as inline SVG with the same weight and size, and record every one as an approximation. Prefer screens whose key visuals are the app's own assets.
- **PDF or HEIC assets:** convert a copy inside the work folder (`sips -s format png` on macOS, or Pillow), never in place.
- **Lottie/Rive animations:** show a representative static frame only if it can be extracted from the file faithfully; otherwise choose a state of the screen without it.
- **Remote images** (avatars, product photos, covers loaded from an API): use the repository's own sample/placeholder images. If there are none, use the placeholder the code itself shows while loading, or a neutral brand-colored block. Never pull in stock photos or third-party content.
- **Maps, camera previews, video, web views:** draw the neutral placeholder the platform shows and record it, or pick another screen.

## 6. Demo content

In order of preference:

1. Preview/fixture/mock/seed data already in the repository.
2. Content implied by the code: default values, enum cases, onboarding copy, empty-state copy.
3. Synthetic content you write, shaped exactly like the data model: the same fields, value ranges, units, date and number formats, and string lengths the UI is designed for.

Synthetic content must be plausible, modest, and non-personal: no real people, brands, or addresses, and no impressive-looking numbers that work as a product claim. Charts must be drawn from the same synthetic dataset that the labels show. List every synthetic item in `evidence-map.md`.

## 7. Fidelity checklist

Open the rendered PNG with the source code beside it and check every item. Fix the replica and re-render until all pass.

- [ ] Every element in the rendered tree exists in the code for this state, and every element the code renders for this state is present.
- [ ] Element order, alignment, and nesting match.
- [ ] Spacing, padding, and sizes match the literal values in code.
- [ ] Every color matches its token, in the right light/dark variant.
- [ ] Font family, size, weight, and line height match for every text style; no fallback font slipped in.
- [ ] Every string matches the localization file character for character, in the right locale, with the right plural and number/date format.
- [ ] Every icon and image is the app's own file or a recorded approximation; none are missing, stretched, or blurry.
- [ ] Navigation chrome (bars, tabs, selected state) matches the navigator configuration and the chosen route.
- [ ] Status bar and home indicator are clean, consistent across all screens, and in the right color.
- [ ] Scrolling content is cut off naturally at the viewport edge; nothing is squeezed to fit.
- [ ] No placeholder boxes, lorem ipsum, debug text, or overflow.
- [ ] The renderer printed no warnings for this screen.
- [ ] If a genuine screenshot of this screen exists, the two agree in layout and proportion.

## 8. Evidence map entry

For each screen, record in `evidence-map.md`:

- Screen name and the route/navigation path that reaches it.
- Source files read (screen, components, theme, strings).
- State shown and why it is a state the code produces.
- Data source: repository fixture (path) or synthetic (listed).
- Viewport, scale, locale, appearance.
- Approximations and substitutions (fonts, icons, native controls, placeholders).
- Commit hash of the repository the replica was derived from, when available.

## 9. Work folder and cleanup

```text
storify/.storify-work/
└── screens/
    ├── jobs.json          # render manifest
    ├── shared.css         # tokens and components shared by the replicas
    ├── 01-home.html
    └── converted/         # assets converted for the browser (SVG from vector XML, PNG from PDF)
```

- Never write replica code into the app's source directories, and never add it to version control.
- Rendered screen images go to `storify/screens/`, outside the work folder.
- When all screens pass the checklist and the final exports are validated, delete `.storify-work/` completely. Images in `screens/` that used converted assets do not depend on the work folder.
