
from database.db_connection import get_connection
from ai_engine.nlp_processor import preprocess_text
from ai_engine.intent_detection import detect_intent


def item_matches(item_name, message):

    item_words = preprocess_text(item_name).split()
    message_words = set(message.split())

    return bool(item_words) and all(
        word in message_words for word in item_words
    )


def chatbot_response(user_message, user_id):

    message = preprocess_text(user_message)
    intent = detect_intent(user_message)

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # 1. Search Item
        if intent == "search_item":

            cursor.execute("""
                SELECT item_name, location
                FROM items
                WHERE user_id = ?
            """, (user_id,))

            items = cursor.fetchall()
            items.sort(key=lambda item: len(item[0]), reverse=True)

            for item_name, location in items:
                if item_matches(item_name, message):
                    return f"You kept your {item_name} at {location}."

            return "Sorry! Item not found."

        # 2. View History
        elif intent == "view_history":

            cursor.execute("""
                SELECT items.item_name,
                       location_history.old_location,
                       location_history.new_location,
                       location_history.updated_at
                FROM items
                JOIN location_history
                ON items.id = location_history.item_id
                WHERE items.user_id = ?
                ORDER BY location_history.id
            """, (user_id,))

            records = cursor.fetchall()

            for item_name, old_location, new_location, date in records:

                if item_matches(item_name, message):

                    item_history = [
                        record for record in records
                        if record[0] == item_name
                    ]

                    history_text = f"History of {item_name}:\n"

                    for record in item_history:
                        _, old, new, updated_at = record

                        history_text += (
                            f"\nOld Location: {old}"
                            f"\nNew Location: {new}"
                            f"\nUpdated At: {updated_at}\n"
                        )

                    return history_text

            return "No location history found."

        # 3. Add Item
        elif intent == "add_item":

            return "Please use the Add Item conversation to save your belonging."

        # 4. Update Location
        elif intent == "update_location":

            return "Please use the Update Location conversation."

        # 5. Delete Item
        elif intent == "delete_item":

            cursor.execute("""
                SELECT id, item_name
                FROM items
                WHERE user_id = ?
            """, (user_id,))

            items = cursor.fetchall()

            for item_id, item_name in items:

                if item_matches(item_name, message):

                    cursor.execute("""
                        DELETE FROM location_history
                        WHERE item_id = ?
                    """, (item_id,))

                    cursor.execute("""
                        DELETE FROM items
                        WHERE id = ? AND user_id = ?
                    """, (item_id, user_id))

                    conn.commit()

                    return f"{item_name} deleted successfully!"

            return "Sorry! Item not found."

        # 6. Unknown Intent
        else:

            return (
                "I can help you add, search, update, delete "
                "items and view location history."
            )

    except Exception as e:

        if conn is not None:
            conn.rollback()

        return f"Sorry! Something went wrong: {e}"

    finally:

        if conn is not None:
            conn.close()
