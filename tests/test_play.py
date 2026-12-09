import copy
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
import i18n_pages  # noqa: E402
import make_play as mp  # noqa: E402
from game_data import BY_SLUG, PLAY_START, ROUNDS  # noqa: E402

PAGES = {"dictionary": dictionary_data.BY_SLUG, "additives": additives_data.BY_SLUG}
NUM = re.compile(r"(?<![A-Za-z\d.,])\d+(?:[.,]\d+)?")  # E-codes such as E471 are names, not figures


def texts(r):
    for side in ("a", "b"):
        yield f"{side}.name", r[side]["name"]
        yield f"{side}.ingredients", r[side]["ingredients"]
    yield "why", r["why"]


def mirror():
    return {r["slug"]: dict(a=dict(r["a"]), b=dict(r["b"]), why=r["why"]) for r in copy.deepcopy(ROUNDS)}


class GameDataTests(unittest.TestCase):
    def test_at_least_thirty_rounds(self):
        self.assertGreaterEqual(len(ROUNDS), 30)
        self.assertEqual(len(BY_SLUG), len(ROUNDS))

    def test_answer_is_the_higher_nova_group(self):
        for r in ROUNDS:
            ga, gb = r["groups"]
            self.assertTrue(all(g in (1, 2, 3, 4) for g in (ga, gb)), r["slug"])
            self.assertNotEqual(ga, gb, r["slug"])
            self.assertEqual(r["answer"], "a" if ga > gb else "b", r["slug"])
            self.assertIn(f"group {max(ga, gb)}", r["why"], r["slug"])

    def test_answers_are_mixed(self):
        answers = [r["answer"] for r in ROUNDS]
        self.assertGreater(answers.count("a"), len(ROUNDS) // 3)
        self.assertGreater(answers.count("b"), len(ROUNDS) // 3)

    def test_links_point_at_real_pages(self):
        for r in ROUNDS:
            self.assertGreaterEqual(len(r["links"]), 1, r["slug"])
            for link in r["links"]:
                section, slug = link.split("/")
                self.assertIn(slug, PAGES[section], f"{r['slug']} -> {link}")

    def test_only_group_numbers_and_neutral(self):
        bad = (" i ", " my ", "toxic", "poison", "junk", "avoid", "dangerous", "unhealthy", "chemicals", " bad ", "healthy")
        for r in ROUNDS:
            for where, text in texts(r):
                self.assertTrue(set(NUM.findall(text)) <= {"1", "2", "3", "4"}, f"{r['slug']}.{where}: {text}")
                for word in bad:
                    self.assertNotIn(word, f" {text.lower()} ", f"{r['slug']}.{where}")

    def test_group_two_is_never_called_unprocessed(self):
        for r in ROUNDS:
            if 2 in r["groups"]:
                self.assertIn("culinary ingredient", r["why"], r["slug"])
                self.assertNotIn("unprocessed", r["why"].lower(), r["slug"])


class PlayPageTests(unittest.TestCase):
    def test_output_matches_committed_pages(self):
        for lang in mp.available_langs():
            path = f"{mp.PREFIX[lang]}play/index.html"
            self.assertEqual(i18n_pages.Site().apply(mp.page(lang), path), (ROOT / path).read_text(encoding="utf-8"), lang)

    def test_rounds_json_and_no_js_answers(self):
        page = mp.page("en")
        data = json.loads(re.search(r'<script type="application/json" id="pl-data">(.*?)</script>', page, re.S).group(1))
        self.assertEqual(data["start"], PLAY_START)
        self.assertEqual(len(data["rounds"]), len(ROUNDS))
        self.assertEqual(data["rounds"][0]["links"][0], {"t": "Lactic cultures (starter cultures)", "u": "../dictionary/lactic-cultures.html"})
        self.assertEqual(page.count("<details"), len(ROUNDS))  # readers without JS get every round as a quiz
        self.assertIn('id="pl-app" hidden', page)
        self.assertIn('src="../assets/play.js"', page)
        self.assertIn(mp.S_FAO_NOVA[1], page)  # the NOVA source is on the page

    def test_french_and_arabic(self):
        fr = mp.page("fr", mp.localized("fr", mirror()))
        self.assertIn('<html lang="fr">', fr)
        self.assertIn('src="../../assets/play.js"', fr)
        self.assertIn("utm_content=play-fr", fr)
        ar = mp.page("ar", mp.localized("ar", mirror()))
        self.assertIn('<html lang="ar" dir="rtl">', ar)

    def test_translation_guard(self):
        tr = mirror()
        tr["bread"]["a"]["ingredients"] = tr["bread"]["a"]["ingredients"].replace("E471", "E472")
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            mp.localized("fr", tr)
        tr = mirror()
        tr["oats"]["why"] = tr["oats"]["why"].replace("group 4", "group 3")
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            mp.localized("ar", tr)
        tr = mirror()
        del tr["salmon"]["b"]
        with self.assertRaisesRegex(ValueError, "salmon.b"):
            mp.localized("fr", tr)

    def test_ui_tables_and_description(self):
        for lang in ("fr", "ar"):
            self.assertEqual(set(mp.UI["en"]), set(mp.UI[lang]), lang)
        for lang in mp.available_langs():
            desc = html.unescape(re.search(r'name="description" content="([^"]*)"', mp.page(lang)).group(1))
            self.assertTrue(110 <= len(desc) <= 165, f"{lang}: {len(desc)}")



class VoteBlockTests(unittest.TestCase):
    """Plan Task 10: the vote block shows only when VOTE_FORM_URL is set, as a plain link (no third-party script)."""
    URL = "https://forms.example.org/decode-next"

    def test_hidden_without_a_form_url(self):
        import make_dictionary as md
        self.assertNotIn('class="vote"', mp.page("en", vote_url=""))
        self.assertNotIn('class="vote"', md.term_page(md.BY_SLUG["uht"], "en", vote_url=""))
        self.assertEqual(mp.vote_block("ar", ""), "")

    def test_shown_with_a_form_url_on_play_and_term_pages(self):
        import make_dictionary as md
        for html_ in (mp.page("en", vote_url=self.URL), md.term_page(md.BY_SLUG["uht"], "en", vote_url=self.URL)):
            self.assertIn('class="vote"', html_)
            self.assertIn(f'href="{self.URL}" target="_blank" rel="noopener"', html_)
            self.assertNotIn("<iframe", html_)
        fr = mp.vote_block("fr", self.URL)
        self.assertIn(mp.UI["fr"]["vote_h"], fr)

    def test_only_https_links(self):
        with self.assertRaisesRegex(ValueError, "VOTE_FORM_URL"):
            mp.check_vote_url("http://forms.example.org/x")
        mp.check_vote_url("")
        mp.check_vote_url(self.URL)


if __name__ == "__main__":
    unittest.main()
