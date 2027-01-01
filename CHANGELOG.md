# Changelog

All notable changes to this project are listed here. Dates are YYYY-MM-DD.

## 2027-01-01

### Fixed
- **Hidden menu links were in the Tab order.** The mobile drawer was only slid off-screen, so on every page (desktop too) keyboard users tabbed through its invisible links before reaching the content. The closed drawer is now `visibility:hidden` (after its slide-out finishes) (`base.css`).
- **Mobile menu keyboard support.** Opening the menu moves focus to its first link, Tab/Shift+Tab stay between the burger and the menu, Escape closes it and returns focus to the burger. `aria-expanded` is now reset however the menu closes (before, picking a link or the quote button left it at `"true"`). The burger has `aria-controls` and the drawer an accessible name (`base.js`, `engine.py`).
- **Quote dialog focus.** Focus now moves into the dialog when it opens, Tab can't wander to the page behind it, and on close (Escape, the close button or the backdrop) focus goes back to the button that opened it. Opened from the mobile menu, focus returns to the burger instead of a hidden link (`base.js`).
- **Lightbox keyboard support.** Escape closes it, focus moves to its close button and returns to the thumbnail afterwards, and it is exposed as a named dialog ("Photo" / "Foto"). The enlarged photo now keeps the thumbnail's alt text; it used to be empty unless `data-alt` was set (`base.js`, `engine.py`).
- Close buttons and the burger have `type="button"` (`engine.py`).

### Added
- `tests/overlays.html`: keyboard/focus checks for the menu, quote dialog and lightbox (18 failures on the previous release, PASS now; runs headless, also PASS with reduced motion).
- `tests/test_overlays.py`: 3 unittest checks for the overlay markup in en/fr/es (all fail on the previous release).

## 2026-12-29

### Fixed
- **Review dots read as bare numbers.** Screen readers announced the slider dots as "1, button", "2, button". They now say "Show review 2 of 3" in the site's language (en/fr/es strings `show_review` and `reviews` in `T`), sit in a group named "Reviews", and the first dot carries `aria-current="true"` before JavaScript runs (`engine.py`).
- **Dots could submit a form.** The dot buttons had no `type`, so a review slider placed inside a `<form>` submitted it on click. They are now `type="button"` (`engine.py`).
- **Dots were 10px tap targets.** Each dot keeps its 10px look but gets an invisible 24x24px hit area (WCAG 2.5.8 Target Size), with the gap widened from 10px to 14px so neighbouring areas never overlap. Keyboard focus now shows a visible ring (`extra.css`).

### Added
- `tests/test_voices.py`: 7 unittest checks for the slider markup (6 fail on the previous release).
- `tests/dots.html`: hit-area check for the dots (16 failures on the previous release, PASS now; runs headless).

## 2026-12-26

### Fixed
- **Blank hero with reduced motion.** With `prefers-reduced-motion: reduce`, every hero slide stayed at `opacity:0` because the Ken Burns animation that fades them in was switched off, so phone users and visitors with "Reduce motion" on saw an empty hero. The first slide is now shown as a still image (`base.css`, `cinema.css`).
- **Cinematic hero video with reduced motion.** The looping background video no longer autoplays; the hero falls back to the still slide (`cinema.js`).
- **Review slider auto-rotation.** It now pauses while hovered or focused (WCAG 2.2.2 Pause, Stop, Hide), never auto-advances under reduced motion, skips ticks while the tab is hidden, and stops once a visitor picks a dot. Dots expose `aria-current` (`extra.js`).
- **Count-up dropped text after the number.** `data-count="10+"` ended as `10` and `"24/7"` as `24` (and under reduced motion `data-suffix` was dropped too). The leading number is animated and the rest is kept exactly as written; values that don't start with a digit are left untouched (`base.js`).

### Added
- `tests/motion.html`: standalone regression page for the fixes above (hero visibility, slider pause/resume, count-up text). Open it in a browser, once normally and once with reduced motion; it reports PASS/FAIL in the page and in `document.title`.
- This changelog.

## 2026-12-24

- Initial public release: engine (`engine.py`, `b7kit.py`, CSS/JS design system, stock and asset tools) and the "Example Plumbing Co" example site.
