# Changelog

All notable changes to this project are listed here. Dates are YYYY-MM-DD.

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
