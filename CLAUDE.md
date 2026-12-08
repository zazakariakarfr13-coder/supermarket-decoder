# Supermarket Decoder: instructions for Claude Code

Read this file first in every session. It is the contract for working in this repository.

## What this is

A static, free food-label education site on GitHub Pages: https://zazakariakarfr13-coder.github.io/supermarket-decoder/
- In three languages: English at the root, French under `fr/`, Arabic (right to left) under `ar/`, with the same file names.
- Sells one paid ebook on Gumroad (*Supermarket Decoder: Read Any Food Label in 30 Seconds*, $9). The site is its free front door.
- No build step and no framework. The pages are committed files. Some sections are **generated** by Python scripts. Shared behaviour is plain JS in `assets/`.
- Deploys automatically when `main` is pushed (`.github/workflows/pages.yml` runs `scripts/check_site.py` first).

## Current mission

Make visitors **explore more and come back**. The full design is in
`docs/superpowers/specs/2026-12-08-explore-and-return-design.md`; the task-by-task plan is in
`docs/superpowers/plans/2026-12-08-explore-and-return.md`. Work through the plan in order, one task per
commit, ticking checkboxes as you go. Use `/next-task` to pick up where the last session stopped.

## Owner's rules (non-negotiable)

1. **Neutral and educational.** Explain what things are and why they are used. Never call a food, an additive or the food industry good or bad. No fear words ("toxic", "poison", "chemicals to avoid").
2. **No personal stories or author experience in content.** Don't mention the owner's studies, internships, factories visited, etc. The site speaks as a neutral explainer. (The existing About page and footer byline stay as they are.)
3. **Keep the paid ebook separate.** Pages may *point* to the guide (one short note or the existing sidebar box), but must never reveal, summarise or paraphrase its content (chapters, the 30-second method steps, the 14-day plan…).
4. **Every number has a source on the same page.** If no source gives a number, don't write one. Approved sources and verified figures: `docs/content/verified-sources.md`. Add new ones there when you verify them.
5. **Same numbers in EN, FR, AR.** Enforced by `scripts/i18n/guard.py` (numbers, E-codes, %, URLs). Arabic uses Western digits.
6. **Never push to `main` or merge without the owner's explicit "yes".** Work on a branch, open a PR, report the link. Merging = going live.
7. **Never commit** the paid PDF, customer or order data, credentials, or anything from Gumroad's private files.

## Map of the repository

| Path | What | How it's made |
|---|---|---|
| `index.html`, `about.html`, `sources.html`, `articles/`, `free-resources/`, `story/`, `stories/`, `decoder/` | Hand-written English pages | Edit by hand |
| `fr/…`, `ar/…` twins of the hand-written pages | Translations | `scripts/make_twins.py` from `scripts/i18n/<lang>/pages/<name>.py` (replacement pairs) |
| `additives/` (+ twins) | E-number pages | `scripts/make_additives.py pages` from `scripts/additives_data.py` + `scripts/i18n/<lang>/additives.py` |
| `factory-vs-kitchen/` (+ twins) | "Can you make it at home?" pages | `scripts/make_fvk.py` from `scripts/fvk_data.py` + `scripts/i18n/<lang>/fvk.py` |
| `assets/nav.js`, `assets/nav.css` | ☰ menu, homepage search, side column on wide screens; strings for 3 languages in its `T` table | Hand-written JS (tests: `tests/js/nav.test.cjs`) |
| `assets/search-index*.json` | Search + menu data | `scripts/make_search_index.py` (groups and labels defined there) |
| `assets/decoder*.js` | The ingredient decoder | See README "Ingredient Decoder" |
| `sitemap.xml`, hreflang blocks, language switcher on every page | Language markup | `scripts/i18n_pages.py` (reads the English URLs already in `sitemap.xml`) |
| `scripts/check_site.py` | Links, fragments, twins, sitemap, search index freshness, metadata | Runs on every deploy and daily |

**Pattern for a new generated section** (copy `make_additives.py`): English data in `scripts/<x>_data.py` → translations in `scripts/i18n/{fr,ar}/<x>.py` as `TR = {slug: {field: text}}` checked with `guard.same` / `guard.same_list` → generator writes `<x>/`, `fr/<x>/`, `ar/<x>/` and calls `i18n_pages.main([])` → add the English URLs to `sitemap.xml` → add a group to `make_search_index.py` → tests in `tests/test_<x>.py`.

## Commands

```bash
python scripts/check_site.py            # must pass before every commit (same as CI)
python -m pytest -q tests               # Python tests
node --test tests/js/*.cjs              # JS tests (Node 22 needs the file pattern, not the folder)
python scripts/make_search_index.py     # after adding or renaming any page
python scripts/i18n_pages.py            # after adding pages (hreflang, switcher, sitemap alternates)
python scripts/make_twins.py --check    # FR/AR twins of hand-written pages up to date?
```
Python 3.12 standard library only; no new dependencies (no pip installs) unless the owner agrees.

## Definition of done (every task)

- [ ] `check_site.py` passes with **no new warnings** (meta descriptions 110–165 characters).
- [ ] All tests pass, including the new ones the task adds.
- [ ] The review team (below) ran on the task and every blocker/major finding is fixed.
- [ ] EN, FR and AR versions exist and read naturally (French: "vous"; Arabic: Modern Standard, simple, RTL checked).
- [ ] Looked at in a real browser at 390 px and 1366 px wide, in English and Arabic, with no console errors. If Playwright/Chrome is available, take screenshots; otherwise say so in the PR.
- [ ] Works without JavaScript (content readable; JS only adds filters, games, animation).
- [ ] Respects `prefers-reduced-motion`; keyboard reachable; colour contrast like existing pages.
- [ ] `DEVELOPMENT_LOG.md` gets a short dated entry; the plan's checkboxes are ticked.
- [ ] Commit message ends with the attribution lines the session gives you.

## Review team (subagents in `.claude/agents/`)

You are the builder. These agents check your work independently so mistakes don't pile up. Call them with the Agent/Task tool; run independent ones **in parallel**.

| Agent | When | What it returns |
|---|---|---|
| `researcher` | **Before** writing new content (terms, process steps, weekly products, game rounds) | Facts with official/university URLs and passages; gaps |
| `work-reviewer` | **After every task**, before ticking it | PASS / FIX FIRST + ranked findings vs spec, plan and owner's rules |
| `source-verifier` | After content with numbers/claims changes; before each phase PR | Each number checked against its source: VERIFIED / NOT FOUND / … |
| `translation-reviewer` | After FR/AR changes; before each phase PR | Meaning, terms, numbers, RTL issues + words for the owner to confirm |
| `ui-tester` | After page/CSS/JS changes; before each phase PR | Screenshots EN/AR at 390/1366 px, no-JS, reduced motion, console errors |

Loop for every task: (researcher if new content) → build → run `work-reviewer` + the relevant checkers in parallel → fix every **blocker** and **major** → re-run the reviewer if you changed more than wording → tick the task. List **minor** findings you didn't fix in `DEVELOPMENT_LOG.md`. Never tick a task on a FIX FIRST verdict. Agents never edit files; you make the fixes.

## Style

- Plain English at about a 12-year-old reading level; short sentences; British spelling in English copy (the site already uses it: "colour", "pasteurisation").
- Reuse the existing look: CSS variables in `assets/site.css` (`--ink #13321F`, `--accent #D9481C`, `--gold #F2B51C`, `--paper`, `--line`, `--muted`), rounded cards, pill buttons. Use CSS logical properties (`margin-inline-start`, `inset-inline-end`) so Arabic mirrors.
- Light motion only (fade/slide under 0.5 s), never on by default for reduced-motion users.
- Small inline SVG or HTML/CSS charts; no chart libraries. No external scripts except ones already used (ZXing in the decoder).
- `localStorage` only for small per-visitor extras, always inside `try/catch`; the site must work without it.

## When you need the owner

Ask in one short message, with options. Known open inputs are listed in the plan under "Owner inputs".
