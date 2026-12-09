import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dictionary_data import BY_SLUG as TERMS_BY_SLUG  # noqa: E402
from howitsmade_data import BY_SLUG, PROCESSES  # noqa: E402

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
                if NUM.search(s["text"]):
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
                for n in NUM.findall(s["text"]):
                    self.assertTrue(any(n in NUM.findall(r) for r in rows), f"{p['slug']}: {s['name']}: {n}")
            for f in TEXT_FIELDS:
                for n in NUM.findall(p[f]):
                    self.assertTrue(any(n in NUM.findall(r) for r in rows_for(all_urls)), f"{p['slug']}.{f}: {n}")

    def test_neutral_voice(self):
        bad = (" i ", " my ", " we ", "internship", "toxic", "poison", "junk", "chemicals", "avoid", "dangerous", "unhealthy")
        for p in PROCESSES:
            for where, text in texts(p):
                for w in bad:
                    self.assertNotIn(w, f" {text.lower()} ", f"{p['slug']}.{where}")


if __name__ == "__main__":
    unittest.main()
