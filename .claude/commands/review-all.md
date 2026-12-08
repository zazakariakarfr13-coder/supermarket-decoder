---
description: Have the review team audit everything already built on this branch, then fix what they find
argument-hint: [optional: task numbers, e.g. "0-3"]
---
Audit the work already done (tasks: ${ARGUMENTS:-everything on this branch versus origin/main}) before building anything new, so mistakes don't pile up.

1. Read `CLAUDE.md` (section "Review team").
2. Launch these agents **in parallel**, each on the whole branch versus `origin/main`:
   - `work-reviewer` — every ticked task against the spec, plan and owner's rules.
   - `source-verifier` — every number and claim in `scripts/dictionary_data.py` (and any other content data on the branch).
   - `translation-reviewer` — all French and Arabic text added on the branch.
   - `ui-tester` — home, `dictionary/` + 2 term pages, `decoder/`, `story/`, an additive page; EN and AR; 390 and 1366 px; no-JS; reduced motion.
3. Merge their reports into one list, most severe first. Remove duplicates.
4. Fix every blocker and major finding, one commit per theme (e.g. "Fix sources", "Fix Arabic wording"). Run all checks after each.
5. Re-run `work-reviewer` once on the result.
6. Untick any plan box whose work turned out incomplete; add a dated entry to `DEVELOPMENT_LOG.md` with what was found and fixed, and the minor findings left open.
7. Report to the owner in 5 lines max: what was wrong, what was fixed, what needs his decision (e.g. word choices). Don't push to `main`.
