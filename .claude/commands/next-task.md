---
description: Pick up the explore-and-return plan where the last session stopped and do the next task
---
1. Read `CLAUDE.md`, then `docs/superpowers/specs/2026-12-08-explore-and-return-design.md` and `docs/superpowers/plans/2026-12-08-explore-and-return.md`.
2. Run `git status`, `git branch --show-current` and `git log --oneline -5`. Find the first task in the plan with unticked boxes. If a task is half done, finish it before starting another.
3. If the task needs an owner input (table "Owner inputs" in the plan) and it isn't in the repo yet, ask once in a short message with options, then continue with the parts that don't need it.
4. Do the task exactly as written: tests first, then code, then `python scripts/check_site.py`, `python -m pytest -q tests`, `node --test tests/js/*.cjs`.
5. Check the pages in a browser at 390 px and 1366 px in English and Arabic (Playwright + system Chrome if available).
6. Tick the boxes in the plan, add a short dated entry to `DEVELOPMENT_LOG.md`, commit (one commit per task).
7. Report in 3–5 lines: what was done, checks run, anything the owner must decide. Never push to `main` or merge.
$ARGUMENTS
