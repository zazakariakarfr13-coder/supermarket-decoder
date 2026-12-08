# Top navigation bar and Factory Dictionary: design

Date: 2026-12-08. Repository: `supermarket-decoder`. Status: phase 1 built (this branch); phases 2–3 are planned below.

## Intent

The owner wants visitors to **stay longer, explore more and come back**. Two changes start that:

1. A **top bar** on every page so people can see at a glance what the site offers and search all of it.
2. A **Factory Dictionary**: plain-language, sourced definitions of what happens *inside* food factories
   (heat treatments, texture processes, drying, fermentation, packaging, measures), beyond the E-numbers and
   sugar names the site already covers.

## Rules from the owner (keep these in every future change)

- **Neutral and educational.** Explain processes; never rate a food or the industry as good or bad.
- **No personal stories or author experience in content.** The site speaks as a neutral explainer.
  (The author byline on About and the footer stays as it is.)
- **Keep the paid ebook separate.** The site may *point* to the guide (small note, sidebar box) but must not
  reveal or paraphrase its content. Dictionary = what a process is; the ebook = how to read labels.
- Every number has a source listed on the same page. If a source doesn't give a number, don't write one.
- Same numbers in English, French and Arabic (enforced by `scripts/i18n/guard.py`).

## What was built (phase 1)

### Top bar — `assets/nav.js` + `assets/nav.css`
- Built by `nav.js` on every page that loads it (all public pages do), right after the language switcher.
- Contents: brand (home link), five main sections (Decoder, Dictionary, E-numbers, Factory vs. Kitchen,
  Free guides) with the current one highlighted, a site-wide search box (same index and ranking as the
  homepage search), and the existing ☰ full-contents menu moved inside the bar.
- Sticky, with a shadow once the page scrolls. On screens ≤ 980 px: brand + search button + menu on the
  first row, section links as a swipeable row underneath; the search field opens under the bar.
- Progressive enhancement: pages keep their own plain `<header>`; CSS hides it only once the bar exists,
  so readers without JavaScript still get a header link home.
- Strings in EN/FR/AR in the `T` table of `nav.js`. RTL handled with logical properties.
- Light motion: any element with class `sd-reveal` fades in on scroll. Skipped entirely when the reader asks
  for reduced motion. Uses the CSS `translate` property so hover effects that use `transform` still work.

### Factory Dictionary — `dictionary/` (+ `fr/dictionary/`, `ar/dictionary/`)
- Generated like the E-number pages:
  - English content: `scripts/dictionary_data.py` (`TERMS`, 20 terms in 6 families, each with sources).
  - French / Arabic text: `scripts/i18n/fr/dictionary.py`, `scripts/i18n/ar/dictionary.py` (`TR` dicts).
  - Generator: `python scripts/make_dictionary.py pages` (also rewrites language markup and sitemap via
    `i18n_pages.py`); `python scripts/make_dictionary.py check` validates data and translations.
- Index page: "Term of the day" (same term for every visitor on a given day, chosen in the browser from the
  date), filter chips by family, a filter box, a card grid, and a heat-treatment comparison chart (inline SVG).
- Term pages: how it works, why factories do it, what it changes in the food, where you meet it, words on the
  pack, heat chart on heat-treatment terms, related terms, numbered sources, one small note pointing to the guide.
- Structured data: `DefinedTermSet` (index) and `DefinedTerm` (each term).
- Search/menu: new group "Factory Dictionary" in `scripts/make_search_index.py` (all three languages).

### Adding a term
1. Add a `dict(...)` to `TERMS` in `scripts/dictionary_data.py` with real sources (add the source tuple at the top).
2. Add the same slug to `scripts/i18n/fr/dictionary.py` and `scripts/i18n/ar/dictionary.py` with the same numbers.
3. Add `<url><loc>…/dictionary/<slug>.html</loc></url>` to `sitemap.xml` (English URL only; the script adds the rest).
4. Run: `python scripts/make_dictionary.py pages && python scripts/make_search_index.py && python scripts/check_site.py`
   and `python -m pytest -q tests`.

## Planned next (not built yet)

### Phase 2 — How It's Made (process maps)
- One page per product (milk → pasteurised milk, cream → butter, milk → yogurt, wheat → flour,
  coffee → instant powder), drawn as a vertical step flow that works on phones.
- Every step links to its Dictionary term. Optional `episode` link per map for the owner's factory reels
  (Instagram), added when the reels are published — leave the field empty until then.
- Generated from a data file, translated with the same guard, same rules as above.

### Phase 3 — Reasons to come back
- **Product of the week**: one decoded product per week, from a dated data file; archive page.
- **Daily game** ("Which is more processed?"): one round per day chosen from the date, shareable text result.
- **"What should we decode next?" vote**: a static site can't store votes; embed a free form (Google Forms or
  Tally) — the owner provides the link.
- **Decoder level**: count terms read and games played in `localStorage` (wrapped in try/catch; site works
  without it).

## Checks
- `python scripts/check_site.py` (links, twins, sitemap, search indexes) — runs on every deploy.
- `python -m pytest -q tests` and `node --test tests/js/nav.test.cjs`.
