
import streamlit as st

from database.db_connection import get_connection
from database.db_setup import create_database
from backend.auth import register_user, login_user
from frontend.chatbot_ui import show_chatbot


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartBelongings",
    page_icon="📦",
    layout="wide"
)


# ==========================================
# 2. DATABASE INITIALIZATION
# ==========================================

try:
    create_database()
except Exception as e:
    st.error("Database initialization failed.")
    st.error(str(e))
    st.stop()


# ==========================================
# 3. LOAD CUSTOM CSS
# ==========================================

try:
    with open("frontend/static/style.css", encoding="utf-8") as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )

except FileNotFoundError:
    st.warning("CSS file not found. Using default design.")


# ==========================================
# 4. AUTHENTICATION
# ==========================================

if "user_id" not in st.session_state:

    st.title("📦 SmartBelongings")
    st.subheader("Your Personal Belongings Finder")

    auth_option = st.radio(
        "Choose an option",
        ["Login", "Register"],
        horizontal=True
    )

    # --------------------------------------
    # LOGIN
    # --------------------------------------

    if auth_option == "Login":

        st.header("Login")

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            if not username.strip() or not password:
                st.warning("Please enter username and password.")

            else:

                try:
                    success, user, message = login_user(
                        username.strip(),
                        password
                    )

                    if success:

                        st.session_state.user_id = user["user_id"]
                        st.session_state.username = user["username"]

                        st.success(message)
                        st.rerun()

                    else:
                        st.error(message)

                except Exception as e:
                    st.error("Login failed. Please try again.")
                    st.error(str(e))

    # --------------------------------------
    # REGISTRATION
    # --------------------------------------

    else:

        st.header("Create New Account")

        new_username = st.text_input("Choose Username")

        email = st.text_input("Email Address")

        new_password = st.text_input(
            "Create Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Register"):

            if not new_username.strip() or not email.strip():
                st.warning("Please fill in all fields.")

            elif not new_password:
                st.warning("Please enter a password.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            else:

                try:
                    success, message = register_user(
                        new_username.strip(),
                        email.strip(),
                        new_password
                    )

                    if success:

                        st.success(message)
                        st.info("Please go to Login and sign in.")

                    else:
                        st.error(message)

                except Exception as e:
                    st.error("Registration failed.")
                    st.error(str(e))

    st.stop()


# ==========================================
# 5. GET LOGGED-IN USER
# ==========================================

user_id = st.session_state.user_id
username = st.session_state.username


# ==========================================
# 6. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("SmartBelongings")

st.sidebar.write(f"Welcome, {username}!")

if st.sidebar.button("Logout"):

    for key in list(st.session_state.keys()):
        del st.session_state[key]

    st.rerun()


menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Home",
        "Add Item",
        "Search Item",
        "Update Location",
        "Location History",
        "Chatbot"
    ]
)


# ==========================================
# 7. APPLICATION TITLE
# ==========================================

st.title("📦 SmartBelongings")

st.subheader("Your Personal Belongings Finder")

st.write(
    "Store your belongings and find them whenever you need."
)


# ==========================================
# 8. HOME DASHBOARD
# ==========================================

if menu == "Home":

    st.title("Welcome to SmartBelongings!")

    st.write(
        "Manage and find your personal belongings easily."
    )

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM items
            WHERE user_id = ?
        """, (user_id,))

        total_items = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM location_history
            JOIN items
            ON location_history.item_id = items.id
            WHERE items.user_id = ?
        """, (user_id,))

        total_updates = cursor.fetchone()[0]

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Belongings", total_items)

        with col2:
            st.metric("Location Updates", total_updates)

    except Exception as e:
        st.error("Unable to load dashboard.")
        st.error(str(e))

    finally:
        if conn is not None:
            conn.close()

    st.divider()

    st.subheader("What would you like to do?")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📦 Add Item\n\nStore a new belonging.")
        st.info("🔍 Search Item\n\nFind where you kept an item.")

    with col2:
        st.info("📍 Update Location\n\nChange an item's location.")
        st.info("🕒 Location History\n\nCheck previous locations.")


# ==========================================
# 9. ADD ITEM
# ==========================================

elif menu == "Add Item":

    st.header("Add New Item")

    name = st.text_input("Item Name")
    category = st.text_input("Category")
    location = st.text_input("Location")
    description = st.text_area("Description")

    if st.button("Add Item"):

        if not name.strip():
            st.warning("Please enter an item name.")

        elif not category.strip():
            st.warning("Please enter an item category.")

        elif not location.strip():
            st.warning("Please enter the item location.")

        else:

            conn = None

            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT id
                    FROM items
                    WHERE LOWER(TRIM(item_name)) = LOWER(TRIM(?))
                    AND user_id = ?
                """, (name.strip(), user_id))

                existing_item = cursor.fetchone()

                if existing_item:
                    st.warning("This item already exists!")

                else:

                    cursor.execute("""
                        INSERT INTO items
                        (item_name, category, location, description, user_id)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        name.strip(),
                        category.strip(),
                        location.strip(),
                        description.strip(),
                        user_id
                    ))

                    conn.commit()

                    st.success(
                        f"{name.strip()} added successfully!"
                    )

            except Exception as e:

                if conn is not None:
                    conn.rollback()

                st.error("Something went wrong while adding the item.")
                st.error(str(e))

            finally:
                if conn is not None:
                    conn.close()


# ==========================================
# 10. SEARCH ITEM
# ==========================================

elif menu == "Search Item":

    st.header("Find Your Belongings")

    name = st.text_input("Enter item name")

    if st.button("Search"):

        if not name.strip():
            st.warning("Please enter an item name.")

        else:

            conn = None

            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT item_name, category, location, description
                    FROM items
                    WHERE LOWER(item_name) = LOWER(?)
                    AND user_id = ?
                """, (name.strip(), user_id))

                result = cursor.fetchone()

                if result:

                    st.success("Item Found!")

                    st.write("**Item:**", result[0])
                    st.write("**Category:**", result[1])
                    st.write("**Location:**", result[2])
                    st.write("**Description:**", result[3])

                else:
                    st.error("Item not found!")

            except Exception as e:
                st.error("Unable to search item.")
                st.error(str(e))

            finally:
                if conn is not None:
                    conn.close()


# ==========================================
# 11. UPDATE LOCATION
# ==========================================

elif menu == "Update Location":

    st.header("Update Item Location")

    name = st.text_input("Item Name")
    new_location = st.text_input("New Location")

    if st.button("Update Location"):

        if not name.strip():
            st.warning("Please enter an item name.")

        elif not new_location.strip():
            st.warning("Please enter a new location.")

        else:

            conn = None

            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT id, location
                    FROM items
                    WHERE LOWER(item_name) = LOWER(?)
                    AND user_id = ?
                """, (name.strip(), user_id))

                result = cursor.fetchone()

                if result:

                    item_id, old_location = result

                    if old_location.strip().lower() == new_location.strip().lower():

                        st.info("The item is already at this location.")

                    else:

                        cursor.execute("""
                            UPDATE items
                            SET location = ?
                            WHERE id = ? AND user_id = ?
                        """, (
                            new_location.strip(),
                            item_id,
                            user_id
                        ))

                        cursor.execute("""
                            INSERT INTO location_history
                            (item_id, old_location, new_location)
                            VALUES (?, ?, ?)
                        """, (
                            item_id,
                            old_location,
                            new_location.strip()
                        ))

                        conn.commit()

                        st.success("Location updated successfully!")

                        st.write("Old Location:", old_location)
                        st.write("New Location:", new_location.strip())

                else:
                    st.error("Item not found!")

            except Exception as e:

                if conn is not None:
                    conn.rollback()

                st.error("Unable to update location.")
                st.error(str(e))

            finally:
                if conn is not None:
                    conn.close()


# ==========================================
# 12. LOCATION HISTORY
# ==========================================

elif menu == "Location History":

    st.header("Item Location History")

    name = st.text_input("Enter item name")

    if st.button("View History"):

        if not name.strip():
            st.warning("Please enter an item name.")

        else:

            conn = None

            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    SELECT location_history.old_location,
                           location_history.new_location,
                           location_history.updated_at
                    FROM location_history
                    JOIN items
                    ON location_history.item_id = items.id
                    WHERE LOWER(items.item_name) = LOWER(?)
                    AND items.user_id = ?
                    ORDER BY location_history.id
                """, (name.strip(), user_id))

                records = cursor.fetchall()

                if records:

                    for old, new, date in records:

                        st.write("Old Location:", old)
                        st.write("New Location:", new)
                        st.caption("Updated At: " + str(date))
                        st.divider()

                else:
                    st.info("No location history found.")

            except Exception as e:
                st.error("Unable to retrieve location history.")
                st.error(str(e))

            finally:
                if conn is not None:
                    conn.close()


# ==========================================
# 13. CHATBOT
# ==========================================

elif menu == "Chatbot":

    show_chatbot(user_id)
