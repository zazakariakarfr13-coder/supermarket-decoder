import copy
import datetime
import html
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import additives_data  # noqa: E402
import dictionary_data  # noqa: E402
import howitsmade_data  # noqa: E402
import i18n_pages  # noqa: E402
import make_weekly as mw  # noqa: E402
from weekly_data import BY_SLUG, WEEKS  # noqa: E402

PAGES = {"dictionary": dictionary_data.BY_SLUG, "additives": additives_data.BY_SLUG, "how-its-made": howitsmade_data.BY_SLUG}
NUM = re.compile(r"(?<![A-Za-z\d.,])\d+(?:[.,]\d+)?")  # E471 etc. are names, not figures


def mirror():
    return {w["slug"]: dict(product=w["product"], summary=w["summary"], decode=[[label, text] for label, text, _ in w["decode"]])
            for w in copy.deepcopy(WEEKS)}


class WeeklyDataTests(unittest.TestCase):
    def test_approved_queue_of_eight_mondays(self):
        self.assertEqual([w["slug"] for w in WEEKS], ["uht-milk", "orange-juice", "sliced-bread", "bagged-salad",
                                                      "canned-chickpeas", "sliced-ham", "chocolate-milk", "diet-cola"])
        days = [datetime.date.fromisoformat(w["start"]) for w in WEEKS]
        self.assertTrue(all(d.weekday() == 0 for d in days))
        self.assertTrue(all((b - a).days == 7 for a, b in zip(days, days[1:])))
        self.assertEqual(len(BY_SLUG), len(WEEKS))

    def test_decode_links_point_at_real_pages(self):
        for w in WEEKS:
            self.assertGreaterEqual(len(w["decode"]), 2, w["slug"])
            links = [link for _, _, link in w["decode"]] + ([w["see"]] if w["see"] else [])
            for link in links:
                section, slug = link.split("/")
                self.assertIn(slug, PAGES[section], f"{w['slug']} -> {link}")
                self.assertTrue((ROOT / f"{link}.html").exists(), link)
            self.assertTrue(w["reel"] == "" or w["reel"].startswith("https://"))

    def test_no_numbers_and_neutral(self):
        bad = (" i ", " my ", "toxic", "poison", "junk", "avoid", "dangerous", "unhealthy", "chemicals")
        for w in WEEKS:
            for text in [w["product"], w["summary"]] + [x for label, expl, _ in w["decode"] for x in (label, expl)]:
                self.assertEqual(NUM.findall(text), [], f"{w['slug']}: {text}")
                for word in bad:
                    self.assertNotIn(word, f" {text.lower()} ", w["slug"])


class WeeklyPageTests(unittest.TestCase):
    def test_english_output_and_json_match_committed_files(self):
        for lang in mw.available_langs():
            path = f"{mw.PREFIX[lang]}weekly/index.html"
            self.assertEqual(i18n_pages.Site().apply(mw.page(lang), path), (ROOT / path).read_text(encoding="utf-8"), lang)
            self.assertEqual(mw.menu_json(lang), (ROOT / mw.JSON_FILE[lang]).read_text(encoding="utf-8"), lang)

    def test_newest_first_with_dates_and_links(self):
        page = mw.page("en")
        order = [page.index(f'id="{w["slug"]}"') for w in WEEKS]
        self.assertEqual(order, sorted(order, reverse=True))
        self.assertIn('data-start="2026-12-14"', page)
        self.assertIn("14 December 2026", page)
        self.assertIn('href="../additives/e471.html"', page)
        self.assertIn('href="../how-its-made/milk.html"', page)
        self.assertIn('id="wk-now" hidden', page)  # filled in by nav.js; hidden without JS

    def test_menu_json(self):
        data = json.loads(mw.menu_json("fr"))
        self.assertEqual(data["label"], mw.UI["fr"]["now"])
        self.assertEqual(data["weeks"][0], {"s": "2026-12-14", "d": "14 décembre 2026", "t": "Lait longue conservation (UHT)",
                                            "u": "fr/weekly/#uht-milk", "i": "🥛"})
        self.assertEqual(data["weeks"][-1]["d"], "1er février 2027")
        self.assertIn('id="uht-milk-title"', mw.page("en"))  # fixed heading ids for the side-column links

    def test_french_and_arabic(self):
        fr = mw.page("fr", mw.localized("fr", mirror()))
        self.assertIn('<html lang="fr">', fr)
        self.assertIn("14 décembre 2026", fr)
        self.assertIn("utm_content=weekly-fr", fr)
        ar = mw.page("ar", mw.localized("ar", mirror()))
        self.assertIn('<html lang="ar" dir="rtl">', ar)
        self.assertIn("14 ديسمبر 2026", ar)

    def test_translation_guard(self):
        tr = mirror()
        tr["sliced-bread"]["decode"][0][0] = "Émulsifiant : E472"
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            mw.localized("fr", tr)
        tr = mirror()
        del tr["diet-cola"]["summary"]
        with self.assertRaisesRegex(ValueError, "diet-cola.summary"):
            mw.localized("ar", tr)
        tr = mirror()
        tr["uht-milk"]["decode"].pop()
        with self.assertRaisesRegex(ValueError, "uht-milk.decode"):
            mw.localized("fr", tr)

    def test_ui_tables_and_description(self):
        for lang in ("fr", "ar"):
            self.assertEqual(set(mw.UI["en"]), set(mw.UI[lang]), lang)
        for lang in mw.available_langs():
            desc = html.unescape(re.search(r'name="description" content="([^"]*)"', mw.page(lang)).group(1))
            self.assertTrue(110 <= len(desc) <= 165, f"{lang}: {len(desc)}")


if __name__ == "__main__":
    unittest.main()
