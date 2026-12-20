# SIZZLE — Home (template spec)

Source: Figma `AutoCorp` → page **Ramy Prt — Independent Websites (Templates)** → frame
**01 — SIZZLE / SIZZLE — Home** (node 20-21).

The template is an exact clone of that frame: English copy word for word, `lang="en" dir="ltr"`,
the design's own wordmark, its real typefaces self-hosted, and its own photographs in every slot.
No Arabic anywhere.

Frame: **1440 × 1573**, background `#FFF1D5`. Build: **1440 × 1536** — the frame minus its
37 px motion-annotation strip, which is file chrome and is not built.

## Sections

| # | Section | Frame | Build | Fill |
|---|---|---|---|---|
| 1 | Navigation | 86 (84 + 2 rule) | 86 | `#FFF1D5`, rule `#231A17` |
| 2 | The griddle hero | 636 | 636 | `#BD241C`, split 662 / 778 |
| 3 | Diner ticker | 69 | 69 | `#231A17` |
| 4 | On the menu | 414 | 415 | `#FFF9ED` |
| 5 | Next step — action strip | 132 | 132 | `#FFCB3A` |
| 6 | Next step — companion strip | 94 | 94 | `#BD241C` |
| 7 | Footer | 105 | 105 | `#231A17` |

Total: frame 1573, build 1536 (the 37 px annotation strip above the footer is excluded).

The 37 px "motion specification" strip above the footer in the file is a design annotation, not
page content, and is excluded. That accounts for the 2 px difference in total height.

## 1. Navigation (1440 × 86)
- Inner bar 1440 × 84, cream, padding-left 64, bottom rule 2 px `#231A17`.
- `SIZZLE®` wordmark: **Barlow Condensed ExtraBold 48 / 88% / -1.8%**, `#BD241C`.
- Links `Home` `Menu` `Visit us`: Space Mono Bold 15 / 145%, gap 34; `Home` is `#BD241C`,
  the rest `#231A17`.
- Order controls: `Use App` (cream, 2 px `#231A17` border, 4 px hard shadow) and
  `Order now ↗` (yellow, same border and shadow), both 48 tall, padding 18, mono 14.

## 2. Hero (1440 × 636)
- Copy column 662 wide, padding 63 left / 69 top, vertical gap 23.
  - Eyebrow `✦ BROOKLYN SMASH BURGERS`: Space Mono Bold **14 / 145% / 0%**, `#FFCB3A`.
  - Headline `HOT OFF / THE GRIDDLE.`: **Barlow Condensed ExtraBold 101 / 88% / -1.8%**,
    `#FFF1D5`, one layer, max-width 560 (breaks to two lines inside the column).
  - Body: Space Mono Regular **18 / 145% / 0%**, `#FFF1D5`, max-width 500.
  - CTA `Explore the menu ↗`: 48 tall, yellow, hard shadow, mono 14.
- Photo column 778 wide, full-bleed: the design's own file at `height: 107.5%`, anchored bottom,
  which puts the subject at 1.9% of the panel as in the frame. Rotated `100% GRIDDLE.` sticker
  bottom-right, 132 × 112, −4°.

## 3. Diner ticker (1440 × 69)
`#231A17`, Space Mono Bold 14 uppercase in `#FFCB3A`, three `✦` items, space-between, 64 side
padding.

## 4. On the menu (1440 × 415)
`#FFF9ED`, padding 37 / 64 / 28, heading row 48 tall, cards gap 18 (three cards, 425 each).
- Heading `THE HOUSE FAVORITES`: **Barlow Condensed ExtraBold 52 / 88% / -1.8%**, `#231A17`.
- Card: 2 px `#231A17` border, photo 219 tall, label bar 54 tall with a 2 px top rule.
  - Name `THE DOUBLE SMASH`: **Barlow Condensed ExtraBold 25 / 88% / -1.8%**, `#231A17`.
  - Price `$12`: **Space Mono Bold 14 / 145% / 0%**, `#BD241C`, on the same baseline row.
- Small mono line under the cards: 11 px, `#5B4C44`, 2 px top rule.

## 5. Next step (1440 × 226)
- Action strip 1440 × 132, yellow, padding 65: `BUILT TO BE MESSY.` at
  **Barlow Condensed ExtraBold 62 / 88% / -1.8%**, `#231A17`, CTA right.
- Companion strip 1440 × 94, red, padding 65: `TAKE SIZZLE WITH YOU.` at
  **Barlow Condensed ExtraBold 38**, `#FFF2D6`; caption Space Mono Regular 14, `#FFF2D6`.

## 6. Footer (1440 × 105)
`#231A17`, padding 64, space-between, Space Mono 13 in `#FFF1D5`:
`SIZZLE® / BROOKLYN` (Barlow Condensed ExtraBold 23), `OPEN DAILY / 11–10`, `© SIZZLE 2026`.

## Type — read from the file's panels

| Element | Family / weight | Size | Line height | Tracking | Fill |
|---|---|---|---|---|---|
| Wordmark | Barlow Condensed ExtraBold | 48 | 88% | -1.8% | `#BD241C` |
| Menu-page masthead | Barlow Condensed ExtraBold | 108 | 88% | -1.8% | `#231A17` |
| Hero headline | Barlow Condensed ExtraBold | 101 | 88% | -1.8% | `#FFF1D5` |
| Section band | Barlow Condensed ExtraBold | 62 | 88% | -1.8% | `#231A17` |
| Section heading | Barlow Condensed ExtraBold | 52 | 88% | -1.8% | `#231A17` |
| CTA band | Barlow Condensed ExtraBold | 38 | auto | 0% | `#FFF2D6` |
| Card name | Barlow Condensed ExtraBold | 25 | 88% | -1.8% | `#231A17` |
| Footer wordmark | Barlow Condensed ExtraBold | 23 | 88% | -1.8% | `#FFF1D5` |
| Hero body | Space Mono Regular | 18 | 145% | 0% | `#FFF1D5` |
| Body deck | Space Mono Regular | 17 | 145% | 0% | `#231A17` |
| Nav link | Space Mono Bold | 15 | 145% | 0% | `#231A17`, active `#BD241C` |
| Caps label, ticker, price | Space Mono Bold | 14 | 145% | 0% | per surface |
| Button label | Space Mono Bold | 14 | 145% | 0% | `#231A17` |
| CTA body, footer meta | Space Mono | 14 / 13 | 145% | 0% | `#FFF2D6` / `#FFF1D5` |

**Caps labels are per surface, not one token:** `BROOKLYN SMASH BURGERS` on the red hero is
amber `#FFCB3A`; the cream-surface label (`01 / FROM THE GRIDDLE`, which belongs to the Menu page
and is not on the Home frame) is the same type in `#BD241C`. Labels are literal uppercase in the
markup as well as `text-transform: uppercase`.

Both families are self-hosted in `static/templates/fonts/` and named only through the role
variables in `static/templates/tokens.css`.

Buttons carry no type of their own: the body face at 14. Space Mono Bold 14 / 145% / 0% in
`#231A17` on both the cream and the yellow button, and the arrow glyph is part of the label layer
rather than a separate icon layer.

## Not yet read from the file — built from the frame, flagged
1. The footer's copyright year: the capture cannot settle it (13 px type at 74% zoom). Built as
   `© SIZZLE 2025`. Everything else on this page is now a panel reading.

Caps lines are literal uppercase in the markup, footer included, because the casing lives in the
layer text rather than the panel. Check that line on every template built from here on.

## Still different from the frame
1. Wordmark sits ~10 px narrower than the frame's 132 px: the registered mark's optical size is
   baked into the design file.
2. Everything else on this page is the design's own: photography (`CREDITS.md`), fonts, colours,
   copy and geometry.
