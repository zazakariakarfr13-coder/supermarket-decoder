import copy
import html
import re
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


    def test_every_term_has_episode_field(self):
        for t in TERMS:
            self.assertIn("episode", t, t["slug"])
            self.assertTrue(t["episode"] == "" or t["episode"].startswith("https://"), t["slug"])

    def test_numbers_are_in_verified_sources(self):
        # Rule 4: every number must come from a verified source. Simple check: each number token in the
        # explanatory text appears in docs/content/verified-sources.md.
        verified = (ROOT / "docs/content/verified-sources.md").read_text(encoding="utf-8")
        num = re.compile(r"(?<![A-Za-z\d.,])\d+(?:[.,]\d+)?")  # E-codes like E471 are names, not figures
        found = set(num.findall(verified))
        for t in TERMS:
            for f in ("short", "what", "why", "changes"):
                for n in num.findall(t[f]):
                    self.assertIn(n, found, f"{t['slug']}.{f}: {n}")
            for item in t["where"]:
                for n in num.findall(item):
                    self.assertIn(n, found, f"{t['slug']}.where: {n}")

    def test_no_personal_voice_in_lists(self):
        for t in TERMS:
            text = " ".join(t["where"] + t["label"]).lower()
            for word in (" i ", " my ", " internship"):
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

    def test_seen_in_factory_only_with_episode(self):
        t = dict(BY_SLUG["uht"])
        self.assertNotIn('class="seen"', md.term_page(t, "en"))
        t["episode"] = "https://www.instagram.com/reel/example/"
        html = md.term_page(t, "en")
        self.assertIn('class="seen"', html)
        self.assertIn(md.UI["en"]["seen_h"], html)
        self.assertIn('href="https://www.instagram.com/reel/example/" target="_blank" rel="noopener"', html)
        items = md.localized("ar", mirror())
        ar = dict(items[0], episode="https://www.instagram.com/reel/example/")
        self.assertIn(md.UI["ar"]["seen_h"], md.term_page(ar, "ar", {i["slug"]: i for i in items}))

    def test_episode_must_be_https(self):
        bad = dict(BY_SLUG["uht"], episode="http://example.com/x")
        with self.assertRaisesRegex(ValueError, "uht.episode"):
            md.check_term(bad)

    def test_meta_descriptions_fit(self):
        for lang in ("en", "fr", "ar"):
            items = md.localized(lang)
            by = {t["slug"]: t for t in items}
            pages = [md.term_page(t, lang, by) for t in items] + [md.index_page(lang, items)]
            for page in pages:
                desc = html.unescape(re.search(r'name="description" content="([^"]*)"', page).group(1))
                self.assertTrue(110 <= len(desc) <= 165, f"{lang}: {len(desc)} {desc}")

    def test_js_only_blocks_hidden_without_js(self):
        page = md.index_page("en")
        self.assertIn('id="tod" hidden', page)
        self.assertIn('id="dt-tools" hidden', page)
        self.assertNotIn('class="dt sd-reveal" hidden', page)
        self.assertEqual(page.count('class="dt sd-reveal"'), len(TERMS))
        # page CSS sets display:flex on these, which beats the hidden attribute unless a [hidden] rule exists
        for sel in (".tod[hidden]", ".dt-tools[hidden]"):
            self.assertRegex(md.STYLE, re.escape(sel) + r"[^{]*\{display:none\}")

    def test_heat_chart_sources_on_every_page_with_the_chart(self):
        # Rule 4: the chart's numbers need their sources on the same page, the index included.
        from dictionary_data import CHART_SOURCES
        pages = [md.term_page(t, "en") for t in TERMS if t["family"] == "heat"] + [md.index_page("en")]
        for page in pages:
            self.assertIn('class="heat"', page)
            for _, url in CHART_SOURCES:
                self.assertIn(f'href="{url}"', page)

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

    def test_arabic_uses_western_digits(self):
        # CLAUDE.md rule 5: Arabic pages write numbers with Western digits (0-9), not ٠-٩ or ۰-۹.
        from i18n.ar.dictionary import TR
        for slug, fields in TR.items():
            for f, v in fields.items():
                text = " ".join(v) if isinstance(v, list) else v
                self.assertIsNone(re.search(r"[\u0660-\u0669\u06f0-\u06f9]", text), f"{slug}.{f}")
        for v in md.UI["ar"].values():
            self.assertIsNone(re.search(r"[\u0660-\u0669\u06f0-\u06f9]", str(v)))

    def test_arabic_degree_sign_has_direction_mark(self):
        # A bare "°" at the start of a run flips to the wrong side in RTL ("(Bx°)"); a left-to-right mark fixes it.
        from i18n.ar.dictionary import TR
        for slug, fields in TR.items():
            for v in (fields["term"], *fields["label"]):
                self.assertFalse(v.startswith("°") or "(°" in v, f"{slug}: {v}")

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
