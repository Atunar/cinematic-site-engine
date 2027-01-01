# cinematic-site-engine

A small Python + vanilla CSS/JS engine for building fast, animated, multi-page static websites for local businesses.
No framework, no build step, no npm: a site is one `build.py` with a config dict, and the output is plain HTML you can drop on any host.

| Desktop | Mobile |
|---|---|
| ![Home, desktop](docs/home-desktop.png) | ![Home, mobile](docs/home-mobile.png) |

![Services page](docs/services-desktop.png)

*Screenshots are the bundled example, "Example Plumbing Co", a fictional business with generated placeholder images.*

## What you get

- **engine/engine.py**: page shell (header, drawer menu, footer, quote modal, lightbox) and section helpers: `hero`, `statement`, `bleed`, `svc_list`, `work`, `cards`, `mosaic`, `steps`, `values`, `voices`, `gallery`, `contact_cards`, `map_embed`, `cta`...
- **engine/b7kit.py**: a ready 5-page recipe (Home, Services, Our Work, About, Contact) for service businesses. Fill one dict, call `build(C, __file__)`.
- **base / extra / cinema .css .js**: the design system: Ken Burns hero slides, word-by-word reveals, magnetic buttons, scroll progress, film grain, filterable gallery, accessible modal, `prefers-reduced-motion` support. Colors come from CSS variables, so one `:root{...}` palette re-themes a site.
- **engine/stock.py**: fetch free, credited stock candidates (Openverse / Wikimedia Commons) and print contact sheets for picking.
- **engine/prep_assets.py**: crop and compress chosen images into `live/assets/` and keep a credits file.
- **engine/inject_track.py**: optional open-tracking beacon for preview sites (pairs with [preview-open-tracker](https://github.com/Atunar/preview-open-tracker)).
- **engine/picksheet.py**: labelled contact sheet of any set of images.
- Built-in EN / FR / ES UI strings.

## Quick start

```bash
pip install pillow
python example/build.py        # writes example/live/
cd example/live && python -m http.server 8000
```

Open http://localhost:8000. To start a new site, copy `example/` and edit the `SITE`, `PAL` and `C` dicts.

## Images

```bash
export SITES_DIR=$PWD/sites STOCK_UA="MyBuilder/1.0 (https://your-site.example)"
python engine/stock.py my-site hero "plumber at work" 6
python engine/stock.py sheet my-site
python engine/prep_assets.py my-site '{"hero.jpg": ["stockcand/hero_2.jpg", "hero"]}'
```

## Tracking (optional)

```bash
TRACK_ENDPOINT=https://your-server.example/track/event python engine/inject_track.py my-site sites/my-site/live
```

Visitors who open a page with `?notrack=1` are excluded from then on.

## Tests

`tests/motion.html` checks the motion layer (hero still under reduced motion, review slider pause/resume, count-up text). Open it in a browser, once normally and once with reduced motion on (DevTools > Rendering > `prefers-reduced-motion: reduce`); it shows PASS or the list of failures.

`tests/test_voices.py` checks the review-slider markup (spoken dot labels in en/fr/es, `type="button"`, named dot group):

```
python3 -m unittest discover -s tests -v
```

`tests/dots.html` checks that each review dot has a 24x24px click/tap area with no overlap. It has no animation, so it also runs headless (`chrome --headless=new --allow-file-access-from-files --dump-dom file://$PWD/tests/dots.html`, then read the `<title>`).

`tests/overlays.html` checks keyboard use of the mobile menu, the quote dialog and the gallery lightbox: the closed menu's links are out of the Tab order, opening moves focus in, Tab/Shift+Tab wrap inside, Escape closes, and focus returns to the control that opened it. It runs headless too, at the default 800px width where the burger shows. `tests/test_overlays.py` (part of the unittest run above) checks the matching markup: `aria-controls` on the burger, the lightbox as a named dialog, close buttons with `type="button"`.

## License

MIT. Made by [Atunar Designs](https://atunardesigns.site).
