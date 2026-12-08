import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import i18n_pages  # noqa: E402
import make_dictionary as md  # noqa: E402
from dictionary_data import BY_SLUG, FAMILIES, TERMS  # noqa: E402


def mirror():
    """English text copied as a stand-in translation (passes the number guard)."""
    return {t["slug"]: {k: copy.deepcopy(t[k]) for k in md.TEXT_FIELDS + md.FREE_FIELDS} for t in TERMS}


class DictionaryDataTests(unittest.TestCase):
    def test_terms_are_complete(self):
        self.assertGreaterEqual(len(TERMS), 20)
        for t in TERMS:
            for f in md.TEXT_FIELDS + md.FREE_FIELDS + ["slug", "family", "related", "sources"]:
                self.assertTrue(t.get(f), f"{t['slug']}.{f}")
            self.assertIn(t["family"], FAMILIES)
            self.assertNotIn(t["slug"], t["related"])
            for r in t["related"]:
                self.assertIn(r, BY_SLUG, f"{t['slug']} -> {r}")
            for name, url in t["sources"]:
                self.assertTrue(name and url.startswith("https://"), t["slug"])

    def test_every_family_has_terms(self):
        self.assertEqual({t["family"] for t in TERMS}, set(FAMILIES))

    def test_no_personal_voice(self):
        # The owner asked for neutral content: no first-person stories in the dictionary.
        for t in TERMS:
            text = " ".join([t["short"], t["what"], t["why"], t["changes"]]).lower()
            for word in (" i ", " i've ", " my ", " internship"):
                self.assertNotIn(word, f" {text} ", t["slug"])


class DictionaryPageTests(unittest.TestCase):
    def test_english_output_matches_committed_pages(self):
        site = i18n_pages.Site()
        for t in TERMS:
            path = f"dictionary/{t['slug']}.html"
            self.assertEqual(site.apply(md.term_page(t, "en"), path), (ROOT / path).read_text(encoding="utf-8"), path)
        self.assertEqual(site.apply(md.index_page("en"), "dictionary/index.html"),
                         (ROOT / "dictionary/index.html").read_text(encoding="utf-8"))

    def test_heat_chart_only_on_heat_terms(self):
        self.assertIn('class="heat"', md.term_page(BY_SLUG["uht"], "en"))
        self.assertNotIn('class="heat"', md.term_page(BY_SLUG["fermentation"], "en"))

    def test_french_paths_and_lang(self):
        items = md.localized("fr", mirror())
        html = md.term_page(items[0], "fr", {t["slug"]: t for t in items})
        self.assertIn('<html lang="fr">', html)
        self.assertIn('href="../../assets/site.css"', html)
        self.assertIn("utm_content=pasteurisation-fr", html)
        self.assertNotIn("How it works", html)

    def test_arabic_is_rtl(self):
        items = md.localized("ar", mirror())
        self.assertIn('<html lang="ar" dir="rtl">', md.term_page(items[0], "ar", {t["slug"]: t for t in items}))

    def test_number_change_fails(self):
        tr = mirror()
        tr["htst"]["what"] = tr["htst"]["what"].replace("72 °C", "75 °C")
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            md.localized("fr", tr)

    def test_missing_field_fails(self):
        tr = mirror()
        del tr["uht"]["why"]
        with self.assertRaisesRegex(ValueError, "uht.why"):
            md.localized("ar", tr)

    def test_ui_tables_complete(self):
        for lang in ("fr", "ar"):
            self.assertEqual(set(md.UI["en"]), set(md.UI[lang]), lang)


if __name__ == "__main__":
    unittest.main()
