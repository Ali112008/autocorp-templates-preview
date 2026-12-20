# GREENROOT — Home (template spec)

Source: Figma `AutoCorp` → page **Ramy Prt — Independent Websites (Templates)** → frame
**02 — GREENROOT / Home**.

The template is an exact clone of that frame: English copy word for word, `lang="en" dir="ltr"`,
the design's own wordmark, its real typefaces self-hosted, and its own photographs in every arch.
No Arabic anywhere.

Frame: **1440 × 1527**. Build: **1440 × 1480**. Every band matches the frame's own heights; the
difference is the motion-annotation line above the footer, which is file chrome and not built.

Palette: `#FAF6EB` page cream · `#DFE9D7` sage ticker · `#E6EDDC` closing strip ·
`#173D30` dark green (notice bar, buttons, footer) · `#292821` text · `#506B5F` muted.

## Sections

| # | Section | Frame | Build | Fill |
|---|---|---|---|---|
| 1 | Announcement bar | 32 | 32 | `#173D30` |
| 2 | Nav | 83 | 83 | cream, 1 px `#E4DFD0` rule |
| 3 | Hero | 634 | 634 | cream, 541 px arch image |
| 4 | Ticker | 63 | 63 | `#DFE9D7` |
| 5 | Farm stand | 446 | 446 | cream, 3 cards, 40 gap |
| 6 | Closing strip | 109 | 109 | `#E6EDDC` |
| 7 | Footer | 112 | 112 | `#173D30` |

The motion-annotation line above the footer in the file is design chrome and is excluded, which
accounts for the 3 px difference in total height.

## 1. Announcement bar (1440 × 32)
`DISTRICT DELIVERY THURSDAY-SATURDAY · HUDSON VALLEY, NY` — Manrope SemiBold **10 / 154% /
+14%**, uppercase, `#FFFCF5`, centred.

## 2. Nav (1440 × 83)
Cream, 64 side padding, 1 px `#E4DFD0` bottom rule.
- Wordmark `Greenroot`: **Fraunces Regular 39 / 104% / -3%**, `#173D30`.
- Links `Home` (active, SemiBold, underlined) `Farm shop` `Our farm`: Manrope 15 / 154%;
  active `#173D30`, inactive `#567260`.
- Buttons: `Use App` outlined pill, `Shop harvests →` solid dark-green pill, 46 tall, radius 999.
  **Manrope SemiBold 14 / 154% / 0%**, fill by surface: `#FFFCF5` on green, `#173D30` on cream.

## 3. Hero (1440 × 633)
Grid `1fr / 541`, gap 56, padding 10 / 64 / 32.
- Eyebrow `HUDSON VALLEY / WEEK 24`: Manrope SemiBold 12 / 154% / +12%, `#465C42`.
- Headline `Good things` **Fraunces Regular 96 / 104% / -3%**, `#173D30`;
  second line `grow here.` **Fraunces Italic 102 / 104% / -3%**, `#173D30`.
  The italic is deliberately larger than the roman: Fraunces Italic is a different optical size
  and the design compensates. Do not equalise them.
- Body: Manrope Regular **21 / 154% / 0%**, `#567260`, max-width 470.
- CTA row: `Shop the harvest →` solid pill; `Meet our growers` underlined text link.
- Arch image 541 × 568, `border-radius: 50% 50% 0 0 / 34% 34% 0 0`, with the caption
  `FIG. 01 — EARLY SUMMER AT GREENROOT` underneath (Manrope SemiBold 12, `#465C42`).

## 4. Ticker (1440 × 63)
`#DFE9D7`, three dot-prefixed items centred, Manrope SemiBold 14 / 154%, `#173D30`.

## 5. Farm stand (1440 × 446)
Padding 31 / 64 / 29. Heading `From the farm stand` **Fraunces Regular 48 / 105%**, `#173D30`,
with `See what's in season →` outlined pill on the far side. Three cards, gap 40.
- Card: arch image 410 × 240 (same arch radius), no border.
- Name `The Harvest Box`: **Fraunces Regular 30 / 104% / -3%**, `#173D30`.
- Price `$36`: **Manrope SemiBold 15 / 154% / 0%**, `#173D30` — green, the same colour as the
  name, on the same baseline row.
- Note `A generous mix of 7–9 seasonal picks.`: **Manrope Regular 14 / 154% / 0%**, `#567260`.

## 6. Closing strip (1440 × 112)
`#E6EDDC`, padding 35 / 64. `The harvest, at hand.` at **Fraunces Regular 38 / 104% / -3%**,
`#173D30`; right caption Manrope 14, `#3D4A42`.

## 7. Footer (1440 × 112)
`#173D30`, padding 64. `Greenroot` **Fraunces Regular 37 / 104% / -3%**, `#FFFCF5`;
`FARMED WITH CARE / HUDSON VALLEY, NEW YORK` and `© GREENROOT FARM` Manrope SemiBold 12,
`#FFFCF5`.

## Type — read from the file's panels

Two families: **Fraunces** for display (Regular, with a true Italic of the same family) and
**Manrope** for everything else. Both self-hosted in `static/templates/fonts/`, named only through
the role variables in `static/templates/tokens.css`.

| Element | Family / weight | Size | Line height | Tracking | Fill |
|---|---|---|---|---|---|
| Header wordmark | Fraunces Regular | 39 | 104% | -3% | `#173D30` |
| Footer wordmark | Fraunces Regular | 37 | 104% | -3% | `#FFFCF5` |
| Notice bar | Manrope SemiBold | 10 | 154% | +14% | `#FFFCF5` |
| Eyebrow, caps label | Manrope SemiBold | 12 | 154% | +12% | `#465C42` |
| Headline, roman line | Fraunces Regular | 96 | 104% | -3% | `#173D30` |
| Headline, italic line | Fraunces Italic | 102 | 104% | -3% | `#173D30` |
| Body deck | Manrope Regular | 21 | 154% | 0% | `#567260` |
| Nav, active | Manrope SemiBold | 15 | 154% | 0% | `#173D30` |
| Nav, inactive | Manrope Regular | 15 | 154% | 0% | `#567260` |
| Principle bullets | Manrope SemiBold | 14 | 154% | 0% | `#173D30` |
| Button label | Manrope SemiBold | 14 | 154% | 0% | `#FFFCF5` on green / `#173D30` on cream |
| CTA band line | Fraunces Regular | 38 | 104% | -3% | `#173D30` |
| Card name | Fraunces Regular | 30 | 104% | -3% | `#173D30` |
| Card price | Manrope SemiBold | 15 | 154% | 0% | `#173D30` |
| Card note | Manrope Regular | 14 | 154% | 0% | `#567260` |
| Footer meta | Manrope SemiBold | 12 | 154% | 0% | `#FFFCF5` |

## Not yet read from the file
Nothing. Every value on this page is a panel reading.

## Card tokens are per template — do not share
GREENROOT's card price is Manrope SemiBold 15 in the same green as the name. SIZZLE's is Space Mono
Bold 14 in red. They are separate per template and must not be merged into one token.

## Values already read for the secondary pages (not built yet)
- About & Contact closing strip: `Bring the season home.` Fraunces Italic **39 / 104% / -3%**,
  `#173D30` — the same italic face as `grow here.` at a different size, so one italic face covers
  both. Beside it the outlined pill `Explore the farm shop →` (Manrope SemiBold 14, `#173D30` on
  cream).
- That strip's roman line uses the same Fraunces Regular 38 / 104% / -3% as Home's.

## Secondary page reference (About & Contact — recorded, not built)
- Same announcement bar, nav and footer as Home.
- Hero: eyebrow (`OUR FARM / EST 2016`), serif headline, two body paragraphs, arch image on the
  right at the same width as the Home hero, no CTA buttons.
- Contact block on sage: a serif line (`Come by the farm stand.`) then a three-column row, each
  column a thin rule above a caps label (`FIND US`, `STAND HOURS`, `SAY HELLO`) and two lines of
  detail.
- Closing strip: serif line with the second phrase in italic, outlined pill CTA on the far side.
- The design's own photograph for that hero is already in the repo:
  `img/greenroot-hero-woman-greens-field-d46ceca3.png` (see `CREDITS.md`).

## Casing
Caps lines carry their uppercase in the markup, not only in CSS: notice bar, eyebrow, figure
caption (`FIG. 01 • EARLY SUMMER AT GREENROOT`) and the footer meta
(`FARMED WITH CARE / HUDSON VALLEY, NEW YORK`, `© GREENROOT FARM`). The casing lives in the
layer text, so a `text-transform`-only build reads wrong next to the frame.

## Still different from the frame
1. Everything on Home is the design's own: photography (`CREDITS.md`), fonts, colours, copy and
   geometry. No substitutions remain.
