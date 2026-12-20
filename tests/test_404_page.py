import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Custom404PageTest(unittest.TestCase):
    def setUp(self):
        # Missing file reads as empty so each assertion reports its own failure.
        path = os.path.join(ROOT, "pages", "_pages", "404.md")
        self.page = ""
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                self.page = f.read()

    def test_outputs_to_404_html(self):
        match = re.search(r"^permalink:\s*(\S+)\s*$", self.page, re.M)
        self.assertIsNotNone(match, "permalink not found in 404 page")
        self.assertEqual(match.group(1), "/404.html")

    def test_uses_existing_layout(self):
        match = re.search(r"^layout:\s*(\S+)\s*$", self.page, re.M)
        self.assertIsNotNone(match, "layout not set in 404 page")
        layout = os.path.join(ROOT, "_layouts", match.group(1) + ".html")
        self.assertTrue(
            os.path.exists(layout),
            "404 page uses missing layout: %s" % match.group(1),
        )

    def test_links_to_home_news_and_wiki(self):
        for target in ("'/'", "'/news/'", "'/wiki/'"):
            self.assertIn(
                "{{ %s | relative_url }}" % target,
                self.page,
                "missing relative_url link to %s" % target,
            )


if __name__ == "__main__":
    unittest.main()
