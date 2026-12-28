
import unittest

from ai_engine.nlp_processor import preprocess_text


class TestNLP(unittest.TestCase):

    def test_lowercase(self):
        result = preprocess_text("HELLO PASSPORT")
        self.assertEqual(result, "hello passport")

    def test_stopword_removal(self):
        result = preprocess_text("Where did I keep my Passport?")
        self.assertEqual(result, "keep passport")

    def test_special_character_removal(self):
        result = preprocess_text("Hello! My wallet@123")
        self.assertEqual(result, "hello wallet123")

    def test_extra_spaces(self):
        result = preprocess_text("   find    my    charger   ")
        self.assertEqual(result, "find charger")


if __name__ == "__main__":
    unittest.main()
