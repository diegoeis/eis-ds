# Tokens: usage

Which variable to use for what. Shared variables come from `src/shared/css/tokens.css`. Scope variables (`--web-*`, `--app-*`) come from `src/<scope>/css/tokens.css`. All are generated — never edit them.

**One name everywhere.** A variable has the name of its token in `DESIGN.md` (the file at the repository root that describes the system to coding agents): `colors.canvas` is `--color-canvas`, `spacing.sm` is `--spacing-sm`, `rounded.full` is `--rounded-full`, `typography.body` is the class `eis-typography-body` (a text style has no variables: [§5](#5-type)).

**Two layers.**
- **Semantic roles** (`--color-canvas`, `--color-surface-*`, `--color-ink*`, `--color-hairline`, `--color-primary`, `--color-accent*`, `--color-on-*`) carry meaning: each one is a behaviour (a status, an action, a surface, the text on a fill). A role exists even when its value is the same as another variable today, because a mode (dark, paper) can change it. For backgrounds, text, lines and the accent colour you **MUST** use the role, never the primitive behind it.
- **Primitives** (`--color-neutral-*`, `--color-category-*`, `--spacing-*`, `--rounded-*`, `--width-*`, `--border-*`, `--font-*`): use them directly for everything that has no role: spacing, radii, type sizes and weights, the grey ramp for data and the category hues.

**No raw values.** You MUST NOT write a hex, rgb, px font size, px spacing or radius in piece CSS. If a value is missing, the token is missing: add it (see `docs/tokens.md`), don't hard-code it. [§8](#8-allowed-raw-values) lists the allowed exceptions.

---

## 1. Colour roles

| Variable | Value | Use for | MUST NOT |
|---|---|---|---|
| `--color-canvas` | `#f7f7f7` | Page background. Hover background of secondary/ghost controls. Background of an open disclosure summary. | Use as a card or panel background. |
| `--color-surface-raised` | `#ffffff` | Background of a default button: a control raised above the canvas. Same value as `--color-surface-panel` today, another role (see the note below the table). | Use for panels, cards or other page areas. It is not a third surface level. |
| `--color-surface-panel` | `#ffffff` | Panels, the app sidebar, inputs, table backgrounds: the surface that holds content. The second and **last** surface level. | Stack a panel inside a panel to get a third level. Use a line instead. |
| `--color-surface-inverse` | `#111111` | The dark surface: active nav item, checked tab, table head, solid chip, black button (`eis-button--black`), code block. | Use for large areas. |
| `--color-primary` | `#111111` | **Fill** of the main action of a view or of a panel: the primary button (`eis-button--primary`). Ink, not the accent. Same value as `--color-surface-inverse` today, another role. | Use it for a surface that is not an action (that is `--color-surface-inverse`). |
| `--color-on-primary` | `#f7f7f7` | Text and icons **on** a `--color-primary` fill. 17.6:1. | Put on `--color-accent` (use `--color-on-accent`). |
| `--color-hairline` | `#cfcfcf` | **Every** border, divider and hairline: panels, table rows, separators, chip outlines. | Use `--color-ink` or any darker grey for borders of shapes, panels or cards. |
| `--color-ink` | `#111111` | Primary text, headings, numbers, checked controls, focus outline. | — |
| `--color-ink-muted` | `#6d6d6d` | Secondary text, metadata, placeholders, **outlines of interactive controls** (input, checkbox, radio, switch). 5.2:1 on panel, 4.8:1 on canvas, 4.5:1 on selected. | Use for decorative borders (that is `--color-hairline`). Put on `--color-surface-hover` (4.3:1) or `--color-surface-head` (3.8:1): both fail. |
| `--color-ink-inverse` | `#f7f7f7` | Text on `--color-surface-inverse`. | Put on `--color-accent` (use `--color-on-accent`). |
| `--color-accent` | `#f35919` | **Fills and marks** for the one thing that matters: overdue, conflict, urgent, record. | Use as text on light surfaces (3.1:1, fails). Decorate. Exceed ~5% of the visible area. |
| `--color-accent-ink` | `#b5400c` | The accent **as text**: overdue dates, error messages, current breadcrumb item. 4.7:1 on canvas. | Use as a fill. |
| `--color-on-accent` | `#111111` | Text and icons placed **on** a `--color-accent` fill. 5.6:1. | Use white on `--color-accent` (3.1:1, fails). |
| `--color-success` | `#2a9d5c` | **Fills** for a positive state: done, saved, sent. Also the save button when the page needs one (`eis-button--success`). | Use as text on light surfaces (2.9:1, fails). Use it to decorate or to compete with the accent. |
| `--color-success-ink` | `#16753f` | Success **as text**: "Saved", "Sent". 4.8:1 on canvas. | Use as a fill. |
| `--color-on-success` | `#111111` | Text and icons **on** a `--color-success` fill. 5.5:1. | Use white on `--color-success` (3.5:1, fails). |
| `--color-danger` | `#e5484d` | **Fill** of a danger button on hover. | Use as text (use `--color-danger-ink`), or to decorate. |
| `--color-danger-ink` | `#b42318` | Danger **as text** and the line of a danger button. 6.6:1 on white. | Use as a fill. |
| `--color-on-danger` | `#111111` | Text **on** a `--color-danger` fill. 4.8:1. | Use white on `--color-danger` (3.9:1, fails). |
| `--color-surface-head` | `#dddddd` | Head strip of a panel. Text on it is `--color-ink` (13.9:1). `eis-mono` and an outline chip in the head take `--color-ink` by themselves. `eis-label` is always `--color-ink`. | Put `--color-ink-muted` on it (3.8:1, fails). Use as a page area. |
| `--color-surface-selected` | `#f0f0f0` | Background of a selected table row: the row has `aria-selected="true"`. `eis-table` sets it. Every text role passes on it (`--color-ink` 16.6:1, `--color-ink-muted` 4.5:1, `--color-accent-ink` 5.0:1). | Use as a page area, a panel or a hover. |
| `--color-surface-hover` | `#eaeaea` | Background of a closed disclosure summary under the pointer. `eis-disclosure` sets it. Text on it is `--color-ink` (15.7:1): `eis-mono` in the summary takes `--color-ink` on hover by itself. `eis-label` is always `--color-ink`. `--color-accent-ink` passes (4.7:1). | Put `--color-ink-muted` on it (4.3:1, fails). Use as a page area or a selected state. |

**`--color-surface-panel` and `--color-surface-raised` have the same value today (white), with two roles.** `--color-surface-panel` is a surface that holds content (panel, sidebar, field, table). `--color-surface-raised` is a control raised above the canvas (the default button). Keep both: a mode (dark, paper) can give them different values. Use the role of the job, never the one with the right colour.

### Accent budget

- One accent per piece. If two things compete for it, one of them is not important.
- Small state marks do not count for this rule: a count badge (`eis-app-nav__count--accent`), an overdue dot, a due date in `--color-accent-ink`. They can be on the same piece as the one accent action.
- Accent covers ≤ 5% of the area. Exception: one "accent block" (a whole section in `--color-accent`) per page, declared on purpose.
- Normal data is grey. Accent marks only the exception.

### Pairing quick-reference

| Background | Text | Secondary text | Accent text |
|---|---|---|---|
| `--color-canvas` | `--color-ink` | `--color-ink-muted` | `--color-accent-ink` |
| `--color-surface-panel` | `--color-ink` | `--color-ink-muted` | `--color-accent-ink` |
| `--color-surface-selected` | `--color-ink` | `--color-ink-muted` | `--color-accent-ink` |
| `--color-surface-hover` | `--color-ink` | — (use `--color-ink`) | `--color-accent-ink` |
| `--color-surface-inverse` | `--color-ink-inverse` | — | — |
| `--color-accent` | `--color-on-accent` | — | — |
| `--color-success` | `--color-on-success` | — | — |

Any other pair MUST be measured (WCAG 2.1: 4.5:1 text, 3:1 large text and UI graphics) before use.

## 2. Neutral primitives

Use the role above whenever one exists. Use these primitives directly **only** for data visualisation and the cases listed.

| Variable | Value | Direct use allowed for |
|---|---|---|
| `--color-white` | `#ffffff` | — (use `--color-surface-panel` / `--color-surface-raised`) |
| `--color-neutral-0` | `#f7f7f7` | — (use `--color-canvas` / `--color-ink-inverse`) |
| `--color-neutral-50` | `#f0f0f0` | — (use `--color-surface-selected`) |
| `--color-neutral-100` | `#eaeaea` | — (use `--color-surface-hover`) |
| `--color-neutral-200` | `#dddddd` | Data ramp, lowest step. |
| `--color-neutral-300` | `#cfcfcf` | Data ramp. (As a border, use `--color-hairline`.) |
| `--color-neutral-400` | `#a3a3a3` | Data ramp. |
| `--color-neutral-500` | `#858585` | Data ramp. Icons and non-text graphics (3.4:1 on panel). Section labels in the app sidebar (`.eis-app-sidebar .eis-label`, author's choice). Never body text. |
| `--color-neutral-600` | `#6d6d6d` | Data ramp. (As text, use `--color-ink-muted`.) |
| `--color-neutral-700` | `#3a3a3a` | The hairline of `eis-web-inverse` only: the component applies it. Never data, text or a page surface. |
| `--color-neutral-800` | `#232323` | The canvas, head, selected and hover surface of `eis-web-inverse` only: the component applies it. Never data, text or a page surface. |
| `--color-neutral-900` | `#111111` | Data ramp, highest step. (As text, use `--color-ink`.) |

### Data ramp

Ordinal data (age, volume, intensity) goes from light to dark, low to high:

`--color-neutral-200` → `300` → `400` → `500` → `600` → `900`, and `--color-accent` for the exception (overdue, anomaly).

- Use as many steps as there are buckets, keeping the order. With fewer than 6 buckets, prefer skipping steps so neighbours differ more (e.g. 4 buckets: `200 · 400 · 600 · 900`).
- `200` and `300` are close (1.15:1). Don't put them next to each other when the difference matters.
- No hues for data. Status colours: `--color-success` (green) for a positive state, `--color-danger` (red) only on a remove/delete button. The accent still marks problems.

### Category colours

Seven hues tell groups apart: a team, a project, a topic, a calendar type. They are not data values and not states. Use them directly, as primitives.

| Variable | Value | `--color-ink` on it | Pastel tone | `--color-ink` on pastel |
|---|---|---|---|---|
| `--color-category-pink` | `#ff6a8c` | 6.9:1 | `#ffb4c6` | 11.3:1 |
| `--color-category-terracotta` | `#e8906e` | 7.8:1 | `#f4c8b6` | 12.4:1 |
| `--color-category-yellow` | `#ffd966` | 13.8:1 | `#ffecb2` | 16.1:1 |
| `--color-category-green` | `#98d9a4` | 11.5:1 | `#ccecd2` | 14.8:1 |
| `--color-category-aqua` | `#7fcfd0` | 10.6:1 | `#bfe7e8` | 14.2:1 |
| `--color-category-blue` | `#9db4ff` | 9.4:1 | `#cedaff` | 13.6:1 |
| `--color-category-lilac` | `#c3a6f2` | 9.0:1 | `#e1d2f8` | 13.3:1 |
| `--color-pastel` | `0.5` | — | — | — |

- The pastel tone is not a token. Mix the hue with white at `--color-pastel`:
  `color-mix(in srgb, var(--color-category-blue) calc(var(--color-pastel) * 100%), var(--color-white))`. On a chip, add `eis-chip--pastel` instead.
- `--color-category-green` is the green category. `--color-green-500` and `--color-green-700` are the success colours. Do not use one for the other.
- Text and icons on a category colour are `--color-ink`. `--color-ink-muted` fails on some of them (1.9:1 on pink). White fails on all of them.
- Use: chip fills, tag and legend dots, calendar events, illustration.
- Do not use: as text, as a page or panel surface, for a state (use `--color-accent`, `--color-success`, `--color-danger`), for ordinal data (use the data ramp).
- The fills are light. They do not reach 3:1 against the canvas (pastel yellow is 1.1:1). The text inside carries the meaning, so this is correct for a chip. A shape with no text in a category colour needs a `--color-hairline` border.

## 3. Space

Seven steps, each double the previous. Each has a job. Pick by job, not by eye.

| Variable | Value | Job |
|---|---|---|
| `--spacing-xs` | 8px | **Inside a component**: icon ↔ label, gap between chips, label ↔ field, field ↔ hint. |
| `--spacing-sm` | 16px | **Between siblings**: panel padding, table cell padding, list rows, gap between panels in a grid. |
| `--spacing-md` | 32px | **Between blocks**: page padding (desktop), gap between page regions, title ↔ content of a section. |
| `--spacing-lg` | 64px | **Between sections**: large section gaps on documentation and marketing pages. |
| `--spacing-xl` | 128px | **Large layout**: space around a hero or a page opening. |
| `--spacing-xxl` | 256px | **Large layout**: offsets on wide marketing pages. |
| `--spacing-xxxl` | 512px | **Large layout**: the largest offset on wide marketing pages. |

- Use the half step `calc(--spacing-xs / 2)` (4px) only in dense data: cell grids, tabs padding, list item gaps.
- Mobile page padding drops one step (`--spacing-md` → `--spacing-sm`).
- Use `--spacing-xl` to `--spacing-xxxl` only in page layout on wide screens. Never use them inside a component. Below 1024px, drop them to `--spacing-lg` or less.

### Width

Five fixed widths for a field or a block, used through the width helpers (`eis-width-100` … `eis-width-500`, `eis-width-fit` for "as wide as the content"; see elements.md, "Labels and helpers"). Pick the smallest that fits the longest value the field holds. In a row of fields (`eis-app-add-bar`, `eis-app-form-row`, `eis-app-filters__fields`) the step is the base and the minimum width of the field: it grows into the free room, and wraps when it no longer fits (layout.md §7, "Rows of fields").

| Variable | Value | Job |
|---|---|---|
| `--width-100` | 128px | A short value: a number, a date, a status select |
| `--width-200` | 192px | A word or two: a type, a name |
| `--width-300` | 256px | A short line: a title, an e-mail |
| `--width-400` | 360px | A path, a URL |
| `--width-500` | 480px | A long line |

## 4. Radius and line

| Variable | Value | Use for |
|---|---|---|
| `--rounded-sm` | 7px | Buttons, inputs, selects, tabs, nav items, small boxes, panels. |
| `--rounded-md` | 10px | The web sheet, web cards, the web code block. |
| `--rounded-lg` | 15px | Large surfaces: a card that stands alone, the modal. |
| `--rounded-xl` | 20px | The largest surfaces: sheets, hero blocks. |
| `--rounded-full` | 999px | Chips, switch, avatar, pills. |

Nested corners: an element inside a rounded box with padding uses the box radius minus the padding, so the curves stay parallel.
| `--border-width-100` | 1px | **The only line weight.** Every border and divider. |

- Only the focus outline uses 2px.
- No shadows. The only exception is the button hover glow (defined in `elements.css`), never at rest.

## 5. Type

Two voices. **Sans** (`--font-family-sans`, Geist) speaks text. **Mono** (`--font-family-mono`, Geist Mono) speaks for the instrument: labels, numbers, dates, codes, sources, navigation, buttons.

### Text styles — prefer these

Apply with the class (`.eis-typography-*`). A text style has no variables. In your own CSS, use the primitives of the style: the Spec column gives them in this order: `--font-family-*` / `--font-size-*` / `--font-weight-*` / `--font-letter-spacing-*` / `--font-line-height-*`. Example: `label` is `--font-family-mono`, `--font-size-100`, `--font-weight-medium`, `--font-letter-spacing-wide`, `--font-line-height-tight` and `text-transform: uppercase`.

| Style | Spec | Use for |
|---|---|---|
| `display` | sans 56 / 300 / −1.5 / 1 | Page title (`h1`). One per page. Use `clamp(--font-size-600, 5vw, --font-size-800)` for responsiveness. |
| `heading` | sans 24 / 400 / 1.25 | Section titles in documents and pages. |
| `lead` | sans 18 / 400 / 1.45 | Intro paragraph under a title. |
| `body` | sans 14 / 400 / 1.45 | Body text, UI text, task text, table text. The default on `<body>`. |
| *(long text)* | sans 18 / 400 / 1.6 | The running text of an article: `eis-web-prose` sets it. `--font-size-400` with `--font-line-height-relaxed`, at most `--web-size-measure` wide. Not a text style: use the component. |
| `metric` | mono 48 / 300 / −1.5 / 1 | Big numbers in panels and summaries. `--font-size-600` on mobile. |
| `mono` | mono 12 / 400 | Dates, times, sources, metadata, counts, codes. Also `.eis-mono`. |
| `label` | mono 10 / 500 / +0.88 / 1 / UPPERCASE | Panel titles, table headers, field labels, nav section titles. Also `.eis-label`. |
| `button` | mono 12 / 500 / +0.88 / 1 / UPPERCASE | Button and tab labels. `eis-button` and `eis-tabs` set it: do not apply it by hand. A size (`--sm`, `--lg`) changes the font size only. |

Rules:
- Numbers that line up (tables, metrics, counts) MUST be mono with `font-variant-numeric: tabular-nums` (`.eis-mono` and `.eis-num` already do it).
- UPPERCASE is only for the `label` and `button` styles. Running text MUST be sentence case.
- Weights: 300 for display/metric, 400 for text, 500 for labels and emphasis, 600 only for the brand mark. No bold (700).
- Don't invent sizes. Use `--font-size-100…800`.
- Line heights: `--font-line-height-tight` (1) for display and metrics, `-snug` (1.25) for headings, `-normal` (1.45) for body text, `-relaxed` (1.6) only for long reading text (`eis-web-prose`).

## 6. Mode

Only the light mode exists. Pieces MUST still use roles for surfaces/ink/line/accent so a dark mode can be added by redefining roles only.

The web scope has one local dark section, `eis-web-inverse` (layout.md §7). It is not a mode: it redefines the roles inside one section with neutral primitives (surface `--color-neutral-900`, hover `--color-neutral-800`, text `--color-neutral-0`, muted text `--color-neutral-400`, hairline `--color-neutral-700`). The web scope has no variables for these values: each one would only copy a primitive. Because pieces use roles, every element in it works with no dark variant. Measured: `--color-neutral-0` on `--color-neutral-900` 17.6:1, `--color-neutral-400` 7.5:1 (6.2:1 on `--color-neutral-800`), `--accent` as link hover text 5.6:1, `--color-neutral-700` 1.7:1 (a hairline, like `--color-hairline` on the canvas).

## 7. Scope tokens

Use a scope token only inside that scope.

| Variable | Value | Use for |
|---|---|---|
| `--web-size-sheet` | 1440px | Max width of the landing sheet. |
| `--web-size-page` | 1280px | Max width of a documentation page. |
| `--web-font-size-hero` | 134px | Hero title. Use `clamp(--font-size-700, 9vw, --web-font-size-hero)`. |
| `--web-font-size-cta` | 100px | Closing call-to-action title. |
| `--web-font-size-sub` | 16px | Hero sub-paragraph (`eis-web-hero__sub`). |
| `--web-font-size-specimen` | 90px | Large type specimen. |
| `--web-font-size-title` | 88px | Title of an article or content page (`eis-web-hero--article`). Use `clamp(--font-size-600, 6.4vw, --web-font-size-title)`. |
| `--web-size-measure` | 640px | Max width of running text (`eis-web-prose`, the excerpt of a post): 70 to 75 characters a line at 18px. A length, not `ch`: `ch` changes with the font size. |
| `--app-size-sidebar` | 248px | Sidebar width. |
| `--app-size-sidebar-collapsed` | 64px | Collapsed sidebar width: the toggle plus the side padding. |
| `--app-size-main` | 1200px | Max width of the main content, without its padding. |
| `--app-size-aside` | 360px | Side column width. |
| `--app-size-nav-item` | 32px | Min height of a navigation item. |
| `--app-size-row` | 44px | Min height of a list row. |
| `--app-size-avatar` | 28px | Avatar size in lists. |
| `--app-size-filter-field` | 192px | Width of a labelled field in a filter bar (`eis-app-filters`). |
| `--app-size-filter-search` | 224px | Width of the search field in a filter bar. |
| `--app-size-form-field` | 256px | Min width of a column in a form row (`eis-app-form-row`). Columns wrap below it. |

## 8. Allowed raw values

The only places a literal number is acceptable in piece CSS:
- Component dimensions: control heights (40px, 24px chips), icon and avatar sizes, checkbox 16px, fixed sidebar width, column widths in a table.
- `calc(--spacing-xs / 2)` in dense data.
- `0`, `100%`, `1fr`, `auto`, percentages and viewport/container units in layout.
- Breakpoints in `@media`.
- Opacity `.4` for disabled.
