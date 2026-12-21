# _build — how the template pages are generated

These scripts rewrite the static HTML in `templates/<slug>/` in place. The
generated pages are the deliverable; this folder only documents how to rebuild
them. Nothing here runs at page load.

## Run order (always this order)

```bash
cd /downloads/bundle          # repo root, same paths the scripts expect
cd _build

python3 make_index.py                 # CARTPULSE board index.html only
python3 cfg_atelier.py                # page builders, one per template:
python3 cfg_canvas.py                 #   atelier, canvas, cartpulse, greenroot,
python3 cfg_cartpulse.py              #   lumina, maison, pulse, roastline, vector
python3 cfg_greenroot.py
python3 cfg_lumina.py
python3 cfg_maison.py
python3 cfg_pulse.py
python3 cfg_roastline.py
python3 cfg_vector.py
python3 pages_sizzle.py               # sizzle pages

python3 latin_all.py                  # Arabic-Indic digits -> Latin digits
python3 digits_css.py                 # font-feature-settings "locl" 0 on RTL body

python3 mobile_nav.py                 # mobile header + full page menu on EVERY page
python3 buybar.py                     # mobile buy bar on each template's product page
```

`mobile_nav.py` must run after the page builders: they rewrite `</body>`, so the
mobile header and menu have to be re-injected after every rebuild. `buybar.py`
runs after it (it only touches the product page). Both are idempotent — they
strip their own previous output first.

Run one template only:

```bash
python3 cfg_cartpulse.py && python3 latin_all.py && python3 digits_css.py && python3 mobile_nav.py cartpulse
```

## Preview and screenshots

```bash
cd /downloads/bundle && (setsid python3 -m http.server 8311 &)
```

Desktop: headless Chrome at 1440 wide.

```bash
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1440,1100 \
  --virtual-time-budget=1500 --screenshot=/tmp/x.png \
  'http://localhost:8311/templates/cartpulse/payment.html#en'
```

Mobile: a direct headless screenshot under ~430px comes out blank, so pages are
captured inside a 390px iframe. `shoot390.py` writes the wrapper into
`/downloads/bundle/_m/` and screenshots home/cart/payment for every template at
390. **Delete `_m/` before committing** — it must never reach the repo.

## Rules baked into the output

- Arabic copy is MSA, Latin digits everywhere, currency EGP, prices never wrap.
- No motion: pages render final on load, no transitions or reveals.
- Under 1100px the desktop header is hidden and the mobile header takes over:
  brand, a full page menu (every template page once, the current one marked),
  the cart icon with its count, and the language toggle.
- There is no bottom link bar. The only bottom bar is the buy bar on the
  product page: price, add to cart, buy now.
- `body` gets top/bottom padding at 1100px so the cart's pay button and the
  footer are never covered by the fixed bars.

## Notes

- `pages2.py` is the `pg-`prefixed page builder: generated pages must not
  inherit a template's home-page classes (`.card`, `.shot`, `.cta`).
- `cfg_*.py` read the template's own `<header>` from `templates/<slug>/index.html`
  and reuse it, so a header change has to be made in the index first.
- `make_index.py` builds the CARTPULSE reference board: 18-tile payment state
  grid, frame images in `templates/cartpulse/board/*.jpg` (regenerate those by
  capturing the live pages, then trimming).
- CARTPULSE aisle cards use the four Figma exports: `img/card-fresh.png`,
  `card-pantry.png`, `card-bakery.png`, `card-chilled.png` (303-314px wide; the
  larger Figma exports would sharpen them on retina screens).
- `_frames_all.py` regenerates every board frame: it screenshots each live page
  inside a same-origin 1440x1000 (or 390x820) iframe with the review bar and the
  mobile nav hidden, trims the tail, and writes `templates/cartpulse/board/*.jpg`.
  Run it after any page change, then `make_index.py`.

## CARTPULSE shop flow (`templates/cartpulse/shop.js`)

The cart, checkout and receipt are live, client-side only:

- `shop.js` keeps the cart in `localStorage` (`cp_cart_v1`), orders in `cp_orders_v1`
  and the order sequence in `cp_seq_v1` (order numbers `CP-2026-0001`).
- Product page: `js-add` / `js-buy` buttons carry `data-id`, `data-price`,
  `data-img`; the nav cart pill shows an item count.
- Cart page renders `#cp-cart`, payment page renders `#cp-sum` and validates the
  form (`#cp-form`, `#cp-pay-btn` disabled until name + Egyptian mobile + address
  + method are valid), receipt renders `#cp-receipt` from the last order.
- `mobile_nav.py` injects the `shop.js` tag into every CARTPULSE page.
- Demo seeding for screenshots: `?seed=cart` fills the cart, `?seed=order`
  creates a demo order. Nothing else depends on those params.

### Mobile header and menu (Ali, 21 Dec 7:17 pm)

Ali rejected the seven-link bottom bar. `mobile_nav.py` now emits one fixed
mobile header per page and a full-screen menu behind its button:

- header: brand, then the language toggle, the cart icon with a live count
  (`.mnav .mcart .mcount`, filled by `shop.js`), and the menu button;
- menu: every page in the template once, the current page marked with a dot;
  tapping the current page just closes the menu;
- the desktop header is hidden under 1100px, so there is never a double header;
- the mobile language buttons carry the same `data-lang`/`aria-pressed` contract
  as the desktop ones, so both toggles stay in sync and the choice survives
  navigation through the `#en` hash.

### Buy bar (`buybar.py`)

On the product page only, under 1100px, a fixed bar with the price, «أضف إلى
السلة» and «اشترِ الآن». It reuses the same `js-add` / `js-buy` hooks as the
page buttons, so it follows the `?p=` variant. The in-page button row is hidden
on mobile where the bar repeats it (`HIDE` in `buybar.py`).

### Per-template values (Ali, 21 Dec 7:03 pm)

Each template keeps its own order prefix and its own delivery fee; neither is
shared:

| template | order prefix | delivery (EGP) |
| --- | --- | --- |
| CARTPULSE | `CP-2026-0001` | 25 |

Set both as constants at the top of the template's `shop.js` (`PREFIX`,
`DELIVERY`) when the flow is copied to the other nine. The receipt prints the
customer name, mobile and address of the order it renders.
