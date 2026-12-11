"""The framework is sound, and the file the tool reads is built from it."""
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "bankability"))
MAX_TOPICS, MAX_CHECKS, MAX_UNCONDITIONAL = 100, 1200, 220  # of the base framework. The last is proposed, for the owner to confirm

try:
    import build
except ImportError:  # PyYAML is not installed
    build = None


@unittest.skipIf(build is None, "needs PyYAML")
class Framework(unittest.TestCase):
    def test_every_reference_points_at_something(self):
        self.assertEqual(build.problems(build.load()), [])

    def test_every_description_keeps_its_rule(self):
        self.assertEqual(build.description_problems(build.load()), [])  # a topic's: 40 to 70 words, no identifier, no fixed opening

    def test_the_built_file_is_current(self):
        with open(build.JSON_PATH, encoding="utf-8") as f:
            self.assertEqual(json.load(f), build.load(), "run: python3 bankability/build.py")

    def test_the_development_wiki_follows_the_list(self):
        fw = build.load()
        texts = build.wiki(fw)  # every page as the build leaves it: a page for each assessment topic, with what the framework holds on it
        self.assertEqual(build.wiki_problems(fw, texts), [])  # no page names a check that is gone, or links to a page that is not there
        for path, text in texts.items():
            with open(os.path.join(build.WIKI, path), encoding="utf-8") as f:
                self.assertEqual(f.read(), text, f"{path}: run python3 bankability/build.py")


class Limits(unittest.TestCase):
    def test_the_list_stays_within_its_limits(self):
        """The framework grows by conditional checks. A check is conditional when it has a `when` or its assessment topic has
        an `applies_when`. An institution's own checks and a deal's own checks are not in this file, and do not count."""
        with open(os.path.join(ROOT, "aissociate", "framework.json"), encoding="utf-8") as f:
            topics = json.load(f)["assessment_topics"]
        checks = [(ind, check) for ind in topics for check in ind["checks"]]
        self.assertLessEqual(len(topics), MAX_TOPICS)
        self.assertLessEqual(len(checks), MAX_CHECKS)
        self.assertLessEqual(sum("when" not in check and "applies_when" not in ind for ind, check in checks), MAX_UNCONDITIONAL)


if __name__ == "__main__":
    unittest.main()
