# Explore and return: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: use superpowers:executing-plans (or subagent-driven-development) to
> implement this plan task by task. Steps use checkbox (`- [ ]`) syntax; tick them in this file as you finish.
> Read `CLAUDE.md` and the spec first.

**Goal:** a top bar on every page, a Factory Dictionary, How It's Made process pages, and daily/weekly reasons to come back
(term of the day, product of the week, daily game, vote, progress badge), in EN/FR/AR, neutral, sourced, separate from the ebook.

**Spec:** `docs/superpowers/specs/2026-12-08-explore-and-return-design.md`
**Sources:** `docs/content/verified-sources.md`
**Tech:** Python 3.12 stdlib generators + `unittest`; plain JS + `node --test`; static CSS. No new dependencies.

## Global constraints (apply to every task)

- Branch per phase (`phase-1-…`, `phase-2-…`, `phase-3-…`); one commit per task; **never push to `main` / merge without the owner's yes**; open a PR per phase and report its link.
- `python scripts/check_site.py` passes with no new warnings; `python -m pytest -q tests` and `node --test tests/js/*.cjs` pass.
- Every new page exists in EN, FR (`fr/`), AR (`ar/`, `dir="rtl"`); numbers identical (guard).
- Owner's rules in `CLAUDE.md` (neutral, no personal stories, ebook separate, sourced numbers).
- Visual check at 390 px and 1366 px, EN + AR; screenshots in the PR when a browser is available.

## Owner inputs (ask once, when the task needs them; don't block other tasks)

| Input | Needed by | If missing |
|---|---|---|
| Keep PR #1 or rebuild Phase 1? | Task 0 | Default: keep PR #1 and bring it up to spec |
| Approve merging each phase PR | end of each phase | Leave the PR open |
| Wording check on flagged FR/AR terms (list in the PR) | Task 4 | Ship the current wording, list it in the PR |
| Reel URLs for "Seen in the factory" | Tasks 3, 6 | Leave `episode=""` (block hidden) |
| Product-of-the-week queue | Task 8 | Propose 8 products for approval |
| Google Forms / Tally URL for the vote | Task 10 | Leave `VOTE_FORM_URL=""` (block hidden) |

---

## Phase 0

### Task 0: Decide the starting point
- [x] `git fetch origin` and check PR #1 (`factory-dictionary-topbar`): `gh api repos/zazakariakarfr13-coder/supermarket-decoder/pulls/1 --jq .state,.merged`.
- [x] Ask the owner: "Keep PR #1 (top bar + 20-term dictionary already built) and finish it to spec, or rebuild Phase 1 from scratch?" Default if no answer: keep.
- [x] If keeping: check out that branch, then run Tasks 1–5 as **review-and-fix** passes (compare with spec; tick what already matches; fix gaps). If rebuilding: close PR #1 (with the owner's OK) and start from `main`.

## Phase 1 — Find everything, go deeper

### Task 1: Top bar
**Files:** `assets/nav.js`, `assets/nav.css`, `tests/js/nav.test.cjs`.
- [x] Test first: export a pure helper `sectionOf(pathAfterBase)` → `"dictionary"` etc. (strips `fr/` / `ar/`); add node tests for EN/FR/AR paths and the homepage (none).
- [x] Build the bar per spec Section 1 (div, not header; strings in `T` for en/fr/ar; sections list in one array so later tasks can add How It's Made and Play).
- [x] Move the ☰ menu into the bar; keep the old fixed-position CSS only as a fallback when the bar is absent.
- [x] Generic `wireBox(data, input, list, status)` used by both the homepage search and the bar search.
- [x] Reveal helper: `.sd-reveal` elements fade in on scroll; skip when `prefers-reduced-motion`; animate with the CSS `translate` property (hover effects use `transform`).
- [x] CSS: sticky bar, scroll shadow, `scroll-padding-top`, side-column sticky offset, ≤ 980 px two-row layout, print hides the bar, plain `header:not([class])` hidden when the bar exists.
- [x] Verify pages: home, `decoder/`, `additives/e471.html`, `factory-vs-kitchen/oreos.html`, `story/` (has its own `header.topbar`), in EN and AR at 390/1366 px. No overlap, no console errors.
- [x] Commit "Add top navigation bar".

### Task 2: Dictionary data (English)
**Files:** `scripts/dictionary_data.py`, `tests/test_dictionary.py`.
- [x] Tests first: ≥ 20 terms; every family used; related slugs exist and aren't self; sources non-empty and `https://`; no first-person words; every number in `what/why/changes` appears in `docs/content/verified-sources.md` (simple check: each number token found in that file).
- [x] Write the 20 terms listed in the spec, each sourced from `verified-sources.md`. Add `episode=""`.
- [x] Commit "Add Factory Dictionary data".

### Task 3: Dictionary generator and pages
**Files:** `scripts/make_dictionary.py`, `dictionary/*.html`, `sitemap.xml`, `tests/test_dictionary.py`.
- [x] Tests first: English output equals committed files after `i18n_pages.Site().apply`; heat chart only on heat terms; "Seen in the factory" only when `episode` is set; FR page has `lang="fr"`, `../../assets/site.css`, `utm_content=<slug>-fr`; AR page has `dir="rtl"`; UI tables complete in 3 languages; number change in an overlay raises `numbers differ`; missing field raises `<slug>.<field>`.
- [x] Generator modelled on `make_additives.py`: `localized()`, `head()`, `foot()`, `term_page()`, `index_page()`, `heat_chart()` (HTML/CSS bars), `check()`, CLI `pages|check`.
- [x] Index: term of the day (date-based, hidden without JS), filter box + chips (hidden without JS), grouped cards with `sd-reveal`, heat chart, links, note, `DefinedTermSet` JSON-LD. Meta descriptions 110–165 chars in every language.
- [x] Add English URLs (`dictionary/`, each term) to `sitemap.xml`, run the generator (it runs `i18n_pages`).
- [x] Commit "Add Factory Dictionary pages".

### Task 4: French and Arabic Dictionary
**Files:** `scripts/i18n/fr/dictionary.py`, `scripts/i18n/ar/dictionary.py`.
- [x] Translate every TEXT field (same list lengths, same numbers, Western digits; French "vous"; Arabic MSA); `label` lists use words seen on local packs (Moroccan labels are often French + Arabic).
- [x] `python scripts/make_dictionary.py check` → ok; regenerate pages.
- [x] List uncertain terms in the PR for the owner (e.g. FR "atomisé", "cultures starter"; AR «السلق (التبييض)», «المعالجة في المعقّم»).
- [x] Commit "Translate Factory Dictionary (FR, AR)".

### Task 5: Search, menu, docs, PR
**Files:** `scripts/make_search_index.py`, `assets/search-index*.json`, `README.md`, `DEVELOPMENT_LOG.md`.
- [x] Add group "Factory Dictionary" (FR "Dictionnaire de l’usine", AR "قاموس المصنع") after "E-numbers"; fixed label for the index; term labels = title before ":".
- [x] Add the Dictionary to the side-column "Free tools" list in `nav.js`.
- [x] Run search index, `check_site.py`, all tests; browser check; README + log entry.
- [x] Open PR "Phase 1: top bar + Factory Dictionary"; ask the owner to approve the merge. (PR #4, replaces #1)

## Phase 2 — See the process

### Task 6: How It's Made data and sources
**Files:** `scripts/howitsmade_data.py`, `docs/content/verified-sources.md`, `tests/test_howitsmade.py`.
- [x] Verify the numbers each step needs (see "To verify" in `verified-sources.md`); record source + date. If a figure can't be verified, write the step without a number.
- [x] Tests first: every step's `terms` exist in `dictionary_data.BY_SLUG`; ≥ 4 steps per process; sources https; number tokens appear in `verified-sources.md`.
- [x] Write the five processes (milk, butter, yogurt, wheat flour, instant coffee) with `episode=""`.
- [x] Commit.

### Task 7: How It's Made pages (EN/FR/AR)
**Files:** `scripts/make_howitsmade.py`, `how-its-made/`, `scripts/i18n/{fr,ar}/howitsmade.py`, `sitemap.xml`, `scripts/make_search_index.py`, `scripts/make_dictionary.py` (adds "Appears in"), `assets/nav.js` (add section link), tests.
- [x] Tests first (same pattern as Task 3) + Dictionary term pages show "Appears in" links computed from process steps.
- [x] Vertical step flow (CSS counters, logical properties), term chips, optional reel link, sources, guide note; index with product cards.
- [x] Translations (same guard), search group "How It's Made" (FR "Comment c’est fait", AR "كيف يُصنع"), top-bar link.
- [x] Browser check, log, PR "Phase 2: How It's Made"; ask for merge approval.

## Phase 3 — Reasons to come back

### Task 8: Product of the week
**Files:** `scripts/weekly_data.py`, `scripts/make_weekly.py`, `weekly/`, translations, tests, `assets/nav.js` (menu box).
- [x] Ask the owner for the queue (or propose 8 for approval). Each `decode` row links to a Dictionary term, an additive page or a decoder example.
- [x] Pure JS helper `currentWeek(weeks, todayISO)` exported + node test (latest `start` ≤ today; none started → the soonest week, shown as "Coming soon · from <date>"; changed from "newest" so the box doesn't jump to the last week before the queue starts).
- [x] Page lists all weeks (newest first; archive); "This week" box chosen in the browser; also shown in the ☰ panel.
- [x] Commit.

### Task 9: Daily game "Which is more processed?"
**Files:** `scripts/game_data.py` (≥ 30 rounds), `scripts/make_play.py`, `play/`, translations, `assets/play.js`, tests.
- [x] Pure helpers exported + node tests: `roundIndex(dayNumber, n)`, `shareText(gameNo, correct)`, storage wrapper that survives `localStorage` throwing.
- [x] Rounds use realistic, generic ingredient lists (no brand names unless already on the site), explanations neutral and tied to the site's NOVA article; each links to ≥ 1 Dictionary/additive page.
- [x] One answer per day; result card; Share (`navigator.share` → clipboard fallback); no-JS fallback with `<details>` answers.
- [x] Top-bar link "Play" (FR "Jouer", AR "العب"); search group.
- [x] Commit.

### Task 10: "What should we decode next?" vote
**Files:** `scripts/game_data.py` (`VOTE_FORM_URL = ""`), `scripts/make_play.py`, `scripts/make_dictionary.py`.
- [x] Render the block only when `VOTE_FORM_URL` is set; open in a new tab (no third-party scripts). Test both states.
- [x] Ask the owner for the form URL; leave empty if none.
- [x] Commit.

### Task 11: Decoder level (progress badge)
**Files:** `assets/nav.js`, `assets/nav.css`, `tests/js/progress.test.cjs`.
- [ ] Pure helpers exported + tests: `recordVisit(state, kind, id)` (dedupes), `levelOf(points)` thresholds 5/15/30/50, storage wrapper with try/catch.
- [ ] Record Dictionary term views, How It's Made views, game days, weekly reads; show the badge in the ☰ panel in 3 languages with a reset link. Wording neutral ("Level 2 · 9 things learned"), no streak pressure.
- [ ] Commit.

### Task 12: Homepage entry points + phase PR
**Files:** `index.html`, `scripts/i18n/{fr,ar}/pages/home.py`, `fr/index.html`, `ar/index.html`.
- [ ] Add a small "Explore" row (Dictionary · How It's Made · Play · This week). Update FR/AR replacement pairs (`python scripts/segments.py dump index.html`), run `python scripts/make_twins.py`, `make_twins.py --check`.
- [ ] Full checks, browser check, README + log, PR "Phase 3: reasons to come back"; ask for merge approval.
