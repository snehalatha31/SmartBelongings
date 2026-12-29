
import sqlite3
import hashlib
import secrets
import hmac

from database.db_connection import get_connection


# Secure password hashing
def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return salt.hex(), password_hash.hex()


# Verify password
def verify_password(password, salt, stored_hash):

    salt_bytes = bytes.fromhex(salt)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_bytes,
        600000
    )

    return hmac.compare_digest(
        password_hash.hex(),
        stored_hash
    )


# Register a new user
def register_user(username, email, password):

    # Remove unwanted spaces
    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return False, "All fields are required."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    salt, password_hash = hash_password(password)

    conn = get_connection()

    try:
        cursor = conn.cursor()

        # Check whether username already exists
        cursor.execute(
            "SELECT id FROM users WHERE LOWER(username) = LOWER(?)",
            (username,)
        )

        if cursor.fetchone():
            return False, "Username already exists. Please choose another."

        # Check whether email already exists
        cursor.execute(
            "SELECT id FROM users WHERE LOWER(email) = LOWER(?)",
            (email,)
        )

        if cursor.fetchone():
            return False, "Email already exists. Please use another email."

        # Check first registered user
        cursor.execute("SELECT COUNT(*) FROM users")
        is_first_user = cursor.fetchone()[0] == 0

        # Insert new user
        cursor.execute("""
            INSERT INTO users
            (username, email, password_salt, password_hash)
            VALUES (?, ?, ?, ?)
        """, (username, email, salt, password_hash))

        user_id = cursor.lastrowid

        # Assign existing belongings to first user
        if is_first_user:
            cursor.execute("""
                UPDATE items
                SET user_id = ?
                WHERE user_id IS NULL
            """, (user_id,))

        conn.commit()

        return True, "Registration successful!"

    except sqlite3.IntegrityError as e:

        conn.rollback()

        return False, f"Database constraint error: {e}"

    except Exception as e:

        conn.rollback()

        return False, f"Registration failed: {e}"

    finally:
        conn.close()


# Login an existing user
def login_user(username, password):

    username = username.strip()

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, username, password_salt, password_hash
            FROM users
            WHERE LOWER(username) = LOWER(?)
        """, (username,))

        user = cursor.fetchone()

        if user is None:
            return False, None, "Invalid username or password."

        user_id, stored_username, salt, stored_hash = user

        if verify_password(password, salt, stored_hash):

            return True, {
                "user_id": user_id,
                "username": stored_username
            }, "Login successful!"

        return False, None, "Invalid username or password."

    finally:
        conn.close()
