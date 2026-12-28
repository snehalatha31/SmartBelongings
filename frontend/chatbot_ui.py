
import streamlit as st

from database.db_connection import get_connection
from ai_engine.chatbot import chatbot_response
from ai_engine.intent_detection import detect_intent


def show_chatbot(user_id):

    st.title("SmartBelongings Assistant")
    st.write("Your personal belongings finder!")

    # Separate chatbot session for each user
    messages_key = f"messages_{user_id}"
    pending_key = f"pending_action_{user_id}"
    step_key = f"step_{user_id}"
    data_key = f"item_data_{user_id}"

    if messages_key not in st.session_state:
        st.session_state[messages_key] = []

    if pending_key not in st.session_state:
        st.session_state[pending_key] = None

    if step_key not in st.session_state:
        st.session_state[step_key] = 0

    if data_key not in st.session_state:
        st.session_state[data_key] = {}

    messages = st.session_state[messages_key]

    # Display previous messages
    for message in messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_input = st.chat_input("Ask about your belongings...")

    if user_input:

        messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        response = ""

        # ADD ITEM CONVERSATION
        if st.session_state[pending_key] == "add":

            step = st.session_state[step_key]

            if step == 1:
                st.session_state[data_key]["item_name"] = user_input
                st.session_state[step_key] = 2
                response = "What is the category?"

            elif step == 2:
                st.session_state[data_key]["category"] = user_input
                st.session_state[step_key] = 3
                response = "Where did you keep it?"

            elif step == 3:
                st.session_state[data_key]["location"] = user_input
                st.session_state[step_key] = 4
                response = "Enter a description."

            elif step == 4:

                data = st.session_state[data_key]
                conn = get_connection()

                try:
                    cursor = conn.cursor()

                    cursor.execute("""
                        SELECT id FROM items
                        WHERE LOWER(TRIM(item_name)) = LOWER(TRIM(?))
                        AND user_id = ?
                    """, (data["item_name"], user_id))

                    existing_item = cursor.fetchone()

                    if existing_item:
                        response = "This item already exists in your belongings."

                    else:
                        cursor.execute("""
                            INSERT INTO items
                            (item_name, category, location, description, user_id)
                            VALUES (?, ?, ?, ?, ?)
                        """, (
                            data["item_name"],
                            data["category"],
                            data["location"],
                            user_input,
                            user_id
                        ))

                        conn.commit()
                        response = f"{data['item_name']} added successfully!"

                except Exception as e:
                    conn.rollback()
                    response = f"Unable to add item: {e}"

                finally:
                    conn.close()

                st.session_state[pending_key] = None
                st.session_state[step_key] = 0
                st.session_state[data_key] = {}

        # UPDATE LOCATION CONVERSATION
        elif st.session_state[pending_key] == "update":

            step = st.session_state[step_key]

            if step == 1:

                conn = get_connection()

                try:
                    cursor = conn.cursor()

                    cursor.execute("""
                        SELECT id, item_name, location
                        FROM items
                        WHERE LOWER(item_name) = LOWER(?)
                        AND user_id = ?
                    """, (user_input, user_id))

                    item = cursor.fetchone()

                finally:
                    conn.close()

                if item is None:
                    response = "Sorry! Item not found. Please try again."

                else:
                    st.session_state[data_key]["id"] = item[0]
                    st.session_state[data_key]["item_name"] = item[1]
                    st.session_state[data_key]["old_location"] = item[2]

                    st.session_state[step_key] = 2
                    response = "Where did you keep it now?"

            elif step == 2:

                if not user_input.strip():
                    response = "Please enter a valid location."

                else:
                    data = st.session_state[data_key]
                    conn = get_connection()

                    try:
                        cursor = conn.cursor()

                        cursor.execute("""
                            UPDATE items
                            SET location = ?
                            WHERE id = ? AND user_id = ?
                        """, (
                            user_input,
                            data["id"],
                            user_id
                        ))

                        if cursor.rowcount == 0:
                            response = "Item not found or access denied."

                        else:
                            cursor.execute("""
                                INSERT INTO location_history
                                (item_id, old_location, new_location)
                                VALUES (?, ?, ?)
                            """, (
                                data["id"],
                                data["old_location"],
                                user_input
                            ))

                            conn.commit()

                            response = (
                                f"{data['item_name']} location updated successfully!"
                            )

                    except Exception as e:
                        conn.rollback()
                        response = f"Unable to update location: {e}"

                    finally:
                        conn.close()

                    st.session_state[pending_key] = None
                    st.session_state[step_key] = 0
                    st.session_state[data_key] = {}

        # NEW USER QUESTION
        else:

            intent = detect_intent(user_input)

            if intent == "add_item":

                st.session_state[pending_key] = "add"
                st.session_state[step_key] = 1
                response = "What is the item name?"

            elif intent == "update_location":

                st.session_state[pending_key] = "update"
                st.session_state[step_key] = 1
                response = "Which item do you want to move?"

            else:
                response = chatbot_response(user_input, user_id)

        messages.append({
            "role": "assistant",
            "content": response
        })

        with st.chat_message("assistant"):
            st.write(response)
