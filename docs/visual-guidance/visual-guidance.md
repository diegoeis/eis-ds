# Visual guidance

The visual direction of eis-ds, the references it came from and what was taken from each. Use it for future lookup: when deciding a token or building a piece, come back here to see **where** each choice came from.

> Usage rules for tokens and elements live in `docs/manual/`. This file is direction, provenance and decision history.

> This document describes direction and observations. Final values exist only in `src/shared/tokens/` and `src/<scope>/tokens/`. While a value appears here as "measured" or "observed", it is a candidate, not a decision.

---

## 1. Direction

**Minimalist retrofuturism.** The future as imagined from the 60s to the 90s (lab equipment, radio, calculator, home computer, science fiction poster), drawn with today's discipline and cleanliness.

What it **is**: industrial product, screen-printed panel, visible grid, thin line, a single color accent, engineering typography.

What it **is not**: neon, synthwave, glitch, purple and pink gradient, chrome, "cyberpunk". These images appeared in the illustration references and were noted, but they do not define the system (see §5).

One sentence to guide any piece: **it looks like an equipment manual someone made too beautiful.**

---

## 2. Sources

> The image files left the repository on 2026-10-25 to keep it small. The Pinterest links are now the source of record. Images without a link (Teenage Engineering screenshots, images sent directly) are not stored. Their observations stay in the tables below, and the values taken from them are already in the tokens.

### 2.1 Anchor: Teenage Engineering

The starting point of the inspiration. The brand's product language and graphic communication are the base of the system.

- Site: https://teenage.engineering/
- Screenshots of the site and products, not stored:

| Reference | What it shows |
|---|---|
| `vinyl-sinus.png` | Record and sleeve: display typography, thin rules, brackets |
| `ko2-flat.png` | EP–133 K.O. II from above: key grid, orange as accent, outlined title |
| `tp7.png` | TP-7 in aluminum: small uppercase labels, red only on the record button |
| `po80-record-factory.png` | PO-80: orange as surface, an exception to the rule |
| `op-xy.png` | OP-XY: matte black, keys in a grid, orange LED |
| `riddim-ting.png` | EP–40 Riddim: dark product green, accents in red |
| `tx6.png` | TX-6 on black: large thin typography, small product in the center |
| `ep-series-lineup.png` | EP family: repeated modules, Japanese as texture, each product with its own color |
| `op1-field.png` | OP-1 field: aluminum, screen with information blue |
| `ep-series-update.png` | Graphic piece: ruled table, UPDATE label in an orange block, version number as title |

### 2.2 Moodboard: retrofuturism (Pinterest)

These widen the repertoire, mainly for **illustrations and images**. Links below.

| Reference | Pin | What it shows |
|---|---|---|
| `palette-modern-retro-industrial.jpg` | [1132233162604331330](https://br.pinterest.com/pin/1132233162604331330/) | "Modern Retro Industrial" palette, with published hex values (see §3.2) |
| `retrofuturism-helmet-goggles.jpg` | [521925044333070995](https://br.pinterest.com/pin/521925044333070995/) | Portrait with helmet, pink and blue neon |
| `poster-luna.jpg` | [442478732134038569](https://br.pinterest.com/pin/442478732134038569/) | LUNA poster: Ball Chair, spherical TV, flat blue, rounded grotesque |
| `illus-sega-saturn-desk.jpg` | [354588170671333402](https://br.pinterest.com/pin/354588170671333402/) | Desk illustration with console, black line and flat color |
| `diagram-wormhole-blue.jpg` | [669840144618923623](https://br.pinterest.com/pin/669840144618923623/) | Wormhole diagram in white line on blue, red sphere |
| `logo-new-era-rainbow-stripes.jpg` | [850898923392490209](https://br.pinterest.com/pin/850898923392490209/) | "RETRO" logo with rainbow stripes on black |
| `diagram-wormhole-black.jpg` | [1136384918466043677](https://br.pinterest.com/pin/1136384918466043677/) | The same diagram in thin line on black, red dot |
| `illus-cyberpunk-monitor.jpg` | [324751823145896643](https://br.pinterest.com/pin/324751823145896643/) | Illustration: operator at the monitor, yellow mecha, neon |
| `poster-astral-plane.jpg` | [77616793573995629](https://br.pinterest.com/pin/77616793573995629/) | "Meeting on the Astral Plane" cover: stacked grid planes on black |
| `illus-amiga-desk-1994.jpg` | [461407924340903455](https://br.pinterest.com/pin/461407924340903455/) | "Lazy Saturday, 1994": desk with Amiga, black line and flat color |
| `scenography-prism-stars.jpg` | [634444666298973787](https://br.pinterest.com/pin/634444666298973787/) | Glass boxes, starry sky, spectral beam |
| `illus-retro-computer-library.jpg` | [1074812267312275160](https://br.pinterest.com/pin/1074812267312275160/) | Illustration of a desk with an old computer and bookshelf |
| `illus-space-eye.jpg` | [935904366328784289](https://br.pinterest.com/pin/935904366328784289/) | Mechanical eye in a detailed illustration |
| `illus-city-pink-moon.png` | no link (sent directly) | Machine city, pink moon, yellow sky, technical line |
| `illus-workbench-mess.png` | no link (sent directly) | Boy at an electronics workbench, anime style |

### 2.4 Palette

| Reference | Origin | What it shows |
|---|---|---|
| `orange-circles-grid` | sent directly, no link, not stored | Cards in orange, cream, olive black and yellow with thin-line circle diagrams. **Source of the system orange** (`#f35919`). Also has cream `#f0f2e7`, olive black `#2c2e20` and yellow `#f3cd4e`, noted and not adopted |

### 2.3 Interface (Pinterest)

UI references: sites, dashboards and apps. They define how the system behaves **on screen**. They come from the board [Interface Eis Design System References](https://br.pinterest.com/diegoeis/interface-eis-design-system-references/), with 66 pins as of 2026-10-25.

**Main**, chosen by the author and weighted more than the rest of the board:

| Reference | Pin | What it shows |
|---|---|---|
| `main-1-layout-poster-pipeline.jpg` | [203647214397329946](https://br.pinterest.com/pin/203647214397329946/) | "How we manage your network" site: light gray with visible background grid, white cards, wireframe illustration, large thin title |
| `main-2-dashboard-charts.jpg` | [203647214397329956](https://br.pinterest.com/pin/203647214397329956/) | Monochrome dashboard: labels and numbers in uppercase mono, bar chart made of cells, ruled table |
| `main-3-analytics-dashboard.jpg` | [203647214397329953](https://br.pinterest.com/pin/203647214397329953/) | Analytics dashboard: grid heatmap, red only on anomalies, 1px separators |
| `main-4-engineering-site.jpg` | [203647214397329912](https://br.pinterest.com/pin/203647214397329912/) | Engineering site: cream and orange, mono body text, orange section block with ruled table and isometric wireframe drawing |

**Rest of the board**, numbered in board order as of 2026-10-25 (01 is the first pin). Grouped by what it shows:

| Group | Numbers | What they add |
|---|---|---|
| Dashboards and apps | 01, 26, 29, 30, 32, 35, 37, 41, 50 | Versions or relatives of the main ones. 50 is dark mode with the same vocabulary |
| Sites and editorial layouts | 02, 09, 10, 17, 18, 22, 25, 42, 45, 47, 51, 53, 54, 61, 63, 65, 66 | Column grid, rules, large numbers (61), orange section block (45, 66), same page in blue (17) |
| Styleguides | 06, 15, 55, 60 | Component panel in cream and orange (06), "The Grid Is Lying" (15), technical sheet in blue line (55), mono as identity (60) |
| Mobile | 21, 31, 38, 56, 59 | List with large uppercase typography (21, 31), recorder as a physical device (38), number next to a color ball (56) |
| Login | 03, 24, 40 | Minimal form next to an image |
| Technical and isometric illustration | 04, 07, 14, 16, 19, 43 | Line isometric (07), technical section (43), line topography (16) |
| Retro object | 11, 28, 33, 36, 48, 49, 57, 62, 64 | Beige and gray devices with colored keys: the same universe as TE |
| Scene and illustration | 05, 08, 12, 13, 20, 23, 27, 34, 39, 44, 46, 52, 58 | Mood and color. See §5 |


---

## 3. What the references say

### 3.1 Teenage Engineering: the system's language

1. **Material before color.** The piece is almost entirely neutral: aluminum, gray and raw plastic, matte black.
2. **A single accent, orange-red, used as a accent.** It marks a state or calls attention (record, LED, "INPUT", version number), never decorates. It takes up to ~5% of the area. The exception is the PO-80, where it becomes surface: that is a **highlight mode**, not the rule.
3. **Engineering typography.**
   - Geometric grotesque, thin or regular, often uppercase.
   - Numbers as protagonists (`2.0`, `50`, `1.9.3`, `EP–133`), with a dash instead of a hyphen.
   - Large outlined titles, and numbers in segmented or LCD display.
   - Small, spaced uppercase labels (OUTPUT, INPUT, SYNC, MIDI), like panel screen printing.
   - Japanese (サンプラー) used as graphic texture.
4. **Visible grid.** The piece is a matrix of equal modules, with rigid alignment and lots of empty space around it.
5. **Thin line as structure.** 1px rules separate information, brackets group controls and diagonal hatching makes bands.
6. **Block labels.** Solid rectangle with knocked-out text ("UPDATE", "MIDI", "USB"). It is practically the only recurring graphic element.
7. **Simple shapes.** Rectangle with small radius, perfect circle, dot pattern (speaker grille).
8. **No shadow in the graphic piece.** The shadows in the references come from product photography.
9. **Three backgrounds:** uniform light gray, raw paper, near-total black.

### 3.2 Moodboard: what it adds

- **The "Modern Retro Industrial" palette converges with TE.** The published "Rust Accent" (`#EC4624`) falls within the range measured in TE's orange (`#DD451D`–`#FC6A34`, median `#F15033`). Two independent sources pointing at the same accent reinforce the choice.
  - Values published on the pin: Iron Core `#222A2A`, Industrial Aqua `#4FBBBC`, Rust Accent `#EC4624`, Heat Marker `#F39120`, Architectural Cream `#E2DAC2`.
  - **Iron Core** (greenish black) and **Architectural Cream** (warm raw) are natural candidates for the dark background and paper mode.
  - **Industrial Aqua** and **Heat Marker** remain candidates for illustration color, not system color (see §5).
- **Thin-line scientific diagram** (the two wormholes and "Astral Plane"): 1px white line, perspective grid, a single red dot. It is the same TE rule (thin line as structure, one color accent) applied to illustration. **It is the most direct model for article images.**
- **LUNA poster:** flat color background, iconic 60s object (Ball Chair, spherical TV), lots of empty space, rounded display typography and simple grotesque for information. Model for covers and opening slides.
- **Black-line illustration with flat color** (Saturn, Amiga, library, city): uniform outline, flat color without gradient, many technical objects. It is a possible language for scene illustration, denser than the system and only for when the piece calls for it.

### 3.3 Color observations

Measured by pixel sampling (Pillow, reduced images, median across images), except where marked "published".

| Candidate role | Value | Origin |
|---|---|---|
| Accent | `#F15033` (range `#DD451D`–`#FC6A34`) | Median across 8 TE images |
| Accent (published) | `#EC4624` | Palette pin |
| Cool light background | `#D0D0D0`–`#E0E0E0` | `tp7`, `op1-field`, `ko2-flat` |
| Paper background | `#E0E0D8` measured, `#E2DAC2` published | `po80-record-factory`, palette pin |
| Dark background | `#101010`–`#181818` measured, `#222A2A` published | `vinyl-sinus`, `tx6`, palette pin |
| Product green | `#0F3A2E`–`#174E3A` | `riddim-ting`, `ep-series-lineup` |
| Interface orange | `#E85818` (range `#E05818`–`#F87040`) | `main-4`, board 06, 25, 45, 66 |
| Interface canvas | `#E8E8E8`–`#F0F0F0`, panel `#F8F8F8` | `main-1`, `main-2`, `main-3` |
| Interface cream | `#F0E0C8`–`#F8E8D0` | `main-4`, board 06 |
| Variant blue | `#1850A8` | board 17 (the same page as `main-4`, in blue) |

The interface orange leans more toward yellow (`#E85818`) than TE's (`#F15033`). Only one can be chosen.

### 3.4 Interface: how the system behaves on screen

Drawn mainly from the 4 main references and confirmed by the rest of the board.

1. **Light gray canvas, near-white panel.** The screen is a uniform light gray and content sits on slightly lighter panels. Two surface levels, no more (`main-1`, `main-2`).
2. **Visible construction grid.** Thin grid lines in the background cross the whole page and the cards snap to them (`main-1`, board 15, 25). It is the technical drawing ruler turned into structural decoration.
3. **Panel without shadow.** The card is separated by surface tone, or by a 1px rule, never by shadow. The radius is small to medium, around 8–12px.
4. **Mono as the voice of the interface.**
   - Section labels and table headers in small **uppercase mono** (TOTAL REVENUE, SALES TREND, ID, STATUS).
   - **Numbers in mono** ($20,320, 10,320, 3.9%), which aligns columns and gives an instrument feel.
   - Breadcrumb and navigation in uppercase mono, with the current item in the accent (`main-4`).
   - On more editorial sites, the entire body text in mono (`main-4`, board 60).
5. **Grotesque at two extremes.** Large thin title in sentence case (`main-1`) or bold uppercase title (`main-4`). The middle ground barely appears.
6. **Data as a grid of cells.** Bars made of stacked squares (`main-2`), day heatmap (`main-3`), thin vertical bars. It is the same TE key matrix applied to charts.
7. **Monochrome chart, accent only on the exception.** Black and grays show normal data. Red and orange mark the anomaly (the violations in `main-3`). It is TE's accent rule applied to data.
8. **Ruled tables and lists.** 1px line between items, no zebra striping, numbered columns (`01`, `02`, `03`) and mono italic for secondary text (`main-4`).
9. **Accent block as a section.** A single section per page can be entirely orange, with dark-line drawing and a ruled table on top (`main-4`, board 45, 66). It is TE's highlight mode (PO-80) applied to the web: **one block per page**, never two.
10. **The variant swaps only the color.** Board 17 is the same page as `main-4` with blue instead of orange and white instead of cream. The structure does not change at all, which confirms the variant rule.
11. **Wireframe line illustration.** Technical isometric, dot field, spiral and technical section, always in thin single-color line, no fill (`main-1`, `main-4`, board 07, 43, 55).
12. **Discreet controls.** Pill segmented control (Weekly / Monthly / Yearly), status as a pill with a dot, thin-line icons and one dark solid primary button (Export CSV). Nothing is colored without reason.
13. **Dark mode with the same vocabulary** (board 50): same grids, same lines, inverted colors.

---

## 4. Principles (with budget)

Draft of the rules that become norms when the tokens are approved:

- **Accent ≤ 5% of the area** and only to accent: state, single highlight, key number. Never to decorate. Highlight mode (accent as background) is a declared exception per piece.
- **One accent color per piece.** If two things compete for the accent, one of them is not important.
- **Line before fill.** Separate with a 1px rule before thinking of a box or background.
- **Grid visible or implicit, never broken.** Alignment is mandatory. Asymmetry comes from composition, not misalignment.
- **Empty space is material.** A piece with little content and lots of space is right. A full one is wrong.
- **Small, spaced uppercase text** is a label. Running text is always in sentence case.
- **No shadow, no gradient and no glow** in the system's language. Illustration may have texture, but not effects. Only exception: the button glow on hover, as a response to interaction, never at rest.
- **Two surface levels on screen**: canvas and panel. A third level is a sign the composition needs a rule, not another box.
- **Every border and every rule uses `--color-hairline`.** Ink (`--color-ink`) never outlines a shape, panel or card. The only exception is the outline of interactive controls (checkbox, field), which uses `--color-ink-muted` for sufficient contrast (WCAG requires 3:1 for components).
- **Numbers and labels in mono, text in grotesque.** Mono is the voice of the instrument. Grotesque is the voice of the text.
- **Data in black and gray. The accent marks only the exception.**
- **One accent block per page, at most.**

---

## 5. Outside the core (noted, not adopted)

| What | Where it appears | Why it stays out |
|---|---|---|
| Pink, cyan and purple neon | `retrofuturism-helmet-goggles`, `illus-cyberpunk-monitor`, `illus-city-pink-moon` | Cyberpunk and synthwave: contradict "minimalist" |
| Rainbow stripes | `logo-new-era-rainbow-stripes`, `scenography-prism-stars` | Decorative 70s retro. May become an occasional motif, never a palette |
| Product green | `riddim-ting` | Color of a specific product. Candidate for an optional variant |
| Screen blue | `op1-field`, `vinyl-sinus` | Information color on a display. Reassess if the system needs a data color |
| Aqua and Heat Marker | palette pin | Good for illustration. Aqua is now a category colour (2026-11-04). Heat Marker stays out: it is too close to the accent |
| Gradients, reflections and shadows | TE product photos | They come from photography, not the graphic language |
| Dense anime-style illustration | `illus-workbench-mess`, `illus-space-eye` | Too much detail for the system. Mood reference, not form |
| Lime yellow and cyan in the treemap | `main-3` | Neon in the interface. The structure of `main-3` is in. The colors are not |
| Green and red for change (+0,94, ▲▼) | `main-2`, `main-3` | Semantic data color. Decide later whether the system will have status colors |
| Photography and colorful 3D scenes | board 05, 08, 12, 20, 23, 44, 46 | Mood. They do not define UI |

---

## 6. Typography

Teenage Engineering uses proprietary typography that cannot be replicated. The system declares **slots** and fills them with open fonts:

| Slot | Role | Desired trait |
|---|---|---|
| Text | Body, titles, information | Geometric grotesque, good at thin weight, tabular figures |
| Label / mono | Panel labels, numbers, code | Monospaced or narrow grotesque, legible in small uppercase |
| Display (optional) | Covers, giant numbers | Rounded (LUNA) or segmented (LCD). Titles only |

The interfaces confirm that **mono is a first-class slot**, not a detail: it carries numbers, labels, tables, navigation and, on editorial sites, even body text. The grotesque must work well thin and large (`main-1`) and in bold uppercase (`main-4`).

Candidates will be compared side by side in HTML before the decision.

**Decided (2026-10-25): Geist (text) and Geist Mono (instrument).** Approved by the author in the first version of the dashboard. Open, on Google Fonts.

---

## 7. Decisions

### Made

| Date | Decision | Origin |
|---|---|---|
| 2026-12-31 | The 12 colour roles come back, with every use they had before they left: `--color-accent`, `--color-success`, `--color-success-ink`, `--color-danger`, `--color-danger-ink`, `--color-on-accent`, `--color-on-success`, `--color-on-danger`, `--color-primary`, `--color-on-primary`, `--color-surface-inverse`, `--color-surface-raised`. `eis-web-inverse` swaps `surface-raised`, `surface-inverse`, `primary` and `on-primary` to neutral primitives again. The helpers of the roles come back (`eis-bg-{accent,success,danger,primary,surface-raised,surface-inverse}`, `eis-border-{accent,success,success-ink,danger,danger-ink}`). The primitive helpers leave (`eis-bg-ink`, `eis-bg-{orange,green,red}-500`, `eis-border-{orange,green,red}-{500,700}`): a helper uses a role. New rule in `docs/tokens.md` §4: a variable that gives a behaviour (status, action, surface, text on a fill) stays, also with the same value as another variable. Only a variable that repeats another value with no behaviour of its own leaves. The 40 `--typography-*` and the 5 `--web-color-inverse-*` stay out | Author: a colour role is a behaviour variable, not a copy of a token. Computed styles of every page did not change |
| 2026-12-31 | 12 colour roles leave: each one had the same value as another variable in every context (`:root`, `eis-web-inverse`, the hover of a compact post list). Copies of a primitive: `--color-accent` (→ `--color-orange-500`), `--color-success` (→ `green-500`), `--color-success-ink` (→ `green-700`), `--color-danger` (→ `red-500`), `--color-danger-ink` (→ `red-700`), `--color-on-accent`, `--color-on-success`, `--color-on-danger` (→ `neutral-900`). Copies of another role: `--color-surface-raised` (→ `--color-surface-panel`), `--color-primary` and `--color-surface-inverse` (→ `--color-ink`), `--color-on-primary` (→ `--color-ink-inverse`). 10 roles stay, all swapped by `eis-web-inverse`: `canvas`, `surface-panel`, `surface-head`, `surface-selected`, `surface-hover`, `hairline`, `ink`, `ink-muted`, `ink-inverse`, `accent-ink`. Class names do not change (`eis-button--primary`, `eis-button--accent`, `eis-chip--success`). `DESIGN.md` lists `orange`, `green` and `red` with the palette. Helpers: `eis-bg-ink`, `eis-bg-{orange,green,red}-500` and `eis-border-{orange,green,red}-{500,700}` replace the helpers of the removed roles. Breaking for a project that uses a removed name | Author: "same value today, another role" is a copy too. A role comes back with the mode that gives it another value. Computed styles of every page did not change |
| 2026-12-31 | The web scope loses 6 variables that copied a primitive: `--web-font-size-section` (= `--font-size-800`) and the 5 `--web-color-inverse-{surface,surface-hover,ink,ink-muted,hairline}` (= `--color-neutral-900`, `-800`, `-0`, `-400`, `-700`). `eis-web-inverse` swaps the shared roles to the primitives directly. The swap is the context that gives the roles their meaning: the inverse values themselves never change | Author: same rule as the text styles (`docs/tokens.md` §4). Computed styles of every page did not change |
| 2026-12-31 | Text styles have no CSS variables. The 40 variables `--typography-<style>-{font-family,font-size,font-weight,letter-spacing,line-height}` leave the CSS: each one pointed to a primitive in every context, so it was a copy. The class `.eis-typography-<style>` stays and applies the primitives. `build-tokens.py` generates it from the composite token `typography.<style>`, which also defines the text style of `DESIGN.md`. Components use the primitives (`--font-size-100`, `--font-family-mono`…). New rule in `docs/tokens.md` §4: a variable exists only if its value changes in some context (a mode or a local override such as `eis-web-inverse`) | Author: "to derive and keep everything the same is a copy, not a derivation". Computed styles of every page did not change |
| 2026-12-31 | The customization principles have one source: `docs/manual/elements.md`, "Use and customize". `llms.txt` gets a copy from `scripts/build-llms.py`. `DESIGN.md` and `AGENTS.md` keep one sentence and the link. New principles in that section: how a project class customizes an eis-ds component. A bare `<fieldset>` is a field: it gets every rule of `eis-field` | Author: one source of truth; the project does not copy the CSS of a component; a fieldset with no class is a field |
| 2026-12-31 | A modifier can stand alone: `class="eis-chip--outline"` is the same as `class="eis-chip eis-chip--outline"`. Both forms are correct. Every selector of a block that has modifiers is `:is(.eis-x, [class^="eis-x--"], [class*=" eis-x--"])`: the block and its modifiers, never its parts (`__`) or another block with the same prefix. `[class^="eis-x"]` with no `--` was rejected: it also finds `eis-chip__remove` and `eis-buttons`. The specificity stays (0,1,0). The two chip rules that joined the block and a modifier (`.eis-chip:is(.eis-chip--pink…)`, `.eis-chip.eis-chip--pastel`) lose the block class and go from (0,2,0) to (0,1,0): source order keeps the result, and the computed styles of every page did not change. `modal.js` finds the modal with the same pattern. `check-css.py` fails on a block with modifiers selected as `.eis-x`. Not changed: `eis-app-agenda` (its modifiers go on a row) and the modifiers of a part (`eis-metrics__cell--accent`) | Author: shorter HTML, with the same result |
| 2026-12-31 | The thick bar of the plain hero (DESIGN.md `web-bar` and `web-bar-accent`) leaves the web scope. The plain hero keeps its index, title, meta row, lead and actions. No token belonged to the bar only | Author's request: the bar was a graphic mark of the blog prototype, with no use outside it |
| 2026-12-31 | Helper classes in shared: margin and padding (`eis-m-*`, `eis-p-*`: `0` and the spacing steps, on all sides, `x`, `y`, `t`, `r`, `b`, `l`, with logical properties), background (`eis-bg-*`: the fill roles, the category colours, `none`) and border (`eis-border`, `eis-border-<width>`, `eis-border-<colour>`, `eis-border-0`). One value per class, from the tokens only, with `!important`. `scripts/build-tokens.py` generates them, so a new token gets its helpers. Roles that are text or lines (`ink`, `on-*`, `hairline`) get no background class. The neutral ramp gets none either: it is for data. The line roles and the status fills are the border colours | Author: a project changes one aspect of a component (space, fill, line) in the HTML, with no CSS of its own. `!important` because a helper is an explicit change and must win over the component |
| 2026-12-31 | Customization principles in DESIGN.md, AGENTS.md and llms.txt. 1: start with a component that exists. 2: extend it with helpers (one aspect), modifiers or project CSS. 3: a project customizes in its own code and does not change eis-ds. 4: a change to eis-ds starts only from an explicit request of the user. The rule "don't build a page head with helper classes or page CSS" leaves layout.md | Author: positive rules that say how to customize, in place of rules that only forbid |
| 2026-12-29 | A chip can be clickable: `<a class="eis-chip">` goes to a page (a tag page), `<button class="eis-chip">` opens a modal or a menu. It still never does an action (save, delete, send are buttons). No modifier: the element tells that the chip reacts. Hover on every variant: the line and the text turn `--color-ink`. The neutral chips take `--color-surface-hover`. Solid, accent and success take a lighter fill (85% of the colour, 80% for solid). Category, pastel and hatch keep their fill. Pressed: the ink line doubles. Focus: the base ring. Measured on hover: ink on hover 15.7:1, ink-inverse on the lighter solid 9.5:1, ink on the lighter accent 6.6:1 and success 6.7:1. This replaces "no hover" of the 2026-10-25 decision for clickable chips only. A `<span>` chip stays without hover | Author's request for the blog: the category chips of a post link to the category page |
| 2026-12-29 | The web scope gets a local dark section, `eis-web-inverse`. It redefines the shared roles inside one section with new tokens `web.color.inverse.surface` (neutral.900), `surface-hover` (new neutral.800 `#232323`), `ink` (neutral.0), `ink-muted` (neutral.400) and `hairline` (new neutral.700 `#3a3a3a`). The names follow the role vocabulary of `DESIGN.md` (`color`, `hairline`, `surface-hover`). It is a role of the web scope, not a dark mode: the system stays light mode only. Measured: ink 17.6:1, ink-muted 7.5:1, accent as link text 5.6:1, hairline 1.7:1 | The head of a blog article is dark (the diegoeis.com redesign). Roles made every element work inside it with no dark variant |
| 2026-12-29 | Long reading text: `font-size-400` (18px), new `font.line-height.relaxed` (1.6) and a reading measure of 640px (new `web.size.measure`), in the new web component `eis-web-prose`. The body (14px, 1.45) does not change | The diegoeis.com redesign: 1.45 was tight for a read of several minutes. 640px gave 70 to 75 characters a line at 18px (measured). `ch` gave about 90, because `ch` is the width of "0" |
| 2026-12-29 | Blog pieces move from the diegoeis.com prototype into the web scope: `eis-web-hero--plain` (no line art, title as a link, a thick bar removed on 2026-12-31), `eis-web-hero--article` (new hero parts `__top`, `__tags`, `__back`, new token `web.font-size.title` 88px), `eis-web-prose`, `eis-web-post`, `eis-web-post-list` (`--compact`) and `eis-web-listhead`. The article head is a hero modifier, not its own block. It has the parts of a hero: title, lead and meta row on the 12-column grid. A landing can use it for any content page. Prose `strong` is medium (500), the weight of emphasis. The header, the category menu, the search overlay, the phone menu, the cover, the rail, the paywall and the pagination stay in the site | Author: reuse the heros, the text block and the post list in other web projects |
| 2026-11-06 | Panel structure: an `eis-panel` holds only `eis-panel__head` (first), `eis-panel__body` (the `id` of a script on it) and an optional `eis-panel__footer` (last), or a full-width part with its own padding (`eis-table`, `eis-list`, `eis-disclosure`, `eis-metrics`, the scope panel parts in layout.md §7). No wrapper between the panel and its parts, no body inside a body, the Save of a settings panel in the footer. A titled form panel is `<form class="eis-panel">`. `check-css.py` enforces it on `site/` and `index.html`. Pricing cards (`eis-web-plan`) now use a body and a footer; documentation panels on `foundations.html` and `elements.html` use a head for their title | Author: panels had their title, fields or buttons loose in the panel, so each page spaced them its own way |
| 2026-11-06 | v0.8.0: `eis-label` in `--ink`, `eis-panel__section`, `eis-list` row with heading + description + checkbox group, `id` on the `eis-panel__body` a script fills, Settings example | Release |
| 2026-11-06 | A panel body that a script fills carries the `id` itself (`<div class="eis-panel__body" id="…">`), never an empty `<div id>` around or inside it. Rule in `elements.md` (Panel) and the checklist. The pages in `site/` already follow it | Author: an empty wrapper for the script took the padding and gap of the body away, or doubled them |
| 2026-11-06 | `eis-list` row with a title, a description and a group of options: `<div class="eis-grow">` with a heading (`h4`–`h6`, no class), a `<p>` and a `<fieldset>` (no class). The heading looks like the `<p>` title, the `<p>` like the `<small>` description (mono, muted). The fieldset puts its checkboxes in a row that wraps, and hides its legend. The short `<p>` + `<small>` row still works | Author: a topic row must show the workspaces it applies to. A `<small>` cannot hold a group of checkboxes, and the system had no style for a heading in a row |
| 2026-11-06 | `eis-panel__section`: a `<section>` around each whole part of an `eis-panel__body` that has two or more titled parts (title `h3.eis-label` + content, `aria-labelledby`). The title is one size step up (`--font-size-200`), as the disclosure heading, so it does not look like a field label. Its content stacks with the body gap. From the second section on, a `--line` to the panel edges sits above it, so no `<hr>` goes between sections. `eis-bleed` works inside it. `<hr>` stays for parts with no title | Author: a settings panel with "Daily notes folder" and "Your topics" had loose titles and content in one stack, with nothing that grouped each part |
| 2026-11-06 | `eis-label` is `--ink` on every surface (was `--ink-muted`). The panel head and the disclosure hover now set only `eis-mono` to ink. Measured: `--ink` 18.9:1 on panel, 17.6:1 on canvas, 13.9:1 on head | Author: a label names what follows (a part, a metric, a nav section), it is not metadata. Muted metadata stays `eis-mono` |
| 2026-11-04 | Category palette: seven mid-tone hues as primitives `color.<name>` (green as `color.green.$root`, so `--color-green`) (pink `#ff6a8c`, terracotta `#e8906e`, yellow `#ffd966`, green `#98d9a4`, aqua `#7fcfd0`, blue `#9db4ff`, lilac `#c3a6f2`) and one number `color.pastel` (0.5). The pastel tone is the hue mixed with white at that share (`color-mix`), so one hex gives two tones. Chip variants `eis-chip--<colour>` and `eis-chip--pastel`. Text on them is `--ink` (6.9:1 or more). They tell groups apart and never mark a state | Author: a palette of about seven colours for chips and other places, from a reference strip (pink, orange, green, mint, cream). Mint and cream are the pastel tones of green and yellow at 0.5, so they are not separate hues. Orange became a light terracotta (1.4:1 from the accent), and aqua, blue and lilac complete the seven. The accent rule does not change: category colours are labels, not highlights |
| 2026-11-04 | New space steps `--space-500` (128px), `--space-600` (256px) and `--space-700` (512px). The scale keeps the rule "each step doubles the previous". Use them only in page layout on wide screens | Author: needs larger steps for page layout |
| 2026-11-04 | The `eis-web-hero` title spans the 12 columns, with `--space-400` above and below its line (was `--space-200`). The meta row moves under the line, starts at column 1 with the lead (columns 1 to 7) and shows its four items in one row | Author: the meta sat to the right with an empty space on its left and did not align with the lead |
| 2026-11-03 | An `eis-disclosure` after other content in a table cell gets `--space-200` above it | Author: the topic's Actions stuck to the description text |
| 2026-11-03 | A table row that holds an `eis-disclosure` aligns its cells to the top; other rows stay vertically centred | Author: with a topic's actions open, its title sat in the middle of a tall row |
| 2026-11-03 | A checked checkbox no longer selects its table row: only `aria-selected="true"` paints `--surface-selected`. A done task already reads as done (struck title), and in a table whose rows hold a list of checkboxes (a topic and its actions) one done action greyed the whole row | Author: the grey on topic rows meant nothing |
| 2026-11-03 | A long `eis-app-notes` note grows with its text again and does not scroll. The height limit (250px) and the inside scroll are removed together: without the scroll, the limit lets the text run over the next row. This reverses the 250px decision | Author: no scroll inside a note |
| 2026-11-03 | An `eis-app-task-meta` value stops at `--space-300` × 5 (160px, was `--space-400` × 5, 320px) and ends with an ellipsis | Author: shorter meta values |
| 2026-11-03 | In a row of fields a field grows up to `--width-400` (or up to its base when the base is wider). It no longer fills a line of its own. New shared helper `eis-grow`: the main field of a row (the task text of an add bar) grows three times as fast as the others and has no limit | Author: a field that wrapped alone stretched across the whole row, and the task text got as much room as the short selects |
| 2026-11-03 | Small state marks (the accent count of a nav item, an overdue dot, a due date in `--accent-ink`) do not count for "one accent per piece". They can sit next to the page's one accent action | Author: the Inbox count and the Overdue dot stay accent next to the accent New task |
| 2026-11-03 | The hover of a closed `eis-disclosure` summary keeps the text in `--ink` (the `eis-mono` and `eis-label` too), on `--surface-hover` | Author: confirmed as built |
| 2026-11-03 | `--ink-muted` is `#6d6d6d` (`neutral.600`, was `#696969`): 5.2:1 on panel, 4.8:1 on canvas, 4.5:1 on selected. `surface.selected` moves to a new primitive `neutral.50` (`#f0f0f0`, was `neutral.100`), the darkest step that still holds `--ink-muted` at 4.5:1 | Author: lighter secondary text and a lighter selected row |
| 2026-11-03 | New role `surface.hover` (`neutral.100`, `#eaeaea`): a closed `eis-disclosure` summary under the pointer. `--ink-muted` fails on it (4.3:1), so `eis-mono` and `eis-label` in the summary take `--ink` on hover, as in the panel head | Author: hover on a closed disclosure |
| 2026-11-03 | `--surface-panel` and `--surface-raised` stay two roles with the same value (white): panel = a surface that holds content (panel, sidebar, field, table); raised = a control above the canvas (default button). A mode can split them | Author's decision after the question "why two tokens with one value?" |
| 2026-11-03 | Nav item that is a page and holds a sub-list (a workspace and its teams): a link, then an arrow-only `eis-app-nav__toggle` at the right of the count. The name navigates, the arrow opens and closes the list. Same toggle element, same `data-eis-app-nav-toggle` and `aria-expanded`/`aria-controls`; the full-row button form still works | Author: on the manager-assistant page a workspace is a page and also lists its teams |
| 2026-11-03 | The main action of an app page head (New task) is `eis-button--accent`, the page's one accent. Main actions inside panels stay `eis-button--primary` | Author: the "+ Task" of the page head in accent, not black |
| 2026-11-03 | Rows of fields (`eis-app-add-bar`, `eis-app-form-row`, `eis-app-filters__fields`) are flexible: each field starts at its base width (its width helper through `--basis`, else the row's size token) and never gets narrower; the fields share the free room, wrap only when they no longer fit, and a wrapped field starts at the left and fills its line. `eis-app-form-row` is a flex row (it was an auto-fit grid of equal columns); `--2` stays a two-column grid. The filter fields move as one block below the tabs when they do not fit beside them (they were pinned to the right with a fixed width) | Author: on narrow screens the fields wrapped early, stayed pinned to the right and kept one size |
| 2026-11-03 | The width tokens `--width-100`…`500` go into `dimension.tokens.json`. They were only written by hand in the generated `tokens.css`, so the next build removed them and the `eis-width-*` helpers had no width | Bug found while making the field rows flexible |
| 2026-11-03 | The app sidebar is as tall as the window and scrolls inside (`overflow-y:auto`); `eis-app-sidebar__foot` is sticky at its bottom on `--surface-panel`. Before, a nav taller than the window ran out of the sidebar, and the footer sat on the canvas below the white | Author: "the sidebar looks cut" on a page with many nav items. The page markup was correct |
| 2026-11-03 | Below 1024px the app sidebar is a drawer. New `eis-app-topbar` (`__title`), first in `<body>`: fixed at the top, the menu button on the left (`eis-button--ghost eis-button--icon`, Lucide `menu`, `data-eis-app-drawer-toggle`, `aria-expanded`/`aria-controls`) and the page name on the right. The drawer slides in from the left over a page dimmed with `--surface-inverse` at 40%. `app/js/sidebar.js` keeps the focus inside, and closes it on Esc, on a click outside and on a nav item. The old top bar (the sidebar as one scrolling row) is removed | Author: the top bar did not fit below 1024px. A drawer shows the whole sidebar at any width |
| 2026-11-03 | New role `surface.selected` (`neutral.100`, `#eaeaea`): `eis-table` paints a selected row with it (a checked checkbox in the row, or `aria-selected="true"`). `--ink-muted` gets lighter: `neutral.600` `#666666` → `#696969` (on panel 5.7 → 5.5:1, on canvas 5.4 → 5.1:1, on selected 4.6:1). Text helpers in a panel head (`eis-mono`, `eis-label`, outline chip) take `--ink` | Author: a selected row must stand out, and the secondary text must be lighter. The two limit each other: `#696969` is the lightest grey that passes 4.5:1 on `#eaeaea`, and `#eaeaea` is the most visible row background that still carries it. The head fix: `--ink-muted` already failed there (4.2:1, now 4.0:1) |
| 2026-11-03 | Task table: the number comes first, then the checkbox (`eis-app-col-idx` 56px, two digits). Below 760px the number hides, the checkbox takes the first column | Author: the task manager's order, kept everywhere |
| 2026-11-03 | New `eis-app-task-meta` (a task's source, created and due in one mono line under its text, `<dl>` of label/value pairs) and `eis-app-notes` (dated notes under a task, rule on the left, date column then text) | Author: the manager-assistant team page must look like the task-manager's daily list, whose page CSS had both as "DS candidates" |
| 2026-11-03 | New nav sub-list: an item of `eis-app-nav` can hold a list of links. The item is a `<button class="eis-app-nav__toggle">` (`aria-expanded`, `aria-controls`, `data-eis-app-nav-toggle`) followed by `<ul class="eis-app-nav__sub">`, indented one step. Its arrow is the `chevron-left` icon, turned right when closed and down when open. `app/js/sidebar.js` opens and closes it and keeps each list's state (`localStorage`, `eis-app-nav:` + list id). Below 1024px the sub-list stays on the top bar row, after its item | Authored: a plugin page lists one page per team under "Topics" |
| 2026-11-03 | New `eis-tabs__count`: the number of items of a tab option, after its text, mono tabular, same ink at 0.7 opacity (like `eis-app-nav__count`). Tab rules reach only `input + span`, so a span inside the option keeps its own style | Author: ontology-graph Topics page, "All 14 · Project 10 · Team 04" |
| 2026-10-31 | Element icons move to the CSS. `shared/css/icons.css` (generated by `scripts/build-icons.py` from lucide-static, same pinned version) holds `--icon-plus`, `--icon-minus`, `--icon-check`, `--icon-chevron-left` as data URIs. Disclosure, app task groups, message notes, done list and sidebar toggle draw them as a mask on a pseudo-element: no markup, no JS. `eis-if-closed`/`eis-if-open` are removed. `icons.js` calls `createIcons()` with no options and `<i data-lucide>` has no `aria-hidden`: Lucide sets both | Author: two icons in every `<summary>` was customisation each page had to repeat |
| 2026-10-31 | No typed characters as icons (`+`, `−`, `→`, `↑`, `↘`, `✓`, `☺`, CSS-drawn chevron). Each one is now a Lucide icon. A `<details>` shows its state with two icons in the `<summary>`: `plus` (`eis-if-closed`) and `minus` (`eis-if-open`). Disclosure, app task groups, message notes, done list, sidebar toggle (`chevron-left`, turns 180°), web footer and arrow link follow it. Lucide is pinned (`lucide@1.66.0`), as its docs advise, not `@latest` | Author: buttons on elements.html with `+` and arrows in place of icons |
| 2026-10-31 | Icons: Lucide (SVG, 2px stroke), drawn by `shared/js/icons.js` from `<i data-lucide>`. `eis-icon` (16px, `currentColor`). Buttons take an icon left or right of the text. `eis-button--icon` is a square, icon-only button with `aria-label` and `title`. `eis-app-tasks` group styles reach only the direct `<details>`, so a disclosure inside a group keeps its own style | Author: row actions on the opinion-map Topics page broke into two lines as text buttons. Lucide is the one allowed library: line icons that match the system lines |
| 2026-10-31 | Landing: the hero title is "Raw, simple, AI ready Design System." The hero index shows the version (`v0.6.0`), not `/00`. `eis-web-hero__lead` spans 7 columns. `eis-web-hero__sub` is 16px (new token `web.font-size.sub`). `eis-web-section__aside` is removed: the `p` inside `eis-web-section__head` goes to the right of the title. New landing section "For LLMs" and a `rel="describedby"` link to `llms.txt` on every page | Author: one head structure for title and text. The system is for people and agents |
| 2026-10-30 | New `eis-app-flash`: a button's own result beside it ("Saved"), success ink fading out, danger ink staying on error | Author: a Save with no visible feedback on the answer-assistant settings page |
| 2026-10-30 | Canvas is `neutral.0` (#f7f7f7). New role `surface.head` (`neutral.200`) for the panel head, ink text on it. Panel radius `--radius-100`. Field labels and legends in `--ink`. New `eis-panel__title` (label type, ink) replaces `eis-label` in panel heads. Helper `eis-bleed` for a body child that touches the panel edges | Author's requests on the answer-assistant page. The message card head uses the same `eis-panel__title` as settings panels; the quote moved into the body as an `eis-bleed` |
| 2026-10-30 | Buttons: `eis-button--primary` = the main action (ink fill); `--black` stays as a colour. No "one per view" limit: one per view or per panel that saves on its own. New `eis-button--danger` (ghost, red line and text, red fill on hover) with tokens `red.500`/`red.700` and roles `--danger`, `--danger-ink`, `--danger-on` | Author: Save is the primary action of each settings panel; Remove is a danger action |
| 2026-10-30 | Token `surface.panel` is white (`{color.white}`, was `neutral.0`). Panels, the app sidebar, inputs and tables follow the token. No `eis-panel--raised` variant | Author: white panels everywhere, changed in the token, not in a component. Canvas stays `neutral.100`, so there are still two surface levels |
| 2026-10-30 | App size tokens `--app-size-filter-field` (192px), `--app-size-filter-search` (224px), `--app-size-form-field` (256px) | The filter bar and form row widths were `calc()` multiples of `--space-400` in component CSS |
| 2026-10-30 | Panel parts `eis-panel__body` (padded stack, `--space-200` gap) and `eis-panel__footer` (actions in a row, no line above). | Author's request for the answer-assistant page. Settings and message panels repeated the same body and footer in page CSS |
| 2026-10-30 | App components for a message review page: `eis-app-filters`, `eis-app-notice`, `eis-app-code`, `eis-app-messages`, `eis-app-message`, `eis-app-menu`, `eis-app-form-row`, `eis-app-form-text`, `eis-app-inline`, `eis-app-items`. `eis-app-metrics` takes one column per cell | The answer-assistant and task-manager pages built them in page CSS (filters, notice, code, settings rows). Page CSS of the answer-assistant page is now empty. Example: `site/examples/dashboard/replies.html` |
| 2026-10-25 | Typography: Geist + Geist Mono | Approved in dashboard v0.1 |
| 2026-10-25 | Solid color canvas. **The construction grid is not used as an interface background**. It remains a resource for illustration and graphic pieces | Author's request in dashboard v0.1 |
| 2026-10-25 | v0.1 primitives created as tokens (provisional in values, final in structure): cool neutrals, orange `#f15033` + `#b8321a` for text, spacing 8/16/32/64, radius 4/10/full, 1px line | `src/tokens/`, `site/foundations.html` |
| 2026-10-25 | `neutral.400` (`#bdbdbd`) exists only for the data scale, never surface or text | Task age scale |
| 2026-10-25 | Canvas `neutral.100` changes from `#e6e6e6` to **`#eaeaea`** | Author's choice |
| 2026-10-25 | Accent becomes **`#f35919`** (previously `#f15033`). The text version becomes `#b5400c`, same hue | `orange-circles-grid` palette image, exact sampled flat color |
| 2026-10-25 | No `data-*` roles: charts use the neutral primitives directly. Semantic only when it adds meaning | Author's request: less complexity |
| 2026-10-25 | `neutral.500` (`#858585`) joins the scale: mid gray for icons, placeholders and non-text graphics (3.5:1 on the panel) | Author's request |
| 2026-10-25 | Button gets a glow on hover, in the variant color. An exception to the no-shadow rule, only as a response to interaction | Author's request |
| 2026-10-25 | Data scale becomes `neutral.200` (`#dddddd`) · `400` (`#a3a3a3`, previously `#bdbdbd`) · `600` · `900`: the two light tones were nearly identical (1.2:1). Now each step differs ≥1.8:1 from its neighbor | Author's request in the dashboard |
| 2026-10-25 | Labels become **chips** (pill, sentence case, no hover), so they are not confused with buttons. The rectangular "block label" stays only for graphic pieces | Author's request in the dashboard |
| 2026-10-25 | Table cells always vertically centered | Author's request |
| 2026-10-25 | Basic elements in `src/css/elements.css`, demonstrated in `site/elements.html` | First version |
| 2026-10-26 | New status colour **success** (green): `green.500` `#2a9d5c` fill with dark text, `green.700` `#16753f` as text. Tokens `--success`, `--success-ink`, `--success-on`; classes `eis-button--success`, `eis-chip--success`. Answers open question 6 for the positive state only; no red | Asked by the author for the Save action of an app. Same pattern as the accent: dark text on the fill, a darker sibling for text |
| 2026-10-26 | `signal` renamed **`accent`** everywhere (tokens `--accent`, `--accent-ink`, `--accent-on`; classes `eis-button--accent`, `eis-chip--accent`, `eis-is-accent`). `eis-button--primary` renamed **`eis-button--black`**. Default button gets a white background (`--surface-raised` → `--color-white`) | Use the name the market knows for the brand highlight colour. Breaking change from v0.1.0 |
| 2026-10-25 | One stylesheet per page: `web/web.css` or `app/app.css` imports shared (fonts included), the scope tokens and the components | Simpler adoption. Cost: chained imports load in sequence, acceptable at this size |
| 2026-10-30 | `eis-tabs` wraps to more rows when the options do not fit (`flex-wrap`, `max-width:100%`, items grow to fill each row) | Five status tabs pushed a 360–390px page into horizontal scroll |
| 2026-10-30 | `eis-tabs` gets the control height (40px, like button, input and select). The labels fill it and center the text | Tabs next to a button in a toolbar had a different height (38px vs 32px `--sm`) and looked misaligned |
| 2026-10-30 | Favicon in `src/shared/brand/`: an ink square (`neutral.900`, 7px corner) with a lowercase "e" in `neutral.0` and one accent dot (`orange.500`). `favicon.svg` plus a 180×180 `apple-touch-icon.png` (square, no corner: the OS rounds it). Every page of the site links it | Author's request. The dot follows the accent rule: one small mark, never decoration |
| 2026-10-27 | One minified file per scope in `dist/` (`eis-web.min.css`, `eis-app.min.css`), generated by `scripts/build-css.py` (standard library only) and committed with every release tag | A project links one file and loads it in one request. Answers the cost of chained imports. The `src/` entries stay for development |
| 2026-11-03 | Priority and "New" chips move from the `eis-app-meta` line under a task into the task title, at its end after a no-break space. In the title a chip is `display:inline`, so it wraps with the last word. In a done or cancelled title it stays `inline-flex`, so the line-through does not cross it | Author: a chip on a line of its own cost a whole line per task. An atomic chip (inline-flex) wraps alone even after a no-break space in Chrome |
| 2026-11-03 | v0.8.0: `--surface-selected` and `--surface-hover` tokens, `--ink-muted` #6d6d6d, mobile drawer (`eis-app-topbar` + `sidebar.js`), nav link + arrow, flexible field rows with `eis-grow`, priority/cancelled/add-bar/notes app pieces, priority chip inline at the end of the task title | Release |
| 2026-11-03 | v0.7.0: `eis-app-tasks` removed (groups are `eis-disclosure`, the task table is `eis-app-task-table`), stacked disclosure lines, width tokens and helpers | Release |
| 2026-11-03 | Width tokens `--width-100`…`500` (128/192/256/360/480px) and width helpers `eis-width-fit`, `eis-width-100`…`500`, shared. A form row with a width helper on a field becomes a wrapping flex row. `eis-app-form-row--lead` (same day) removed: a helper on the short field does it | Author: widths as helpers, like the other helpers, instead of a modifier for one layout |
| 2026-11-03 | `eis-app-tasks` removed. `eis-disclosure` is the only element that opens and closes: it takes the group heading style (label type, `--font-size-200`, ink), the line between stacked items and a table right under the summary. The task table layout stays in the app scope as `eis-app-task-table` on the `<table>`. Disclosure rules reach only `> summary`, so nested `<details>` keep their own style | Author: two components did the same job, and only one drew the dividers. One element, one look |
| 2026-11-03 | Task pieces move from the plugin pages into the app scope: `eis-app-priority--*` (five priority colours on a chip), `eis-app-task-title--cancelled` and `--editable`, an inline icon button in `eis-app-notes`, `eis-app-add-bar` | The task manager drew them with page CSS, so a second page with tasks (manager assistant) could not look the same without copying it |
| 2026-11-04 | `eis-form`, `eis-form__actions` and `eis-field--wide` go into the shared elements: a `<form>` on an `eis-panel` with its fields in two equal columns, a wide field on a row of its own, the actions at the right under a `--line`. One column at ≤640px. `eis-app-form-row` stays in the app scope: it is a row of fields inside `eis-panel__body` (settings), not a whole form | The Fields specimen was styled only on `elements.html`, so projects that copy `src/` could not use it. The two do not overlap: `eis-form` is the panel, `eis-app-form-row` is one row in a panel body |
| 2026-11-04 | `eis-metrics` element (`<dl>`): one column per cell, a `--line` between cells, the first `<dd>` in `metric` type, the context `<dd>` below it. One column at ≤640px. `eis-app-metrics` stays as it is, a separate app component (accent dot, 2 × 2 at ≤760px, `--app-size-metric` height) | The Metrics specimen was styled only on `elements.html`, so projects that copy `src/` could not use it. Columns follow the cells (the page CSS had three fixed columns), as in `eis-app-metrics`. Merging the two is an open question |
| 2026-11-04 | `eis-list` element (`<ul>`/`<ol>`): rows split by `--line`, optional avatar, growing `<p>` with `<small>` description, trailing items that do not shrink. Box from `eis-panel` on the list, or inside `eis-panel__body` with `eis-bleed`. Replaces the page-only `eis-people` | The Lists specimen was styled only on `elements.html`, so projects that copy `src/` could not use it. No layout modifier: the existing `eis-bleed` covers the in-body case |
| 2026-11-04 | `<hr>` is a hairline (`--border-width-100`, `--line`, no margin; to the edges inside `eis-panel__body`). In `eis-list`, a row's main part can be any element with `eis-grow` (a form that edits the row) | A settings panel needed a clear split between two lists of the same body. The browser `hr` (inset, grey, with margins) did not match the hairlines. A row edited in place has a form, not a `<p>` |
| 2026-11-04 | `eis-web-proof` in the web scope (from the page-only `eis-proof` of the Fieldkit landing): an open band of proof numbers, a `--line` above the band and under each cell, cells that wrap at 200px or more, the context line in muted ink. It does not reuse the shared `eis-metrics` | The two look different: `eis-metrics` is a row of cells in a panel with a vertical `--line` between cells, one column per cell, and stacks at ≤640px. The proof band has no panel and wraps 4 → 3 + 1 → 1 with horizontal rules. Using `eis-metrics` would change the page. Merging the two is an open question |
| 2026-11-04 | `eis-web-proof` in the web scope (from the page-only `eis-proof` of the Fieldkit landing). An open band of proof numbers: a `--line` above the band and under each cell, cells that wrap at 200px or more, muted context lines. It does not reuse the shared `eis-metrics` | The two look different. `eis-metrics` is a row of cells in a panel, with a vertical `--line` between cells. It stacks at ≤640px. The proof band has no panel and wraps 4 → 3 + 1 → 1 with horizontal rules. Using `eis-metrics` would change the page. Merging the two is an open question |
| 2026-11-04 | `eis-web-card__figure` and `eis-web-card__figure--accent` in the web scope (from the page-only `eis-card-figure` and `is-accent`): a card figure with one short code at the bottom left in large mono type, and an accent fill as a colour variant | The system names variants with a BEM modifier (`eis-button--accent`, `eis-chip--accent`), never with `is-*`. The figure is a part of `eis-web-card`, so it takes the `__figure` name |
| 2026-11-04 | `eis-web-plans`, `eis-web-plan` and `eis-web-plan__price` in the web scope (from the page-only `eis-plans`, `eis-plan` and `eis-price` of the Fieldkit landing). A grid of pricing cards on `eis-panel`. The price is in `metric` type, the period in mono. A feature list with a dash marker fills the card, and the button sits at the bottom left | Pricing cards are a common landing section. The page CSS set type and colour, which the manual does not allow. The price is a part of the plan card, so it takes the `__price` name |
| 2026-11-04 | `eis-web-faq` in the web scope (from the page-only `eis-faq` of the Fieldkit landing): a panel of disclosures, the answer `<p>` in muted ink with padding and a 64ch limit. The Fieldkit page now has no `<style>` | The answer style is for landing FAQs only, so it stays in the web scope. A shared padding for disclosure content is an open question |
| 2026-11-04 | One metrics element: `eis-metrics` (shared). `eis-app-metrics` and the `--app-size-metric` token are removed. `eis-metrics` takes what only the app class did: an accent dot before the label (`eis-metrics__cell--accent`, a BEM modifier instead of `eis-is-accent`), the context line in mono and `--ink-muted`, and at ≤760px two or four cells in two columns (2 × 2). The min height is the shared `--space-400` × 2 (128px, the app had 136px). Other counts stack at ≤640px, as before. The three dashboard examples now use `eis-metrics` | Author: two rule sets for one structure. The dashboards render the same at 1440, 900 and 360px: the content of a cell is taller than both min heights. Closes Open #8 |
| 2026-11-04 | Frame classes of the documentation pages (`index.html`, `foundations`, `elements`, `examples`) move from `eis-` to `doc-`: `doc-swatch`, `doc-specimen`, `doc-demo`, `doc-example` and the rest. `scripts/check-css.py` fails when a page uses an `eis-*` class that is not in `src/**/*.css` | A page class with the `eis-` prefix looked like part of the system, and nothing stopped a real element (`eis-list`) from staying in a page `<style>` |
| 2026-11-03 | Stacked `eis-disclosure` elements get a `--line` between them (`.eis-disclosure + .eis-disclosure`) | The manual already said so, but the CSS did not draw it: a list of closed disclosures had no dividers, unlike `eis-app-tasks` groups |
| 2026-10-25 | Reference images removed from the repository. Pinterest links are the source of record | Keep the repository small (82 MB of images) |
| 2026-10-25 | Scopes: `src/shared/` (tokens, base, elements, one `shared.css` entry), `src/web/` (sites and docs) and `src/app/` (dashboards). Scope tokens reference shared ones. Prefixes `eis-web-`/`--web-` and `eis-app-`/`--app-`, checked by `scripts/check-css.py` | Several systems in one: same colours and spacing, no conflicts. Copy shared + one scope to start a project |
| 2026-11-09 | `eis-app-sidebar__foot` takes one `eis-app-nav__section` before the toggle: plain (underlined) links under a label, padded `--space-100` so label and links line up with the toggle's arrow. Section labels in the app sidebar (nav and footer) are `--color-neutral-500` (3.4:1 on the panel, below 4.5:1 for small text) | Author: the links to the other eis-ops plugin pages move from the nav to the bottom of the sidebar, and the group labels step back from the items |
| 2026-11-09 | `eis-multiselect` element (shared): native checkboxes in a `<details>` list under a field box, checked options shown as chips by `shared/js/multiselect.js`. New chip part `eis-chip__remove` (Lucide `x`, drawn by the CSS), new CSS icons `chevron-down` and `x`. A `legend` in `fieldset.eis-field` floats, so it takes the same gap to the control as a label (it had none) | A field had to hold many values and show them. Checkboxes keep it native and working without JavaScript. Reference: codefronts.com multi-select tag dropdown with chips |
| 2026-11-09 | Hand-drawn icons replaced by Lucide: the `eis-select` chevron (two gradients) is now `chevron-down`, the `eis-checkbox` check (a rotated border) is now `check`. `build-icons.py` writes `--icon-chevron-down-ink`, a copy with the stroke in `--ink`, because a `<select>` background cannot take `currentColor` | Every icon comes from Lucide. The select and the multi-select now show the same chevron |
| 2026-11-09 | `eis-form__actions` becomes the shared element `eis-actions`, with the same look: buttons at the right, in a row that wraps, `--space-100` gap, a `--line` above. It works in a form, in a panel body or alone. `.eis-form > .eis-actions` takes the whole row of the form grid. `eis-panel__footer` does not change: the Save of a settings panel stays there | Author: a group of actions is needed outside a form, too. A BEM part of `eis-form` could not be used there |
| 2026-11-09 | `eis-tabs`: the checked option takes `--surface-inverse` with `--ink-inverse` text, and the grey `--surface-canvas` it had moves to the hover of the other options. The focus ring moves 2px out of the option | Same states as the nav: black is the current item, grey is the pointer. The ink ring did not show on the ink fill |
| 2026-11-18 | A bare `<ul>`/`<ol>` is a text list: `disc`/`decimal` markers and a `--space-300` indent (`base.css`, at zero specificity). Every element built on a list (`eis-list`, breadcrumb, multi-select chips, the app and web lists) removes them in its own rule | A list of facts in running text (advances, risks) showed no bullets: the reset removed them from every list |
| 2026-11-19 | `eis-modal` element (shared): a native `<dialog>` opened with `showModal()` by `shared/js/modal.js` (`data-eis-modal-open`, `data-eis-modal-close`, `EisModal.open/close`). Parts `__head` (title + `__close`, Lucide `x` drawn by the CSS), `__body` (scrolls), `__footer` (actions at the right, under a line). `--radius-300`, no shadow. Backdrop `--surface-inverse` at 24% with a blur of half `--space-100`. Fade in and rise of `--space-100`, none with reduced motion. Esc, the x, Cancel and a click on the backdrop close it | A page had to ask for a short form on top of the page. The native dialog gives the top layer, the focus trap and Esc with no library. The parts follow the panel, so a modal reads as a panel above the page |
| 2026-12-15 | Token and variable names follow the DESIGN.md format (`DESIGN.md` at the repository root). A CSS variable is the DESIGN.md token path: `colors.<name>` → `--color-<name>`, `spacing.<name>` → `--spacing-<name>`, `rounded.<name>` → `--rounded-<name>`, `typography.<name>` → `--typography-<name>-<property>`. Renamed: `--surface-canvas` → `--color-canvas`, `--surface-*` → `--color-surface-*`, `--line` → `--color-hairline`, `--ink*` → `--color-ink*`, `--accent`/`--success`/`--danger` (and `-ink`) → `--color-*`, `--accent-on`/`--success-on`/`--danger-on` → `--color-on-accent`/`--color-on-success`/`--color-on-danger`, `--space-100…700` → `--spacing-xs…xxxl`, `--radius-100…400` → `--rounded-sm…xl`, `--type-*` → `--typography-*`, class `eis-type-*` → `eis-typography-*`, category hues `--color-pink` … → `--color-category-pink` …. New roles `--color-primary` and `--color-on-primary` (the primary button) and a new text style `typography.button`. No value changed. Earlier rows of this table keep the names of their date | Author: one vocabulary for the tokens, the CSS and the DESIGN.md that agents read. The names of the format (role names, t-shirt sizes) replace the steps of 100 for space and radius. Primitives (`--color-neutral-*`, `--font-*`, `--width-*`) keep their names |

### Open

1. **Neutral temperature:** cool is in use (provisional). Warm raw (PO-80, Architectural Cream) remains an alternative. The system cannot mix the two. In the interfaces, 3 of the 4 main references are neutral gray and only `main-4` is cream.
2. **Accent:** decided `#f35919` (see Made).
3. **Dark background:** neutral black (`#111`) or greenish Iron Core (`#222A2A`)? Depends on decision 1.
4. **Illustration palette:** have a secondary palette only for illustration (aqua, amber) or illustrate only with the system palette? Partly answered 2026-11-04: the category palette (see Made) may be used in illustration.
5. **Display:** is a third typographic slot (rounded or LCD) needed for covers?
6. **Status color:** ~~green and red?~~ Partly decided 2026-10-26: green `success` exists; no red, the accent marks problems.
7. **Color variant:** blue (`#1850A8`) as the only alternative variant to orange, swapping only the color?
8. **Metrics:** ~~should `eis-app-metrics` extend the shared `eis-metrics`?~~ Decided 2026-11-04: `eis-app-metrics` is removed. `eis-metrics` is the one metrics element (see Made).
9. **Proof band:** should the landing `eis-web-proof` become a layout of the shared `eis-metrics` (for example a `--band` modifier with no panel and wrapping cells)? Today the two have the same markup and two rule sets.
10. **Disclosure content:** should the shared `eis-disclosure` pad the content under its `<summary>` (as `eis-web-faq` does for its answers)? Today each page or component sets it.

## 8. History

- **2026-10-25:** first batch of 10 Teenage Engineering references and 15 from the retrofuturism moodboard.
- **2026-10-25:** interface board with 66 pins, 4 of them marked as main.
