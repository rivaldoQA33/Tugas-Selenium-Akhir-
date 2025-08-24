
import unittest

class AssertHelpers(unittest.TestCase):
    def assertTextContains(self, text, sub, msg=None):
        self.assertIn(sub.lower(), text.lower(),
                      msg or f"Expected '{sub}' in '{text}'")

    def assertUrlContains(self, driver, part, msg=None):
        self.assertIn(part, driver.current_url,
                      msg or f"Expected URL to contain '{part}', got '{driver.current_url}'")
