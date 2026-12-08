---
description: Pick up the explore-and-return plan where the last session stopped and do the next task
---
1. Read `CLAUDE.md`, then `docs/superpowers/specs/2026-12-08-explore-and-return-design.md` and `docs/superpowers/plans/2026-12-08-explore-and-return.md`.
2. Run `git status`, `git branch --show-current` and `git log --oneline -5`. Find the first task in the plan with unticked boxes. If a task is half done, finish it before starting another.
3. If the task needs an owner input (table "Owner inputs" in the plan) and it isn't in the repo yet, ask once in a short message with options, then continue with the parts that don't need it.
4. If the task adds content, first run the `researcher` agent for the facts you need.
5. Do the task exactly as written: tests first, then code, then `python scripts/check_site.py`, `python -m pytest -q tests`, `node --test tests/js/*.cjs`.
6. Run the review team in parallel: `work-reviewer` always; `source-verifier` if numbers or claims changed; `translation-reviewer` if FR/AR text changed; `ui-tester` if pages, CSS or JS changed. Fix every blocker and major finding, re-run `work-reviewer` if you changed more than wording.
7. Tick the boxes in the plan, add a short dated entry to `DEVELOPMENT_LOG.md`, commit (one commit per task).
8. Report in 3–5 lines: what was done, checks run, the reviewers' verdicts, anything the owner must decide. Never push to `main` or merge.
$ARGUMENTS
