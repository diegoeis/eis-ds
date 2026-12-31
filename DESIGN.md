---
version: alpha
name: eis-ds
description: A minimal retrofuturist design system in plain HTML and CSS. It looks like an equipment manual that someone made too beautiful. Cool neutral surfaces, one 1px hairline for every border, a thin Geist sans voice for text and a Geist Mono voice for labels, numbers, buttons and data. Ink is the primary action colour. One orange accent marks the single thing that matters and covers 5% of the area or less. No shadows at rest, no gradients, no bold weight. Two scopes share one base and never mix. The web scope makes websites and documentation. The app scope makes dashboards and tools. Light mode only.

colors:
  primary: "#111111"
  on-primary: "#f7f7f7"
  accent: "#f35919"
  accent-ink: "#b5400c"
  on-accent: "#111111"
  success: "#2a9d5c"
  success-ink: "#16753f"
  on-success: "#111111"
  danger: "#e5484d"
  danger-ink: "#b42318"
  on-danger: "#111111"
  canvas: "#f7f7f7"
  surface-panel: "#ffffff"
  surface-raised: "#ffffff"
  surface-head: "#dddddd"
  surface-selected: "#f0f0f0"
  surface-hover: "#eaeaea"
  surface-inverse: "#111111"
  hairline: "#cfcfcf"
  ink: "#111111"
  ink-muted: "#6d6d6d"
  ink-inverse: "#f7f7f7"
  neutral:
    "0": "#f7f7f7"
    "50": "#f0f0f0"
    "100": "#eaeaea"
    "200": "#dddddd"
    "300": "#cfcfcf"
    "400": "#a3a3a3"
    "500": "#858585"
    "600": "#6d6d6d"
    "700": "#3a3a3a"
    "800": "#232323"
    "900": "#111111"
  category:
    pink: "#ff6a8c"
    terracotta: "#e8906e"
    yellow: "#ffd966"
    green: "#98d9a4"
    aqua: "#7fcfd0"
    blue: "#9db4ff"
    lilac: "#c3a6f2"

typography:
  display:
    fontFamily: Geist
    fontSize: 56px
    fontWeight: 300
    lineHeight: 1
    letterSpacing: -1.5px
  heading:
    fontFamily: Geist
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0px
  lead:
    fontFamily: Geist
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
  body:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
  metric:
    fontFamily: Geist Mono
    fontSize: 48px
    fontWeight: 300
    lineHeight: 1
    letterSpacing: -1.5px
  mono:
    fontFamily: Geist Mono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
  label:
    fontFamily: Geist Mono
    fontSize: 10px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0.88px
  button:
    fontFamily: Geist Mono
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0.88px
  web-hero:
    fontFamily: Geist
    fontSize: 134px
    fontWeight: 300
    lineHeight: 1
    letterSpacing: -2.4px
  web-cta:
    fontFamily: Geist
    fontSize: 100px
    fontWeight: 300
    lineHeight: 1
    letterSpacing: -2.1px

rounded:
  sm: 7px
  md: 10px
  lg: 15px
  xl: 20px
  full: 999px

spacing:
  xs: 8px
  sm: 16px
  md: 32px
  lg: 64px
  xl: 128px
  xxl: 256px
  xxxl: 512px

motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: linear
  surface-enter:
    duration: 160ms
    delay: 0ms
    timingFunction: ease

components:
  button:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-black:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-success:
    backgroundColor: "{colors.success}"
    textColor: "{colors.on-success}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-danger:
    textColor: "{colors.danger-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-danger-hover:
    backgroundColor: "{colors.danger}"
    textColor: "{colors.on-danger}"
  button-ghost:
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  button-sm:
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 0 12px
    height: "{spacing.md}"
  button-lg:
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.md}"
    height: 48px
  button-icon:
    rounded: "{rounded.sm}"
    padding: 0px
    size: 40px
  chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
    padding: 0 10px
    height: 24px
  chip-clickable:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
    padding: 0 10px
    height: 24px
  chip-clickable-hover:
    backgroundColor: "{colors.surface-hover}"
    textColor: "{colors.ink}"
  chip-outline:
    textColor: "{colors.ink-muted}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
  chip-solid:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
  chip-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
  chip-success:
    backgroundColor: "{colors.success}"
    textColor: "{colors.on-success}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
  chip-category:
    backgroundColor: "{colors.category.blue}"
    textColor: "{colors.ink}"
    typography: "{typography.mono}"
    rounded: "{rounded.full}"
  input:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.sm}"
    height: 40px
  textarea:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
    height: 96px
  select:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.md} 0 {spacing.sm}"
    height: 40px
  field-label:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  field-hint:
    textColor: "{colors.ink-muted}"
    typography: "{typography.mono}"
  field-error:
    textColor: "{colors.accent-ink}"
    typography: "{typography.mono}"
  checkbox:
    backgroundColor: "{colors.surface-panel}"
    rounded: 3px
    size: 16px
  checkbox-checked:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ink-inverse}"
    rounded: 3px
    size: 16px
  radio:
    backgroundColor: "{colors.surface-panel}"
    rounded: "{rounded.full}"
    size: 16px
  radio-checked:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ink-inverse}"
    rounded: "{rounded.full}"
    size: 16px
  switch:
    backgroundColor: "{colors.surface-panel}"
    rounded: "{rounded.full}"
    width: 32px
    height: 18px
  switch-checked:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ink-inverse}"
    rounded: "{rounded.full}"
    width: 32px
    height: 18px
  tabs:
    backgroundColor: "{colors.surface-panel}"
    rounded: "{rounded.sm}"
    padding: 4px
    height: 40px
  tabs-option:
    textColor: "{colors.ink-muted}"
    typography: "{typography.button}"
    rounded: 3px
    padding: "0 {spacing.sm}"
    height: 30px
  tabs-option-checked:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    typography: "{typography.button}"
    rounded: 3px
    padding: "0 {spacing.sm}"
    height: 30px
  table-head:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    typography: "{typography.label}"
    padding: "12px {spacing.sm}"
  table-cell:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "{spacing.sm}"
  table-row-selected:
    backgroundColor: "{colors.surface-selected}"
    textColor: "{colors.ink}"
  panel:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
  panel-head:
    backgroundColor: "{colors.surface-head}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "{spacing.sm}"
  panel-body:
    padding: "{spacing.sm}"
  panel-footer:
    padding: "{spacing.sm}"
  disclosure-summary:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "{spacing.sm}"
  disclosure-summary-hover:
    backgroundColor: "{colors.surface-hover}"
    textColor: "{colors.ink}"
  disclosure-summary-open:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  modal:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    width: 480px
  modal-head:
    backgroundColor: "{colors.surface-head}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "{spacing.xs} {spacing.xs} {spacing.xs} {spacing.sm}"
  metrics-cell:
    textColor: "{colors.ink}"
    typography: "{typography.metric}"
    padding: "{spacing.sm}"
    height: "{spacing.xl}"
  list-row:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "{spacing.sm}"
  avatar:
    textColor: "{colors.ink-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    size: 28px
  breadcrumb:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  breadcrumb-current:
    textColor: "{colors.accent-ink}"
    typography: "{typography.label}"
  link:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  link-hover:
    textColor: "{colors.accent-ink}"
  icon:
    size: "{spacing.sm}"
  app-sidebar:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "{spacing.md} {spacing.sm} 0"
    width: 248px
  app-nav-item:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "0 {spacing.xs}"
    height: "{spacing.md}"
  app-nav-item-hover:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  app-nav-item-current:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
  app-nav-count-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.mono}"
    rounded: 2px
    padding: "2px {spacing.xs}"
  app-topbar:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    padding: "{spacing.xs} {spacing.sm}"
  app-main:
    padding: "{spacing.md}"
    width: 1200px
  app-page-head:
    textColor: "{colors.ink}"
    typography: "{typography.display}"
  app-cells:
    backgroundColor: "{colors.neutral.200}"
    rounded: 2px
    padding: "{spacing.sm}"
  web-sheet:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    width: 1440px
  web-hero:
    textColor: "{colors.ink}"
    typography: "{typography.web-hero}"
    padding: "{spacing.lg} 0 0"
  web-hero-plain:
    textColor: "{colors.ink}"
    typography: "{typography.web-hero}"
    padding: "{spacing.lg} 0"
  web-hero-article:
    textColor: "{colors.ink}"
    typography: "{typography.lead}"
    padding: "{spacing.lg} 0"
  web-inverse:
    backgroundColor: "{colors.neutral.900}"
    textColor: "{colors.neutral.0}"
  web-prose:
    textColor: "{colors.ink}"
    width: 640px
  web-post:
    textColor: "{colors.ink}"
    typography: "{typography.heading}"
  web-post-list:
    textColor: "{colors.ink}"
    padding: "{spacing.md} 0"
  web-post-list-compact:
    textColor: "{colors.ink}"
    padding: "{spacing.sm} 0"
  web-post-list-compact-hover:
    backgroundColor: "{colors.surface-hover}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  web-listhead:
    textColor: "{colors.ink}"
    padding: "0 0 {spacing.sm}"
  web-section:
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    padding: "{spacing.lg} 0"
  web-card:
    backgroundColor: "{colors.surface-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.lead}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm}"
  web-card-figure:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    padding: "{spacing.sm}"
  web-card-figure-accent:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    padding: "{spacing.sm}"
  web-code:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    typography: "{typography.mono}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  web-cta:
    textColor: "{colors.ink}"
    typography: "{typography.web-cta}"
    padding: "{spacing.lg} 0"
  web-docnav-item-current:
    backgroundColor: "{colors.surface-inverse}"
    textColor: "{colors.ink-inverse}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
  web-footer:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "{spacing.md} 0"
---

# eis-ds

## Overview

eis-ds is minimal retrofuturism. It shows the future as people imagined it from the 1960s to the 1990s: lab equipment, a radio, a calculator, a home computer. It draws that future with the discipline of today. The anchor reference is the product language of Teenage Engineering. One sentence guides every piece: it looks like an equipment manual that someone made too beautiful.

The system is for people who build interfaces fast, alone or with a coding agent, and want one consistent result: internal tools, dashboards, landing pages, documentation. The feeling is calm, exact and technical. A dashboard is dense. A landing page is open. The two use the same parts.

The page is a cool neutral canvas (`{colors.canvas}` — #f7f7f7). Content sits in white panels (`{colors.surface-panel}` — #ffffff). One 1px line (`{colors.hairline}` — #cfcfcf) draws every border and every divider. There are two surface levels and no third one.

Type has two voices. **Geist** speaks text, in thin weights. **Geist Mono** speaks for the instrument: labels, numbers, dates, codes, buttons. Colour is almost absent. Ink (`{colors.primary}` — #111111) fills the main action. One orange accent (`{colors.accent}` — #f35919) marks the one thing that matters.

The system is plain HTML and CSS, with no framework. It has a shared base and two scopes that never mix. The **web** scope (classes `eis-web-*`) makes websites, landing pages and documentation. The **app** scope (classes `eis-app-*`) makes dashboards and tools. Every class starts with `eis-`.

**Key Characteristics:**
- Two surface levels only: `{colors.canvas}` for the page and `{colors.surface-panel}` for content. No background grid, no gradient.
- One line weight: 1px in `{colors.hairline}` for every border and divider. Only the focus outline uses 2px.
- No shadows at rest. The only shadow is the glow of a button under the pointer.
- Two type voices: Geist for text, Geist Mono for labels, numbers, buttons and metadata. Weights 300, 400 and 500. No bold.
- Uppercase is for `{typography.label}` and `{typography.button}` only, with 0.88px tracking.
- Ink is the primary action colour. The primary button is `{colors.primary}` with `{colors.on-primary}` text.
- One accent per piece (`{colors.accent}`), on 5% of the visible area or less. Text on the accent is `{colors.on-accent}`, never white.
- Small radii: `{rounded.sm}` (7px) for controls and panels, `{rounded.full}` for chips and switches.
- A doubling space scale: 8, 16, 32, 64, 128, 256, 512px. Each step has one job.
- Numbers that line up are mono with tabular figures. Counts have a leading zero: `06`, `01`.
- Semantic HTML and native controls. A table is a `<table>`. A control is a `<button>`, an `<input>` or a `<details>`.
- Every piece works from 360px to wide screens with no horizontal scroll.

### From Token to CSS

A token of this file and a CSS variable of the system have the same name. Use the variable. Do not write the value.

| Token in this file | CSS variable | Example |
|---|---|---|
| `colors.<name>` | `--color-<name>` | `{colors.surface-panel}` is `var(--color-surface-panel)` |
| `colors.<group>.<name>` | `--color-<group>-<name>` | `{colors.neutral.200}` is `var(--color-neutral-200)` |
| `spacing.<name>` | `--spacing-<name>` | `{spacing.sm}` is `var(--spacing-sm)` |
| `rounded.<name>` | `--rounded-<name>` | `{rounded.full}` is `var(--rounded-full)` |
| `typography.<name>` | the class `eis-typography-<name>`. No variable: each value of a style is a primitive (`--font-family-*`, `--font-size-*`, `--font-weight-*`, `--font-line-height-*`, `--font-letter-spacing-*`) | `{typography.body}` is `class="eis-typography-body"`. In your own CSS: `var(--font-size-300)`, `var(--font-line-height-normal)` |
| `components.<name>` | the class `eis-<name>` | `button-primary` is `class="eis-button eis-button--primary"` |

- Link one stylesheet: `dist/eis-web.min.css` or `dist/eis-app.min.css`. It holds the variables and the classes.
- A component of this file is a class of the system. Use the class. Do not build the component again from its tokens.
- Your own CSS holds layout only: grids, regions, positions. It uses the variables above and no raw value for colour, type, space or radius.
- The two web text styles are scope tokens. `{typography.web-hero}` is `--web-font-size-hero` and `{typography.web-cta}` is `--web-font-size-cta`.
- The full rules, with HTML to copy, are in `@docs/manual/tokens-usage.md`, `@docs/manual/elements.md`, `@docs/manual/layout.md` and `@docs/manual/checklist.md`.

### Use and Customize

Start with an eis-ds component. To customize it, put one project class next to its class and use the variables. The principles, with an example, are in `@docs/manual/elements.md`, section "Use and customize".

Helper classes change one aspect of a component with one token value, in the HTML: `eis-m-*` and `eis-p-*` (margin and padding: `0` and the spacing steps, on all sides, `x`, `y`, `t`, `r`, `b`, `l`), `eis-bg-*` (the fill roles, the category colours, `none`) and `eis-border` with `eis-border-<width>`, `eis-border-<colour>` and `eis-border-0`. Example: `<div class="eis-panel eis-border-0 eis-bg-canvas">`. They use `!important`, so they win over the component. The list is in `@docs/manual/elements.md`, "Labels and helpers".

## Colors

The palette is cool neutrals and one orange. Backgrounds, text, lines and the accent MUST use a role. The neutral ramp and the category hues are for data and for groups only. A role gives a behaviour (a status, an action, a surface, the text on a fill). It stays when its value is the same as another variable: Primary has the value of Ink, Raised has the value of Panel.

### Brand & Accent
- **Primary** (`{colors.primary}` — #111111): Fill of the main action of a view or of a panel: the primary button. It is ink, not the accent.
- **On Primary** (`{colors.on-primary}` — #f7f7f7): Text and icons on a primary fill. 17.6:1.
- **Accent** (`{colors.accent}` — #f35919): Fills and marks for the one thing that matters: overdue, conflict, urgent, record. Never text on a light surface (3.1:1, fails). Never decoration.
- **Accent Ink** (`{colors.accent-ink}` — #b5400c): The accent as text: an overdue date, an error message, the current breadcrumb item, a link under the pointer. 4.7:1 on canvas. Never a fill.
- **On Accent** (`{colors.on-accent}` — #111111): Text and icons on an accent fill. 5.6:1. White on the accent fails.

### Surface
- **Canvas** (`{colors.canvas}` — #f7f7f7): Page background. Also the hover background of ghost controls and navigation items, and the background of an open disclosure summary. Never a panel background.
- **Panel** (`{colors.surface-panel}` — #ffffff): Panels, the app sidebar, inputs and tables. The second and last surface level.
- **Raised** (`{colors.surface-raised}` — #ffffff): Background of a default button. Same value as the panel today, with another role. A future mode can give them different values.
- **Head** (`{colors.surface-head}` — #dddddd): Head strip of a panel and of a modal. Text on it is `{colors.ink}`. `{colors.ink-muted}` fails on it (3.8:1).
- **Selected** (`{colors.surface-selected}` — #f0f0f0): Background of a selected table row.
- **Hover** (`{colors.surface-hover}` — #eaeaea): Background of a closed disclosure summary under the pointer. `{colors.ink-muted}` fails on it (4.3:1).
- **Inverse** (`{colors.surface-inverse}` — #111111): The dark surface: the current navigation item, the checked tab, the table head, the solid chip, the code block. Not for large areas.

### Hairlines
- **Hairline** (`{colors.hairline}` — #cfcfcf): Every border, divider and hairline: panels, table rows, separators, chip outlines. Do not use ink or a darker grey for the border of a shape, a panel or a card.
- The outline of an interactive control (input, checkbox, radio, switch) is `{colors.ink-muted}`, not the hairline. It becomes `{colors.ink}` under the pointer and on focus.

### Text
- **Ink** (`{colors.ink}` — #111111): Primary text, headings, numbers, labels, checked controls and the focus outline.
- **Ink Muted** (`{colors.ink-muted}` — #6d6d6d): Secondary text, metadata and placeholders. 5.2:1 on panel, 4.8:1 on canvas, 4.5:1 on selected.
- **Ink Inverse** (`{colors.ink-inverse}` — #f7f7f7): Text on `{colors.surface-inverse}`. Never on the accent.

### Semantic
- **Success** (`{colors.success}` — #2a9d5c): Fill for a positive state: done, saved, sent. Never text on a light surface (2.9:1, fails).
- **Success Ink** (`{colors.success-ink}` — #16753f): Success as text: "Saved", "Sent". 4.8:1 on canvas.
- **On Success** (`{colors.on-success}` — #111111): Text on a success fill. 5.5:1.
- **Danger** (`{colors.danger}` — #e5484d): Fill of a danger button under the pointer. Never decoration.
- **Danger Ink** (`{colors.danger-ink}` — #b42318): Danger as text and the line of a danger button. 6.6:1 on white.
- **On Danger** (`{colors.on-danger}` — #111111): Text on a danger fill. 4.8:1.
- There is no warning colour and no information colour. The accent marks a problem.

### Neutral
- **Neutral ramp** (`{colors.neutral.0}` #f7f7f7, `{colors.neutral.50}` #f0f0f0, `{colors.neutral.100}` #eaeaea, `{colors.neutral.200}` #dddddd, `{colors.neutral.300}` #cfcfcf, `{colors.neutral.400}` #a3a3a3, `{colors.neutral.500}` #858585, `{colors.neutral.600}` #6d6d6d, `{colors.neutral.700}` #3a3a3a, `{colors.neutral.800}` #232323, `{colors.neutral.900}` #111111): The grey palette behind the roles. Use a role when a role exists.
- Use the ramp directly for ordinal data only: age, volume, intensity. It goes from light to dark, low to high: `200`, `300`, `400`, `500`, `600`, `900`. `{colors.accent}` marks the exception. With fewer than six buckets, skip steps so that neighbours differ more.
- `{colors.neutral.700}` and `{colors.neutral.800}` are not for data. They are the hairline and the hover surface of the dark section of the web scope (`eis-web-inverse`).
- `{colors.neutral.500}` also colours icons and other non-text graphics, and the section labels of the app sidebar. Never body text.
- There are no hues for data.

### Category
- **Category hues** (`{colors.category.pink}` #ff6a8c, `{colors.category.terracotta}` #e8906e, `{colors.category.yellow}` #ffd966, `{colors.category.green}` #98d9a4, `{colors.category.aqua}` #7fcfd0, `{colors.category.blue}` #9db4ff, `{colors.category.lilac}` #c3a6f2): They tell groups apart: a team, a project, a topic, a calendar type. Use them for chip fills, tag and legend dots, calendar events and illustration.
- Text on a category hue is `{colors.ink}`. White fails on all of them.
- A pastel tone is the hue mixed with white at 50%. It is not a token. On a chip, add the class `eis-chip--pastel`.
- A category hue is never text, never a surface, never a state and never ordinal data.

## Typography

### Font Family
The system uses **Geist** for text and **Geist Mono** for the instrument voice. Both load from Google Fonts with the stylesheet.

- Geist (weights 300 and 400): titles, intro paragraphs, body, UI text, table text.
- Geist Mono (weights 300, 400 and 500): labels, numbers, dates, times, sources, codes, buttons, tabs.

### Hierarchy

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.web-hero}` | 134px | 300 | 1 | -2.4px | Web hero title. Fluid: `clamp(48px, 9vw, 134px)`. Geist |
| `{typography.web-cta}` | 100px | 300 | 1 | -2.1px | Web closing call to action. Fluid: `clamp(48px, 7vw, 100px)`. Geist |
| `{typography.display}` | 56px | 300 | 1 | -1.5px | Page title (`h1`), one per page, and web section titles. Fluid: `clamp(36px, 5vw, 56px)`. Geist |
| `{typography.heading}` | 24px | 400 | 1.25 | 0 | Section titles in documents and pages. Hero lead. Geist |
| `{typography.lead}` | 18px | 400 | 1.45 | 0 | Intro paragraph under a title. Card titles. Geist |
| `{typography.body}` | 14px | 400 | 1.45 | 0 | Body text, UI text, table text. The default on `<body>`. Geist |
| `{typography.metric}` | 48px | 300 | 1 | -1.5px | Large numbers in panels and summaries. 36px on mobile. Geist Mono |
| `{typography.mono}` | 12px | 400 | 1.45 | 0 | Dates, times, sources, metadata, counts, codes, chips. Class `eis-mono`. Geist Mono |
| `{typography.label}` | 10px | 500 | 1 | 0.88px | Panel titles, table heads, field labels, navigation section titles. UPPERCASE. Class `eis-label`. Geist Mono |
| `{typography.button}` | 12px | 500 | 1 | 0.88px | Button and tab labels. UPPERCASE. Geist Mono |

### Principles
The line between the two voices is strict. Text that a person reads is Geist. Text that an instrument shows is Geist Mono. Do not put body text in mono. Do not put a number that lines up in sans.

Size carries the hierarchy, not weight. Display and metric type are large and thin (300). Text is 400. Labels and buttons are 500. Weight 600 is for the brand mark only. Bold (700) does not exist. For more emphasis, make the type larger, not heavier.

Numbers that line up in tables, metrics and counts MUST be mono with `font-variant-numeric: tabular-nums`. The classes `eis-mono` and `eis-num` do it. Uppercase comes from the label and button styles only: write the text in sentence case and let the CSS change it.

Do not invent sizes. The font size scale is 10, 12, 14, 18, 24, 36, 48 and 56px (`--font-size-100` to `--font-size-800`). The heading of a disclosure and the title of a panel section use the label style at 12px.

### Note on Font Substitutes
Geist and Geist Mono are open fonts (SIL Open Font License) on Google Fonts. No licensed font is necessary. If they do not load, the stacks continue with **Helvetica Neue** then **Arial** for sans, and **SF Mono** then **Menlo** for mono. Inter at weight 300 and 400 is an acceptable sans substitute. JetBrains Mono is an acceptable mono substitute. Keep the thin display weight and the 0.88px tracking on labels.

## Layout

### Spacing System
Seven steps, each double the step before. Each step has a job. Select a step by its job, not by eye.

| Token | Value | Job |
|---|---|---|
| `{spacing.xs}` | 8px | Inside a component: icon to label, gap between chips, label to field |
| `{spacing.sm}` | 16px | Between siblings: panel padding, table cell padding, list rows, gap between panels in a grid |
| `{spacing.md}` | 32px | Between blocks: page padding on desktop, gap between page regions |
| `{spacing.lg}` | 64px | Between sections on documentation and marketing pages |
| `{spacing.xl}` | 128px | Large layout: space around a hero or a page opening |
| `{spacing.xxl}` | 256px | Large layout: offsets on wide marketing pages |
| `{spacing.xxxl}` | 512px | Large layout: the largest offset on wide marketing pages |

- A half step of 4px (`calc(var(--spacing-xs) / 2)`) is for dense data only: cell grids, tabs padding, list item gaps. It is not a token.
- Use `{spacing.xl}` to `{spacing.xxxl}` only in page layout on wide screens, never inside a component. Below 1024px, decrease them to `{spacing.lg}` or less.

### Grid & Container
- **App scope:** `<body>` is a two-column grid: a 248px sidebar (64px when collapsed) and the main region. Main content is 1200px wide at most, in the centre of the free space, with `{spacing.md}` padding and a `{spacing.md}` gap between regions. Panel grids use a `{spacing.sm}` gap. A side column is 360px wide.
- **Web scope:** A landing page is one sheet, 1440px wide at most, 32px from the window edge. Inside it, a 12-column grid with a `{spacing.sm}` column gap and fluid side padding of `clamp(16px, 4vw, 64px)`. A section title uses the left five columns. The content uses the right six columns. A documentation page is 1280px wide at most.
- **Fixed widths:** Five steps for a field or a block: 128, 192, 256, 360 and 480px (`--width-100` to `--width-500`, classes `eis-width-100` to `eis-width-500`). Select the smallest step that fits the longest value.
- **Auto grids** MUST use `minmax(min(<px>, 100%), 1fr)` so that they do not overflow a narrow container. Grid and flex children that hold text need `min-width: 0` or a `minmax(0, 1fr)` column.
- **Data** is a matrix of equal cells or thin bars. No pie charts, no 3D, no gradients.

### Whitespace Philosophy
Space is functional, not decorative. The scale doubles, so each level of the structure has a clear distance: 8px inside a component, 16px between siblings, 32px between blocks, 64px between sections. A dashboard is dense and uses the first three steps. A landing page is open and uses the large steps around the hero. Lines, not space alone, split the parts of a panel.

## Elevation & Depth

The system is flat. It has no shadow tiers. A surface differs from the surface below it by its colour and by a 1px hairline.

| Level | Treatment | Use |
|---|---|---|
| Canvas | `{colors.canvas}`, no border | The page |
| Panel | `{colors.surface-panel}` with a 1px `{colors.hairline}` border, no shadow | Panels, sidebar, tables, inputs, the web sheet |
| Head strip | `{colors.surface-head}` with a hairline below | Head of a panel and of a modal |
| Inverse | `{colors.surface-inverse}`, no shadow | Current navigation item, table head, code block |
| Modal | `{colors.surface-panel}`, hairline border, on a backdrop of `{colors.surface-inverse}` at 24% with a 4px blur | The modal only |

- **One shadow only:** a button under the pointer has a glow in its own colour (a 3px ring at 28% and a `0 4px 15px` blur at 64%). No element has a shadow at rest. The ghost button has no glow.
- **Focus:** a 2px `{colors.ink}` outline with a 2px offset. On a field the offset is 0.
- **Disabled:** opacity 0.4.
- Do not stack a panel inside a panel to get a third level. Use a line.

### Decorative Depth
- **Line art:** the web hero can end with a band of short horizontal lines in `{colors.accent}`, drawn by `src/web/js/lines.js`. It is the declared accent block of the page. Use it once.
- **Hatch:** thin diagonal lines in `{colors.hairline}` on `{colors.surface-panel}` mark what does not count: a personal block in an agenda, a cancelled item (`eis-chip--hatch`).

## Shapes

The shape language is small radii and thin lines. Controls and panels have a 7px corner. Only chips, switches, avatars and dots are fully round. Nothing is sharp and nothing is a soft blob.

| Token | Value | Use |
|---|---|---|
| `{rounded.sm}` | 7px | Buttons, inputs, selects, tabs, navigation items, panels |
| `{rounded.md}` | 10px | The web sheet, web cards, the web code block |
| `{rounded.lg}` | 15px | The modal. A card that stands alone |
| `{rounded.xl}` | 20px | The largest surfaces: sheets, hero blocks |
| `{rounded.full}` | 999px | Chips, the switch, avatars, radios, dots |

- An element inside a rounded box with padding uses the box radius minus the padding, so that the curves stay parallel. A tab option inside the tabs box has a 3px corner.
- The line weight is 1px everywhere (`--border-width-100`).
- Icons are Lucide, 16px, with a 2px stroke, in the text colour. Write `<i data-lucide="name" class="eis-icon"></i>`. Do not type a character as an icon.

## Motion & Micro-interaction

Motion is almost absent. A control changes colour in a tenth of a second. Only the modal enters with a short fade. Nothing loops and nothing moves for decoration.

- **What moves:** the background, border and glow of a button, the colour of a link, the knob of a switch and the arrow of a toggle change with `{motion.state-change}` (120ms, linear). The modal and its backdrop fade in and the modal rises 8px with `{motion.surface-enter}` (160ms, ease). The app drawer slides in from the left.
- **What does not move:** panels, tables, cards, page sections and numbers. There is no scroll animation and no loading animation.
- **Restraint:** all motion stops with `prefers-reduced-motion: reduce`.

## Voice & Content Strategy

- **Tone of voice:** Exact, calm and technical, like the label on an instrument. Short sentences, active voice. No exclamation marks, no marketing words, no filler.
- **Language:** Interface text is in English.
- **Capitalization:** Sentence case for all text in the HTML: headings, buttons, labels, navigation. The label and button styles make the text uppercase in the CSS. Do not type uppercase text.
- **Button and action labels:** A verb or a verb and a noun that name the result: "Save", "Cancel", "New task", "Get started". In a group of buttons, the secondary or ghost button comes first and the primary button comes last, at the right.
- **States:** A state is a chip, in one or two words: "Accepted", "Conflict", "Urgent", "At risk", "New". An action is a button. Do not make a chip that acts. A chip can be a link to a page or open a modal.
- **Empty and error states:** An empty value is an em dash (`—`). An error message goes below its field in `{colors.accent-ink}` and says what to correct. The result of one button shows next to that button: "Saved".
- **Numbers, dates and units:** Counts and list positions have a leading zero and two digits: `01`, `06`. Section indexes on a landing page are `/01`, `/02`. Times use the 24-hour clock: `10:30–11:30`. Short dates are day and month with a point: `23.10`. Every date and time is a `<time datetime="…">` element. A number and its unit have no space in mono data: `8px`, `48k`.
- **Example content:** Fictional only: invented first names and invented codes such as `PLT-204`. Never real people, clients or data.

## Components

Each component below is a class of the system. Use the class with native HTML. Do not restyle it in page CSS. A variant changes colour only. A size (`--sm`, `--lg`) changes size only. A modifier can stand alone: `class="eis-chip--outline"` is the same as `class="eis-chip eis-chip--outline"`, and both are correct. The modifier takes the style of its block and adds its change. A part (`eis-chip__remove`) never takes the style of its block. To select a block in project CSS, write `:is(.eis-x, [class^="eis-x--"], [class*=" eis-x--"])`: `.eis-x` does not find a modifier that stands alone. Separate classes with spaces. The HTML to copy is in `@docs/manual/elements.md` (shared elements) and `@docs/manual/layout.md` (web and app components).

### Buttons

**`button`** — The default button, class `eis-button`. A rectangle with an uppercase mono label. Background `{colors.surface-raised}`, text `{colors.ink}`, 1px `{colors.hairline}` border, type `{typography.button}`, minimum height 40px, padding 0 × 16px, rounded `{rounded.sm}`, 8px gap between icon and label. Under the pointer: background `{colors.canvas}`, border `{colors.ink-muted}` and a glow. Disabled: opacity 0.4.

**`button-primary`** — `eis-button--primary`. The main action of a view, or of a panel that saves on its own. Background `{colors.primary}`, text `{colors.on-primary}`. One per view or one per panel.

**`button-black`** — `eis-button--black`. The inverse surface as a button: a pressed choice, a dark button that is not the main action. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`.

**`button-accent`** — `eis-button--accent`. Only when the action is the accent: record, go live, publish. In the app scope it is the main action of the page head, for example "New task", with its icon. Background `{colors.accent}`, text `{colors.on-accent}`. One per page.

**`button-success`** — `eis-button--success`. Save, when the page asks for a positive action in green. Background `{colors.success}`, text `{colors.on-success}`.

**`button-danger`** — `eis-button--danger`. For Remove and Delete only. No fill, with a `{colors.danger-ink}` line and text.

**`button-danger-hover`** — Under the pointer the danger button fills with `{colors.danger}` and the text becomes `{colors.on-danger}`.

**`button-ghost`** — `eis-button--ghost`. A quiet action, for example Cancel. No fill, no border, text `{colors.ink}`. Under the pointer: background `{colors.canvas}`, no glow.

**`button-sm`** — `eis-button--sm`. Minimum height 32px, padding 0 × 12px, font size 10px. It combines with each colour variant.

**`button-lg`** — `eis-button--lg`. Minimum height 48px, padding 0 × 32px, font size 14px.

**`button-icon`** — `eis-button--icon`. A square button that holds one icon. 40 × 40px, no padding. 32px with the small size, 48px with the large size. It needs an `aria-label` and a `title`.

### Chips

**`chip`** — `eis-chip`. A pill that describes a state, a category or a code. It never acts. A `<span>` chip has the default cursor and no hover. Background `{colors.canvas}`, text `{colors.ink-muted}`, type `{typography.mono}` in sentence case, minimum height 24px, padding 0 × 10px, rounded `{rounded.full}`. Small size: 16px high, 10px type. Large size: 32px high, 14px type. `eis-chip--dot` puts a 6px dot before the text.

**`chip-clickable`** — `eis-chip` on an `<a>` that goes to a page (a tag page, a filtered list) or on a `<button>` that opens a modal or a menu. It still describes: save, delete and send are buttons. No modifier: the element makes it clickable. Pointer cursor, no underline. Every colour variant works. Inside `eis-web-inverse` it takes the dark roles.

**`chip-clickable-hover`** — Under the pointer the line and the text become `{colors.ink}`. The neutral chips fill with `{colors.surface-hover}`. The solid, accent and success chips take a lighter fill. Category, pastel and hatch chips keep their fill. Pressed: the ink line doubles. Focus: the 2px ink outline.

**`chip-outline`** — `eis-chip--outline`. No fill, with a 1px `{colors.hairline}` border.

**`chip-solid`** — `eis-chip--solid`. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`.

**`chip-accent`** — `eis-chip--accent`. The exception: overdue, conflict, urgent. Background `{colors.accent}`, text `{colors.on-accent}`. It is the only chip that marks a state with colour.

**`chip-success`** — `eis-chip--success`. A positive state: done, sent, saved. Background `{colors.success}`, text `{colors.on-success}`.

**`chip-category`** — `eis-chip--pink`, `--terracotta`, `--yellow`, `--green`, `--aqua`, `--blue`, `--lilac`. A category hue as the fill, with `{colors.ink}` text. It tells groups apart and is never a state. Add `eis-chip--pastel` for the light tone.

### Inputs & Forms

**`input`** — `eis-input` on a native `<input>`. Background `{colors.surface-panel}`, 1px `{colors.ink-muted}` border, type `{typography.body}`, minimum height 40px, padding 0 × 16px, rounded `{rounded.sm}`. Placeholder in `{colors.ink-muted}`. Under the pointer and on focus the border is `{colors.ink}`. Focus adds a 2px ink outline. Invalid (`aria-invalid="true"`): the border is `{colors.accent-ink}`.

**`textarea`** — `eis-textarea`. Same as the input, with padding 8 × 16px, a minimum height of 96px and vertical resize.

**`select`** — `eis-select` on a native `<select>`. Same box as the input, with a 16px chevron on the right. The multi-select (`eis-multiselect`) has the same box and shows each selected value as a chip with a remove button.

**`field-label`** — The `<label>` or `<legend>` of an `eis-field`, in `{typography.label}` and `{colors.ink}`, 8px above the control. Every control has a label.

**`field-hint`** — `eis-field__hint`. A hint below the control, in `{typography.mono}` and `{colors.ink-muted}`.

**`field-error`** — `eis-field__error`. An error below the control, in `{typography.mono}` and `{colors.accent-ink}`.

**`checkbox`** — `eis-checkbox` on a native checkbox. 16 × 16px, rounded 3px, 1px `{colors.ink-muted}` border on `{colors.surface-panel}`. Put it in a label with the class `eis-choice`.

**`checkbox-checked`** — Filled with `{colors.ink}`, with a check in `{colors.ink-inverse}`. The mixed state shows a minus.

**`radio`** — `eis-radio` on a native radio. A 16px circle with the colours of the checkbox.

**`radio-checked`** — Filled with `{colors.ink}`, with a 6px dot in `{colors.ink-inverse}`.

**`switch`** — `eis-switch` on a native checkbox. 32 × 18px, rounded `{rounded.full}`, with a 12px knob in `{colors.ink-muted}`.

**`switch-checked`** — Background `{colors.ink}`. The knob moves right and becomes `{colors.ink-inverse}`.

### Tabs

**`tabs`** — `eis-tabs` on a `<fieldset>` of radios. It switches the view of the page. A box on `{colors.surface-panel}` with a 1px `{colors.hairline}` border, rounded `{rounded.sm}`, padding 4px. It is 40px high, the same as buttons and fields, so that they line up in one toolbar. Options wrap to more rows. They do not scroll.

**`tabs-option`** — One option. Type `{typography.button}` in `{colors.ink-muted}`, padding 0 × 16px, 30px high, rounded 3px. Under the pointer: background `{colors.canvas}`, text `{colors.ink}`.

**`tabs-option-checked`** — The checked option. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`, the same as the current navigation item.

### Tables

**`table-head`** — Head cells of a native `<table class="eis-table">`. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`, type `{typography.label}`, padding 12 × 16px.

**`table-cell`** — Body cells. Padding 16px, a 1px `{colors.hairline}` line above each row, type `{typography.body}`. No zebra stripes and no vertical lines. A number cell (`eis-num`) is right-aligned in mono with tabular figures. Below 760px a table reflows to cards or scrolls inside a wrapper.

**`table-row-selected`** — A row with `aria-selected="true"`. Background `{colors.surface-selected}`. Every text role passes on it.

### Panels & Containers

**`panel`** — `eis-panel`. The only container. Background `{colors.surface-panel}`, 1px `{colors.hairline}` border, rounded `{rounded.sm}`, no shadow. It holds only its parts: a head, a body, an optional footer, or a full-width part such as a table, a list, a disclosure or metrics. No wrapper between the panel and its parts. A panel does not go inside a panel.

**`panel-head`** — `eis-panel__head`. The head strip. Background `{colors.surface-head}`, padding 16px, a hairline below. The title (`eis-panel__title`) is `{typography.label}` in `{colors.ink}` on the left. Mono metadata goes on the right, in ink.

**`panel-body`** — `eis-panel__body`. Padding 16px, with a 16px gap between its children. A body with two or more titled parts puts each part in an `eis-panel__section`, with a hairline between sections.

**`panel-footer`** — `eis-panel__footer`. Padding 16px, 8px gap. It holds the actions of the panel. The Save of a settings panel goes here.

**`disclosure-summary`** — The `<summary>` of a native `<details class="eis-disclosure">`. Padding 16px, a heading in the label style at 12px, and a 16px plus mark on the right that the CSS draws. Stacked disclosures have one hairline between them. It is the only element that opens and closes a group.

**`disclosure-summary-hover`** — A closed summary under the pointer. Background `{colors.surface-hover}`. Mono text in it takes `{colors.ink}`.

**`disclosure-summary-open`** — The open state. Background `{colors.canvas}`, a hairline below, and a minus mark.

**`modal`** — `eis-modal` on a native `<dialog>`. Width `min(480px, 100% - 32px)`, or 720px with `eis-modal--lg`. Background `{colors.surface-panel}`, 1px hairline, rounded `{rounded.lg}`, no shadow. The body has 16px padding and scrolls when it is tall. An optional footer has its actions on the right, above a hairline. Esc, the close button, Cancel and a click on the backdrop close it.

**`modal-head`** — `eis-modal__head`. Background `{colors.surface-head}`, the title in `{typography.label}` and a 32px square close button.

**`metrics-cell`** — One cell of `eis-metrics`, a `<dl>` of numbers. Padding 16px, minimum height 128px, a hairline between cells. The label is `{typography.label}`, the value is `{typography.metric}`, the context is `{typography.mono}` in `{colors.ink-muted}`. An accent cell has an 8px `{colors.accent}` dot before its label. Prefer two to four cells.

**`list-row`** — One row of `eis-list`. Padding 16px, 16px gap, a hairline above. An optional avatar first, main text that grows, then trailing items.

**`avatar`** — `eis-avatar`. A 28px circle with a 1px `{colors.hairline}` border and initials in `{typography.label}`, `{colors.ink-muted}`.

### Navigation

**`breadcrumb`** — `eis-breadcrumb` on a `<nav>` with an `<ol>`, in `{typography.label}`, with a `/` between items.

**`breadcrumb-current`** — The item with `aria-current="page"` is `{colors.accent-ink}`.

**`link`** — Every `<a>` is underlined with a 1px line and keeps the text colour. `eis-link` makes the underline `{colors.hairline}` for running text.

**`link-hover`** — Under the pointer a link becomes `{colors.accent-ink}`.

**`icon`** — `eis-icon`. A 16px Lucide icon with a 2px stroke, in the text colour.

### App Scope

**`app-sidebar`** — `eis-app-sidebar` on an `<aside>`. A 248px column on `{colors.surface-panel}` with a hairline on the right, as tall as the window. Padding 32px 16px 0, 32px gap between sections. Section labels are `{typography.label}` in `{colors.neutral.500}`. It collapses to 64px. Below 1024px it is a drawer.

**`app-nav-item`** — A link in `eis-app-nav`. Minimum height 32px, padding 0 × 8px, rounded `{rounded.sm}`, text `{colors.ink}`. A count on the right is mono 12px at 70% opacity.

**`app-nav-item-hover`** — Under the pointer the background is `{colors.canvas}`.

**`app-nav-item-current`** — The link with `aria-current="page"`. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`.

**`app-nav-count-accent`** — `eis-app-nav__count--accent`. A count that marks a problem. Background `{colors.accent}`, text `{colors.on-accent}`, padding 2 × 8px, rounded 2px. It is a small state mark and does not use the accent budget.

**`app-topbar`** — `eis-app-topbar`, below 1024px only. A bar fixed at the top on `{colors.surface-panel}` with a hairline below. A ghost icon button (menu) on the left opens the sidebar as a drawer. The page name is on the right in mono 14px, weight 600.

**`app-main`** — `eis-app-main` on `<main>`. Padding `{spacing.md}`, a `{spacing.md}` gap between regions, content 1200px wide at most. Below 1024px the padding is `{spacing.sm}`.

**`app-page-head`** — `eis-app-page-head`. The standard top of every app page. An optional meta row (context on the left, detail on the right), then the `<h1>` in `{typography.display}`, then an optional toolbar on the right of the title.

**`app-cells`** — `eis-app-cells`. A matrix of equal square cells for ordinal data, 14 columns with a 4px gap. Each cell is rounded 2px and takes a step of the neutral ramp, from `{colors.neutral.200}` to `{colors.neutral.900}`. `{colors.accent}` marks the exception.

### Web Scope

**`web-sheet`** — `eis-web-sheet`. The landing sheet. Background `{colors.surface-panel}`, 1px hairline, rounded `{rounded.md}`, 1440px wide at most, 32px from the window edge.

**`web-hero`** — `eis-web-hero`. Top padding 64px. An index in `{colors.neutral.400}`, then the `<h1>` in `{typography.web-hero}` with a hairline below, a row of facts in mono, a lead in `{typography.heading}`, a sub-paragraph (16px, `{colors.ink-muted}`) and the actions.

**`web-hero-plain`** — `eis-web-hero--plain`. A hero with no line art, for a blog home or a list page. Bottom padding 64px. The title is smaller and tighter than the base hero: `clamp(48px, 7vw, 134px)`, letter spacing three times the tight step. The title of any hero can be a link (`h1 a`): ink, no underline, `{colors.accent-ink}` under the pointer.

**`web-hero-article`** — `eis-web-hero--article`. The head of an article or a content page. A top row (`__top`: chips in `__tags` on the left, a back link `__back` on the right), the `<h1>` at `clamp(36px, 6.4vw, 88px)` (`--web-font-size-title`), the `__lead`, then `__meta` (a `<dl>`) under a hairline. No index, no line art. Put it in `eis-web-inverse` for a dark head.

**`web-inverse`** — `eis-web-inverse`. A dark section of a web page: the head of an article, a dark band. It swaps the shared colour roles to neutral primitives (surface `{colors.neutral.900}`, text `{colors.neutral.0}`, muted text `{colors.neutral.400}`, hairline `{colors.neutral.700}`, hover surface `{colors.neutral.800}`). Every element inside works with no dark variant. It is a local section, not a dark mode. Put a header and a hero that touch in one `eis-web-inverse`.

**`web-prose`** — `eis-web-prose`. The running text of an article: the HTML of a CMS (`h2`, `h3`, `p`, lists, code, blockquote, figure, `hr`). 18px text (`--font-size-400`) with the relaxed line height (1.6), at most 640px wide (`--web-size-measure`). Each `h2` has its number above it in label type. Strong text is weight 500.

**`web-post`** — `eis-web-post`. One entry of a list of posts. Parts: `__index`, `__date`, `__title` (a link, `{typography.heading}`), `__excerpt` in `{colors.ink-muted}`, `__meta` with `__tags` and chips.

**`web-post-list`** — `eis-web-post-list` on a `<ol>` or `<ul>`. Rows of posts split by a hairline, on the 12-column grid, padding 32px above and below each row. The title link stretches over the row, so the whole row is one link. Under the pointer the title becomes `{colors.accent-ink}`.

**`web-post-list-compact`** — `eis-web-post-list--compact`. Smaller rows for related posts, padding 16px. The last row has no rule.

**`web-post-list-compact-hover`** — A compact row under the pointer or with focus. Background `{colors.surface-hover}`, rounded `{rounded.sm}`. Muted text in it takes `{colors.ink}`.

**`web-listhead`** — `eis-web-listhead`. The head of a list: a label on the left, a count or a link on the right. Padding 16px below.

**`web-section`** — `eis-web-section`. Padding 64px above and below, a hairline above. A label such as `/01 · What it is` and the `<h2>` in `{typography.display}` use the left five columns. An optional paragraph and the body use the right six columns.

**`web-card`** — `eis-web-card`. A card with a figure. 1px hairline, rounded `{rounded.md}`, no shadow. The body has 16px padding, a title in `{typography.lead}` and text in `{colors.ink-muted}`.

**`web-card-figure`** — The figure of a card. Ratio 4:3 on `{colors.canvas}` with a hairline below and 16px padding. `eis-web-card__figure` puts one short code at the bottom left in large mono type.

**`web-card-figure-accent`** — `eis-web-card__figure--accent`. The figure filled with `{colors.accent}`, with `{colors.on-accent}` content. Use it on one card only.

**`web-code`** — `eis-web-code`. A code block. Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`, type `{typography.mono}`, padding 32px, rounded `{rounded.md}`. It scrolls inside itself.

**`web-cta`** — `eis-web-cta`. The closing call to action. Padding 64px above and below, a hairline above, the title in `{typography.web-cta}` on the left and the actions on the right.

**`web-docnav-item-current`** — The current link of the documentation top bar (`eis-web-docnav`). Background `{colors.surface-inverse}`, text `{colors.ink-inverse}`, padding 8 × 16px, rounded `{rounded.sm}`.

**`web-footer`** — `eis-web-footer`. Padding 32px above and below, a hairline above, on the 12-column grid.

## Do's and Don'ts

### Do
- Do link one stylesheet of the system and use its classes. A button is `eis-button`, a state is `eis-chip`, a container is `eis-panel`.
- Do use a CSS variable for every colour, space, radius and text style in your own CSS.
- Do use a role for a background, a text, a line and the accent.
- Do use the accent once per piece, on 5% of the area or less. Small state marks (a count badge, an overdue dot) do not count.
- Do put `{colors.on-accent}`, `{colors.on-success}` and `{colors.on-danger}` text on the coloured fills.
- Do use semantic HTML and native controls: `table`, `button`, `a`, `input`, `select`, `details`, `fieldset`.
- Do make numbers mono and tabular. Do write text in sentence case.
- Do make every piece work from 360px to wide screens. Look at it at 375px, 768px and 1440px.
- Do measure the contrast of a new pair: 4.5:1 for text, 3:1 for large text and UI graphics.
- Do check the piece against `@docs/manual/checklist.md` before you finish.

### Don't
- Don't write a hex, a px font size, a px spacing or a radius in page CSS.
- Don't restyle a component of the system. If it needs a change, change it in the system.
- Don't add a shadow, a gradient, a glow or a background grid.
- Don't put a panel inside a panel. Don't use a third surface colour.
- Don't use the accent as text on a light surface. Don't put white text on the accent.
- Don't use a second accent, and don't use a category hue for a state or for data.
- Don't use bold (700). Don't type uppercase text.
- Don't make a control or a table from `div` or `span`.
- Don't mix the scopes: no `eis-web-*` class in an app piece and no `eis-app-*` class in a web piece.
- Don't use a framework or a library (React, Tailwind, Bootstrap, icon fonts). Lucide draws the icons.
- Don't use a pie chart, a 3D chart or real data in an example.

## Responsive Behavior

Every piece MUST work from 360px to wide screens with no horizontal scroll, no clipped text and no overlap. The layout is fluid first (`grid`, `flex`, `minmax`, `clamp()`). A breakpoint exists only where the composition breaks.

### Breakpoints

| Name | Width | Key Changes |
|---|---|---|
| Wide | > 1280px | Full layout. App main content stops at 1200px. Web sheet stops at 1440px |
| Desktop | ≤ 1280px | The app side column (360px) goes below the main column |
| Tablet | ≤ 1024px | The app sidebar becomes a drawer, opened from the top bar. Page padding goes from 32px to 16px. Large spacing steps decrease to 64px or less |
| Narrow tablet | ≤ 960px | Documentation intro and sections go to one column |
| Mobile | ≤ 760px | Tables reflow to cards. Metrics with two or four cells go in two columns. The metric value is 36px. The web sheet is 24px from the window edge |
| Small mobile | ≤ 640px | Forms go to one column. Metrics with other cell counts stack |
| Minimum | ≤ 420px | Toolbar buttons stretch to the full width. The system supports 360px as the smallest width |

### Touch Targets
- `{components.button}` has a minimum height of 40px. The small size is 32px and the large size is 48px.
- `{components.button-icon}` is 40 × 40px.
- `{components.input}` and `{components.select}` have a minimum height of 40px.
- `{components.tabs}` is 40px high. Each option is 30px high inside it.
- `{components.app-nav-item}` has a minimum height of 32px. A list row in the app scope has a minimum height of 44px.
- `{components.checkbox}` and `{components.radio}` are 16 × 16px. Put them in a label (`eis-choice`) so that the text is part of the target.
- `{components.chip}` is 24px high. A `<span>` chip is not interactive. `{components.chip-clickable}` is a link or a button that opens a modal, never an action.

### Collapsing Strategy
- The app sidebar leaves the page below 1024px. A fixed top bar takes its place and opens the sidebar as a drawer over the dimmed page.
- The app side column goes below the main column at 1280px.
- Grids decrease their column count. Cards do not scale down.
- Tables reflow to cards with CSS or scroll inside a wrapper. The page does not scroll sideways.
- A horizontal navigation that does not fit scrolls inside itself. Tabs wrap to more rows.
- A row of fields wraps: a field goes to the next line only when it no longer fits.
- Display titles use `clamp()` and decrease with the viewport: the hero from 134px to 48px, the page title from 56px to 36px.

## Known Gaps

- Dark mode does not exist. Only the light mode is defined. Pieces use roles for surfaces, ink, lines and the accent so that a mode can redefine the roles later. The web scope has one local dark section (`{components.web-inverse}`): it redefines the roles inside one block only and is not a dark mode.
- Popover and menu, tooltip, toast and pagination are not in the system. The search overlay, the full-screen menu, the article cover and the table of contents of a blog are not in the system either. Use the native element and style it with tokens only.
- Slides and email scopes are planned and not built.
- The motion tokens of this file have no CSS variable. The CSS writes the durations (0.12s, 0.16s) directly.
- The half step (4px), the chip padding (10px), the small radii (2px and 3px) and component dimensions (40px controls, 24px chips, 16px checkbox) are raw values in the CSS, not tokens.
- The system has more tokens than this file lists: the font primitives (`--font-*`), the widths (`--width-*`), the line weight (`--border-width-100`), the palette behind the semantic colours (`--color-orange-*`, `--color-green-*`, `--color-red-*`) and the scope sizes (`--web-size-*`, `--app-size-*`). `@docs/manual/tokens-usage.md` lists them.
- The pastel category tones are computed with `color-mix()` and have no token.
- The scope components with a narrow use (agenda, task table, messages, filters, pricing plans, FAQ, proof band, numbered list, steps) are not in this file. See `@docs/manual/layout.md`.
- This file is a summary of the visual language for coding agents. The manual in `docs/manual/` has the full rules and wins when the two differ. `scripts/check-design.py` keeps the token names and values of this file equal to the tokens of the system.
