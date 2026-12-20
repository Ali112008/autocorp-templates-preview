# GREENROOT — image credits

The design's own photographs, supplied from the Figma file, are in `img/`. Filenames are the
contract: replacing a file replaces the photo everywhere, with no HTML change.

| File | Slot in the frame | Origin |
|------|-------------------|--------|
| `img/harvest-basket.jpg` | Home hero arch | Figma file, `greenroot-vegetable-basket-garden` |
| `img/harvest-box.jpg` | The Harvest Box card | Figma file, `greenroot-produce-crate-radish-carrot-lettuce` |
| `img/rainbow-carrots.jpg` | Rainbow Carrots card | Figma file, `greenroot-rainbow-carrots-linen` |
| `img/garden-greens.jpg` | Garden Greens card | Figma file, `greenroot-salad-bowl-linen` |

`greenroot-hero-woman-greens-field` is the About & Contact hero and is not used on Home.

Crops and focal offsets (fractions of the source, so a replacement file crops predictably):
| Slot | Size | Ratio | Focal X | Focal Y |
|---|---|---|---|---|
| Hero arch | 572x580 | 0.986 | 0.50 | 0.50 |
| Harvest Box card arch | 410x240 | 1.708 | 0.50 | 0.45 |
| Rainbow Carrots card arch | 410x240 | 1.708 | 0.50 | 0.45 |
| Garden Greens card arch | 410x240 | 1.708 | 0.50 | 0.50 |

## Fallback set (`img/stock/`)
Licensed stock kept as stand-ins, same filenames, Pexels License (free to use, attribution not
required, https://www.pexels.com/license/):
`harvest-basket` https://www.pexels.com/photo/40728713/ ·
`harvest-box` https://www.pexels.com/photo/27549887/ ·
`rainbow-carrots` https://www.pexels.com/photo/17446132/ ·
`garden-greens` https://www.pexels.com/photo/6109104/

All files are JPEG q95, saved from the PNGs the design served. Format only, nothing else changed.

The hero arch is 572 wide and 580 tall with a half-ellipse cap (border-radius 50%/50%), measured off
the frame at 1440: the arch runs x 792 to 1363 and y 116 to 696, and the cap's curve descends the
full top half. The photo covers 572 wide by 600 tall and is centred, so 10 px comes off the top and
10 px off the bottom.
