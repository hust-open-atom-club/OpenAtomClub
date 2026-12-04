import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


class FeedMetadataTest(unittest.TestCase):
    def test_channel_metadata(self):
        feed = read("feed.xml")
        match = re.search(r'<atom:link href="([^"]*)" rel="self"', feed)
        self.assertIsNotNone(match, "atom:link self element not found")
        href = match.group(1)
        # site.url has no trailing slash, so the path must start with "/".
        self.assertTrue(
            "}}/feed.xml" in href,
            "self href must join site.url and /feed.xml, got: %r" % href,
        )

        config = read("_config.yml")
        match = re.search(r'^description\s*:\s*"([^"]*)"', config, re.M)
        self.assertIsNotNone(match, "site description not found in _config.yml")
        description = match.group(1)
        self.assertNotEqual(
            description,
            "An amazing website.",
            "site description is still the template placeholder: %r" % description,
        )
        self.assertRegex(
            description,
            r"[一-鿿]",
            "site description should be Chinese, got: %r" % description,
        )


if __name__ == "__main__":
    unittest.main()
