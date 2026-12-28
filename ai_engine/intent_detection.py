
import re
from ai_engine.nlp_processor import preprocess_text


def detect_intent(user_message):

    # Keep the original message for detecting intent
    original_message = user_message.lower()

    # Preprocess the message
    message = preprocess_text(user_message)

    # Search intent
    if re.search(r"\b(where|find|locate|search|lost|missing)\b", original_message):
        return "search_item"

    # History intent
    elif any(word in message.split() for word in ["history", "previous", "earlier"]):
        return "view_history"

    # Update location intent
    elif any(word in message.split() for word in ["move", "change", "update"]):
        return "update_location"

    # Add item intent
    elif any(word in message.split() for word in ["add", "store", "save"]):
        return "add_item"

    # Delete item intent
    elif any(word in message.split() for word in ["delete", "remove", "discard"]):
        return "delete_item"

    else:
        return "unknown"


if __name__ == "__main__":

    question = input("Enter your message: ")

    intent = detect_intent(question)

    print("Detected Intent:", intent)
