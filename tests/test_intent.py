
import unittest

from ai_engine.intent_detection import detect_intent


class TestIntentDetection(unittest.TestCase):

    def test_search_intent(self):
        self.assertEqual(
            detect_intent("Where is my passport?"),
            "search_item"
        )

    def test_history_intent(self):
        self.assertEqual(
            detect_intent("Show my wallet history"),
            "view_history"
        )

    def test_update_intent(self):
        self.assertEqual(
            detect_intent("Move my charger"),
            "update_location"
        )

    def test_add_intent(self):
        self.assertEqual(
            detect_intent("Add my keys"),
            "add_item"
        )

    def test_delete_intent(self):
        self.assertEqual(
            detect_intent("Delete my wallet"),
            "delete_item"
        )

    def test_unknown_intent(self):
        self.assertEqual(
            detect_intent("Hello how are you"),
            "unknown"
        )


if __name__ == "__main__":
    unittest.main()
