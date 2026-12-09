import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dictionary_data import BY_SLUG as TERMS_BY_SLUG  # noqa: E402
from howitsmade_data import BY_SLUG, PROCESSES, links  # noqa: E402

# E-codes like E471 are names, not figures; everything else that looks like a number must be verified.
NUM = re.compile(r"(?<![A-Za-z\d.,])\d+(?:[.,]\d+)?")
TEXT_FIELDS = ("short", "intro")


def texts(p):
    """Every sentence of English text on a process page, with where it comes from."""
    for f in TEXT_FIELDS:
        yield f, p[f]
    for i, s in enumerate(p["steps"]):
        yield f"steps[{i}].name", s["name"]
        yield f"steps[{i}].text", s["text"]
        if s.get("label"):
            yield f"steps[{i}].label", s["label"]
    for i, (label, _) in enumerate(p.get("variants", [])):
        yield f"variants[{i}]", label


class HowItsMadeDataTests(unittest.TestCase):
    def test_the_five_processes(self):
        self.assertEqual([p["slug"] for p in PROCESSES], ["milk", "butter", "yogurt", "wheat-flour", "instant-coffee"])
        self.assertEqual(len(BY_SLUG), len(PROCESSES))

    def test_fields_complete(self):
        for p in PROCESSES:
            for f in ("slug", "title", "product", "short", "intro", "steps", "sources"):
                self.assertTrue(p.get(f), f"{p['slug']}.{f}")
            self.assertIn("episode", p, p["slug"])
            self.assertTrue(p["episode"] == "" or p["episode"].startswith("https://"), p["slug"])

    def test_at_least_four_steps_each_with_name_and_text(self):
        for p in PROCESSES:
            self.assertGreaterEqual(len(p["steps"]), 4, p["slug"])
            for s in p["steps"]:
                self.assertTrue(s.get("name") and s.get("text"), p["slug"])
                self.assertIsInstance(s.get("terms", []), list)

    def test_step_terms_and_variants_exist_in_dictionary(self):
        for p in PROCESSES:
            for s in p["steps"]:
                for t in s.get("terms", []):
                    self.assertIn(t, TERMS_BY_SLUG, f"{p['slug']}: {s['name']} -> {t}")
            for _, slug in p.get("variants", []):
                self.assertIn(slug, TERMS_BY_SLUG, f"{p['slug']} variant -> {slug}")

    def test_sources_are_https_and_steps_point_at_them(self):
        for p in PROCESSES:
            for name, url in p["sources"]:
                self.assertTrue(name and url.startswith("https://"), p["slug"])
            for s in p["steps"]:
                i = s.get("numbers_source")
                if i is not None:
                    self.assertTrue(0 <= i < len(p["sources"]), f"{p['slug']}: {s['name']} numbers_source {i}")

    def test_numbers_are_verified_and_have_a_step_source(self):
        # Rule 4: every number is in docs/content/verified-sources.md, and a step that states a number
        # names which of the page's sources gives it (steps[].numbers_source, an index into sources).
        verified = set(NUM.findall((ROOT / "docs/content/verified-sources.md").read_text(encoding="utf-8")))
        for p in PROCESSES:
            for where, text in texts(p):
                for n in NUM.findall(text):
                    self.assertIn(n, verified, f"{p['slug']}.{where}: {n}")
            for s in p["steps"]:
                if NUM.search(s["text"] + s.get("label", "")):
                    self.assertIsNotNone(s.get("numbers_source"), f"{p['slug']}: step '{s['name']}' has a number but no numbers_source")

    def test_each_number_is_in_a_verified_row_for_its_own_source(self):
        # Stronger than "appears somewhere": a step's numbers must be on a verified-sources line that cites the
        # step's own source URL; intro/short numbers on a line that cites one of the process's sources.
        lines = (ROOT / "docs/content/verified-sources.md").read_text(encoding="utf-8").splitlines()

        def rows_for(urls):
            return [l for l in lines if any(u in l for u in urls)]

        for p in PROCESSES:
            all_urls = [u for _, u in p["sources"]]
            for s in p["steps"]:
                if s.get("numbers_source") is None:
                    continue
                rows = rows_for([p["sources"][s["numbers_source"]][1]])
                for n in NUM.findall(s["text"] + " " + s.get("label", "")):
                    self.assertTrue(any(n in NUM.findall(r) for r in rows), f"{p['slug']}: {s['name']}: {n}")
            for f in TEXT_FIELDS:
                for n in NUM.findall(p[f]):
                    self.assertTrue(any(n in NUM.findall(r) for r in rows_for(all_urls)), f"{p['slug']}.{f}: {n}")

    def test_detailed_enough(self):
        # Owner, 2026-12-09: the pages were "not detailed enough". Each process walks through every main step.
        for p in PROCESSES:
            self.assertGreaterEqual(len(p["steps"]), 8, p["slug"])
            self.assertTrue(any(s.get("label") for s in p["steps"]), f"{p['slug']}: no 'On the label' line")

    def test_hard_words_link_to_the_dictionary(self):
        for p in PROCESSES:
            self.assertTrue(set(links(p["intro"])) <= set(TERMS_BY_SLUG), p["slug"])
            for s in p["steps"]:
                for t in links(s["text"]) + links(s.get("label", "")):
                    self.assertIn(t, TERMS_BY_SLUG, f"{p['slug']}: {s['name']} -> {t}")
                self.assertEqual(s["terms"], list(dict.fromkeys(links(s["text"]) + links(s.get("label", "")))))
        # Words that are explained in the Dictionary must be linked wherever they appear in a step.
        watched = {"homogenis": "homogenisation", "pasteuris": "pasteurisation", "UHT": "uht", "churn": "churning",
                   "incubation": "incubation", "extraction rate": "extraction-rate", "separator": "centrifugal-separation",
                   "standardisation": "standardisation", "tempering": "tempering", "roller milling": "roller-milling",
                   "spray-drying": "spray-drying", "freeze-drying": "freeze-drying", "starter culture": "lactic-cultures",
                   "emulsion": "emulsification", "treatment agent": "flour-treatment-agents", "fermentation": "fermentation",
                   "lactometer": "lactometer", "phosphatase": "alkaline-phosphatase-test", "acidity": "titratable-acidity",
                   "CFU": "cfu", "moisture content": "moisture-content", "ash content": "ash-content"}
        for p in PROCESSES:
            for s in p["steps"]:
                for word, slug in watched.items():
                    if word.lower() in s["text"].lower():
                        self.assertIn(slug, s["terms"], f"{p['slug']}: '{s['name']}' mentions {word!r} without a link")

    def test_neutral_voice(self):
        bad = (" i ", " my ", " we ", "internship", "toxic", "poison", "junk", "chemicals", "avoid", "dangerous", "unhealthy")
        for p in PROCESSES:
            for where, text in texts(p):
                for w in bad:
                    self.assertNotIn(w, f" {text.lower()} ", f"{p['slug']}.{where}")


if __name__ == "__main__":
    unittest.main()


# ---------------- pages (plan Task 7) ----------------
import copy  # noqa: E402

import i18n_pages  # noqa: E402
import make_dictionary as md  # noqa: E402
import make_howitsmade as mh  # noqa: E402


def mirror():
    """English text copied as a stand-in translation (passes the number guard)."""
    return {p["slug"]: dict({f: p[f] for f in mh.TEXT_FIELDS},
                            steps=[dict(name=s["name"], text=s["text"], **({"label": s["label"]} if s.get("label") else {}))
                                   for s in p["steps"]],
                            variants=[label for label, _ in p.get("variants", [])])
            for p in copy.deepcopy(PROCESSES)}


class HowItsMadePageTests(unittest.TestCase):
    def test_english_output_matches_committed_pages(self):
        site = i18n_pages.Site()
        for p in PROCESSES:
            path = f"how-its-made/{p['slug']}.html"
            self.assertEqual(site.apply(mh.process_page(p, "en"), path), (ROOT / path).read_text(encoding="utf-8"), path)
        self.assertEqual(site.apply(mh.index_page("en"), "how-its-made/index.html"),
                         (ROOT / "how-its-made/index.html").read_text(encoding="utf-8"))

    def test_inline_dictionary_links_and_label_line(self):
        page = mh.process_page(BY_SLUG["milk"], "en")
        self.assertIn('<a class="dl" href="../dictionary/centrifugal-separation.html">separator</a>', page)
        self.assertIn('class="hm-label"', page)
        self.assertNotIn("](", page)  # no raw link markup left
        for p in PROCESSES:
            self.assertNotIn("](", mh._desc(p))

    def test_translation_must_keep_links(self):
        tr = mirror()
        tr["milk"]["steps"][3]["text"] = tr["milk"]["steps"][3]["text"].replace("(centrifugal-separation)", "(churning)")
        with self.assertRaisesRegex(ValueError, "Dictionary links differ"):
            mh.localized("fr", tr)

    def test_steps_are_an_ordered_list_with_term_chips(self):
        page = mh.process_page(BY_SLUG["milk"], "en")
        self.assertEqual(page.count('<li class="hm-step">'), len(BY_SLUG["milk"]["steps"]))
        self.assertIn('href="../dictionary/htst.html"', page)
        self.assertIn(f'>{md.BY_SLUG["htst"]["term"]}<', page)

    def test_sources_listed_on_every_page(self):
        for p in PROCESSES:
            page = mh.process_page(p, "en")
            for _, url in p["sources"]:
                self.assertIn(f'href="{url}"', page)

    def test_reel_block_only_with_episode(self):
        p = dict(BY_SLUG["butter"])
        self.assertNotIn('class="seen"', mh.process_page(p, "en"))
        p["episode"] = "https://www.instagram.com/reel/example/"
        page = mh.process_page(p, "en")
        self.assertIn('class="seen"', page)
        self.assertIn('href="https://www.instagram.com/reel/example/" target="_blank" rel="noopener"', page)

    def test_french_and_arabic_pages(self):
        fr = mh.localized("fr", mirror())
        page = mh.process_page(fr[0], "fr")
        self.assertIn('<html lang="fr">', page)
        self.assertIn('href="../../assets/site.css"', page)
        self.assertIn("utm_content=milk-fr", page)
        self.assertIn("utm_medium=howitsmade_page", page)
        ar = mh.localized("ar", mirror())
        self.assertIn('<html lang="ar" dir="rtl">', mh.process_page(ar[0], "ar"))

    def test_number_change_fails(self):
        tr = mirror()
        tr["milk"]["steps"][6]["text"] = tr["milk"]["steps"][6]["text"].replace("72 °C", "75 °C")
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            mh.localized("fr", tr)

    def test_missing_field_or_step_fails(self):
        tr = mirror()
        del tr["yogurt"]["intro"]
        with self.assertRaisesRegex(ValueError, "yogurt.intro"):
            mh.localized("ar", tr)
        tr = mirror()
        tr["butter"]["steps"].pop()
        with self.assertRaisesRegex(ValueError, "butter.steps"):
            mh.localized("fr", tr)

    def test_ui_tables_complete(self):
        for lang in ("fr", "ar"):
            self.assertEqual(set(mh.UI["en"]), set(mh.UI[lang]), lang)

    def test_meta_descriptions_fit(self):
        for lang in mh.available_langs():
            items = mh.localized(lang)
            for page in [mh.process_page(p, lang) for p in items] + [mh.index_page(lang, items)]:
                desc = __import__("html").unescape(re.search(r'name="description" content="([^"]*)"', page).group(1))
                self.assertTrue(110 <= len(desc) <= 165, f"{lang}: {len(desc)} {desc}")

    def test_dictionary_terms_show_appears_in(self):
        # Computed from steps[*].terms: UHT appears in milk; Brix appears in no process.
        uht = md.term_page(md.BY_SLUG["uht"], "en")
        self.assertIn('href="../how-its-made/milk.html"', uht)
        self.assertNotIn("how-its-made/", md.term_page(md.BY_SLUG["brix"], "en"))
        self.assertEqual(md.appears_in("uht", "en"), [("Milk", "../how-its-made/milk.html")])
