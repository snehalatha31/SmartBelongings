
import unittest

from ai_engine.chatbot import chatbot_response


class TestChatbot(unittest.TestCase):

    def setUp(self):
        # Existing test account ID
        self.user_id = 1

    def test_search_existing_item(self):
        response = chatbot_response(
            "Where did I keep my passport?",
            self.user_id
        )
        self.assertIn("passport", response.lower())

    def test_search_missing_item(self):
        response = chatbot_response(
            "Where is my unknownitem?",
            self.user_id
        )
        self.assertEqual(response, "Sorry! Item not found.")

    def test_add_guidance(self):
        response = chatbot_response(
            "Add my keys",
            self.user_id
        )
        self.assertIn("Add Item", response)

    def test_update_guidance(self):
        response = chatbot_response(
            "Move my charger",
            self.user_id
        )
        self.assertIn("Update Location", response)

    def test_unknown_message(self):
        response = chatbot_response(
            "Hello how are you",
            self.user_id
        )
        self.assertIn("help you", response.lower())


if __name__ == "__main__":
    unittest.main()
