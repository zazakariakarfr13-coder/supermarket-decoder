# Explore and return: design

Date: 2026-12-08. Repository: `supermarket-decoder`. Owner: Zakaria Froud. Implementer: Claude Code.
Plan: `docs/superpowers/plans/2026-12-08-explore-and-return.md`. Rules: `CLAUDE.md` (read it first).

## Intent

Today most visitors arrive from Instagram, Pinterest or YouTube Shorts on a phone, decode one thing, and leave.
The owner wants the site to feel like a place with **a lot to explore** and **a reason to come back**,
while staying calm, neutral and separate from the paid ebook.

## Goals

1. **Find everything fast:** a top bar on every page with the main sections and a site-wide search.
2. **Go deeper than labels:** a *Factory Dictionary* that explains what happens inside food factories
   (heat treatments, texture processes, drying, fermentation, packaging, measures), beyond E-numbers and sugar names.
3. **See the process:** *How It's Made* pages that walk through a product step by step, each step linked to the Dictionary.
4. **Come back:** something new or different every day/week: term of the day, product of the week, a daily mini-game, a vote on what to decode next, and a small progress badge.
5. **Point to the ebook without giving it away.**

## Non-goals

- No accounts, no backend, no database, no analytics added. GitHub Pages stays static.
- No new paid products; no changes to Gumroad.
- No rewrite of existing sections (decoder, additives, Factory vs. Kitchen, comic) beyond adding links into the new sections.
- No Darija; Arabic is Modern Standard Arabic.

## Anti-goals (failure even if it "works")

- Any wording that frightens or judges ("toxic", "junk", "avoid at all costs").
- Any first-person or author-experience content.
- Any paraphrase of the ebook's chapters or method.
- A number without a source on the same page, or different numbers between languages.
- A heavy or slow site: new pages must load fast on a mid-range phone (no libraries, no big images).
- Breaking existing URLs, the decoder, the comic, or `check_site.py`.

## Architecture (fits what exists)

Follow the existing **generated section** pattern (see `scripts/make_additives.py`):
English data module → FR/AR overlays checked by `scripts/i18n/guard.py` → generator writes `<section>/`,
`fr/<section>/`, `ar/<section>/` → `scripts/i18n_pages.py` adds hreflang/switcher/sitemap alternates →
`scripts/make_search_index.py` gets a new group → tests in `tests/`.

Shared behaviour (top bar, reveal animation, progress badge) lives in `assets/nav.js` + `assets/nav.css`,
which every page already loads. Daily/weekly rotation happens **in the browser from today's date**, so the
site changes every day without a rebuild; the full list is always in the HTML for search engines and no-JS readers.

## Section 1 — Top bar (every page)

- Inserted by `nav.js` right after the language switcher (`body > .lang-switch`). Use a `<div class="sd-top">`,
  not `<header>`: page CSS styles `header` (uppercase, padding) and would leak into the bar.
- Contents: brand (logo mark "SD" + "Supermarket **Decoder**", links home in the current language) ·
  section links: Decoder, Dictionary, E-numbers, Factory vs. Kitchen, Free guides (add How It's Made and Play when they exist) ·
  search box (same `match()` ranking and `search-index*.json` as the homepage search; Enter opens the first hit; Escape clears) ·
  the existing ☰ full menu moved inside the bar.
- Current section highlighted (`aria-current="page"`, gold pill).
- Sticky (`position: sticky; top: 0`), shadow after scrolling. `html { scroll-padding-top }` so anchors aren't hidden;
  the wide-screen side column's sticky offset moves below the bar.
- ≤ 980 px: row 1 = brand + search button + menu; row 2 = section links as a horizontal swipe row
  (current one scrolled into view); search field opens under the bar when the button is pressed.
- Without JS: each page's own plain `<header>` (brand link) stays visible. With the bar: `body.has-sd-top > header:not([class]) { display: none }`.
- Strings in `nav.js` `T` for en/fr/ar. RTL via logical properties. Print: hide the bar.
- Acceptance: no layout overlap on home (`.bar` note row), comic (`header.topbar`), decoder, an additive page,
  a FvK page, in EN and AR, at 390 px and 1366 px.

## Section 2 — Factory Dictionary (`dictionary/`)

**Data** `scripts/dictionary_data.py`:
```python
FAMILIES = ["heat", "structure", "drying", "living", "packaging", "measures"]
TERMS = [dict(
    slug="pasteurisation", term="Pasteurisation", family="heat",
    short="One sentence.",                      # card + meta description start
    what="How it works (2–4 sentences).",
    why="Why factories do it.",
    changes="What it changes in the food (neutral).",
    where=["Products where you meet it", ...],  # list, translated, number-guarded
    label=["words printed on packs", ...],      # list, written per language (not guarded)
    related=["htst", "uht"],                    # existing slugs
    sources=[("Title", "https://...")],         # from docs/content/verified-sources.md
    episode="",                                 # optional reel URL, empty until the owner sends it
), ...]
```
Start with 20 terms: pasteurisation, htst, uht, sterilisation, blanching, homogenisation, emulsification,
extrusion, hydrogenation, spray-drying, freeze-drying, concentration, fermentation, lactic-cultures,
modified-atmosphere-packaging, aseptic-filling, water-activity, retort, brix, shelf-life.

**Index page:** kicker, h1, lead · *Term of the day* box (hidden without JS; picks `cards[dayNumber % n]`) ·
filter box + family chips (hidden without JS; all cards visible without JS) · card grid grouped by family ·
heat-treatment comparison chart · links to E-numbers and the decoder · neutral note · `DefinedTermSet` JSON-LD.

**Term page:** kicker (family), h1, lead (short) · How it works · (heat family: comparison chart) · Why factories do it ·
What it changes in the food · Where you meet it · Words on the pack (pills) · Seen in the factory (only if `episode`) ·
Related terms (cards) · Sources (numbered, opens in new tab, note that rules differ by country) ·
one guide note (link only) · back links · `DefinedTerm` JSON-LD.

**Heat chart:** HTML/CSS bars (not SVG text, which breaks in RTL and is tiny on phones): batch 63 °C · 30 min,
HTST 72 °C · 15 s, UHT 135 °C · 1 s, ultra-pasteurised (US) 138 °C · 2 s; caption names the rules used.

## Section 3 — How It's Made (`how-its-made/`)

**Data** `scripts/howitsmade_data.py`:
```python
PROCESSES = [dict(
    slug="milk", title="Milk: from farm to carton", product="Milk",
    short="One sentence.", intro="2–3 sentences.",
    steps=[dict(name="Collection and cooling", text="1–3 sentences.", terms=["pasteurisation"], numbers_source=0)],
    variants=[("UHT milk", "uht"), ...],        # optional: branch to other terms
    sources=[("Title", "https://...")],
    episode="",                                 # reel URL, optional
), ...]
```
First five: milk (pasteurised and UHT), butter (cream → churning → washing → salting), yogurt (heat → cultures → incubation → cooling),
wheat flour (cleaning → conditioning → milling → sifting), instant coffee (roast → extract → concentrate → spray-dry or freeze-dry).
Each step's numbers must be verified first and added to `docs/content/verified-sources.md` (several are listed there as "to verify").

**Page:** vertical step flow (numbered circles joined by a line; works on phones and mirrors in RTL); each step lists
linked Dictionary terms as chips; "Seen in the factory" embed slot (a plain link to the reel, no third-party embed script);
sources; guide note. Index page: cards with an icon per product.
Dictionary term pages gain "Appears in: Milk · Butter" links (computed from `steps[*].terms`).

## Section 4 — Reasons to come back

**4a Product of the week** (`weekly/`) — `scripts/weekly_data.py`: `WEEKS = [dict(start="2026-12-14", slug, product,
summary, decode=[(label_word, explanation, dictionary_or_additive_link)], reel="")]`. Page lists all weeks (newest first);
the homepage-style "This week" box on `weekly/` and in the top-bar menu is picked in the browser: the latest `start` ≤ today.
Owner supplies the product each week (or Claude Code proposes a queue of 8 for approval).

**4b Daily game "Which is more processed?"** (`play/`) — `scripts/game_data.py`: `ROUNDS = [dict(a=dict(name, ingredients),
b=dict(...), answer="a"|"b", why="neutral explanation", links=[slugs])]`, at least 30 rounds. Generator writes `play/index.html`
(+ twins) with the rounds as JSON in the page. Browser picks round `dayNumber % n`; one answer per day (stored in
`localStorage`, try/catch); result card with explanation and links; "Share" builds text like `Supermarket Decoder #42 ✅`
and uses `navigator.share` or copies to clipboard. Uses the NOVA framing already on the site (see `articles/nova-food-processing-levels.html`)
and never says a product is bad. Without JS the page lists every round with its answer hidden in a `<details>` element, so it still works as a quiz.

**4c "What should we decode next?" vote** — a static site can't store votes. A section on `play/` (and at the end of
term pages) links to / embeds a free form. Config constant `VOTE_FORM_URL` in `scripts/game_data.py`; when empty, the block
is not rendered. **Owner input needed:** the Google Forms or Tally URL.

**4d Decoder level** — in `nav.js`: count distinct Dictionary terms viewed, game days played and weekly products read in
`localStorage` (`sd-progress-v1`, try/catch). Show a small badge in the ☰ menu panel ("Level 2 · 9 terms read") with levels at
5 / 15 / 30 / 50 points. No streak pressure wording. A "reset" link. Nothing is sent anywhere.

## Section 5 — Pointing to the ebook

One short note per new page, same wording family as additives (`UI["guide"]`), link with
`utm_medium=<section>_page&utm_content=<slug>[-fr|-ar]`. Never list chapters or method steps. The existing wide-screen
side box stays.

## Section 6 — Homepage entry points (last)

Add a compact "Explore" row to `index.html` (Dictionary, How It's Made, Play, This week) and the same to its FR/AR twins
via `scripts/i18n/<lang>/pages/home.py` replacement pairs (run `python scripts/segments.py dump index.html` to see the
segments, then `python scripts/make_twins.py`). This is the riskiest edit (hand-written page with twins): do it last, small.

## Testing strategy

- Unit tests per generator (data integrity, related/terms links exist, sources are https, translations complete, number guard
  failure on purpose, English output equals committed files, RTL `dir`, utm suffixes).
- `node --test` for pure JS helpers (day number → index, share text, progress levels). Export them like `nav.js` exports `match`.
- `check_site.py` must pass; extend it only if a new invariant is worth enforcing (e.g. every Dictionary term page lists ≥1 source).
- Browser check (Playwright with system Chrome if available): 390 px and 1366 px, EN + AR, no console errors, screenshots in the PR.

## Reference implementation

PR #1 (`factory-dictionary-topbar`, https://github.com/zazakariakarfr13-coder/supermarket-decoder/pull/1) contains a working
version of Sections 1 and 2 built during design. Claude Code should **review it against this spec**, fix what doesn't match
(e.g. add the `episode` field and "Seen in the factory"), and either finish it there or rebuild — the owner decides
(see plan Task 0).
