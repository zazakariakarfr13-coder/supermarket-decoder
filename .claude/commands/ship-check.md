---
description: Run every check before opening or updating a PR, and summarise the result for the owner
---
1. `python scripts/check_site.py` — must pass with no new warnings.
2. `python -m pytest -q tests` and `node --test tests/js/*.cjs` — all pass.
3. `python scripts/make_twins.py --check` and `python scripts/i18n_pages.py --check` — nothing out of date.
4. `git diff main --stat` — confirm nothing unexpected changed (no paid PDF, no secrets, no edits to unrelated pages).
5. Scan new text for the owner's rules: fear words (toxic, poison, junk, avoid), first-person/author stories, ebook chapter or method content, numbers missing from `docs/content/verified-sources.md`.
6. Run `work-reviewer`, `source-verifier`, `translation-reviewer` and `ui-tester` in parallel on the whole branch; fix blockers and majors.
7. Write a short PR summary in plain words (what visitors will see, what was checked, what the owner must decide). Merging to `main` publishes the site: ask before merging.
