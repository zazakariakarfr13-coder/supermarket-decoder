---
description: Add one Factory Dictionary term in EN, FR and AR, with verified sources
argument-hint: <term, e.g. "tempering (chocolate)">
---
Add the Factory Dictionary term: $ARGUMENTS

1. Follow `CLAUDE.md` rules (neutral, no personal stories, no ebook content, every number sourced).
2. Find 1–3 official or university sources (Codex/FAO/WHO, EFSA, EU law, FDA/CFR, UK FSA, national agencies, extension services). Open them; copy only facts you saw. Add each figure + URL + today's date to `docs/content/verified-sources.md`.
3. Add a `dict(...)` to `TERMS` in `scripts/dictionary_data.py` (slug, term, family, short, what, why, changes, where, label, related, sources, episode=""). Link it from 1–3 related existing terms.
4. Add the same slug to `scripts/i18n/fr/dictionary.py` and `scripts/i18n/ar/dictionary.py` (same numbers, Western digits; `label` = words seen on local packs).
5. Add `<url><loc>https://zazakariakarfr13-coder.github.io/supermarket-decoder/dictionary/<slug>.html</loc></url>` to `sitemap.xml`.
6. Run `python scripts/make_dictionary.py pages`, `python scripts/make_search_index.py`, `python scripts/check_site.py`, `python -m pytest -q tests`.
7. Commit "Dictionary: add <term>" on a branch and report. Don't push to `main`.
