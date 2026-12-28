
import unittest
import uuid

from backend.auth import (
    register_user,
    login_user,
    hash_password,
    verify_password
)

from database.db_connection import get_connection


class TestAuthentication(unittest.TestCase):

    def setUp(self):

        unique_id = uuid.uuid4().hex[:10]

        self.username = f"testuser_{unique_id}"
        self.email = f"{unique_id}@test.com"
        self.password = "TestPass@123"

    def tearDown(self):

        conn = get_connection()

        try:
            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM users
                WHERE username = ?
            """, (self.username,))

            conn.commit()

        finally:
            conn.close()

    def test_password_hashing(self):

        salt, password_hash = hash_password(self.password)

        result = verify_password(
            self.password,
            salt,
            password_hash
        )

        self.assertTrue(result)

    def test_wrong_password(self):

        salt, password_hash = hash_password(self.password)

        result = verify_password(
            "WrongPassword123",
            salt,
            password_hash
        )

        self.assertFalse(result)

    def test_user_registration(self):

        success, message = register_user(
            self.username,
            self.email,
            self.password
        )

        self.assertTrue(success)
        self.assertEqual(message, "Registration successful!")

    def test_duplicate_username(self):

        register_user(
            self.username,
            self.email,
            self.password
        )

        success, message = register_user(
            self.username,
            "another@test.com",
            self.password
        )

        self.assertFalse(success)
        self.assertIn("already exists", message)

    def test_duplicate_email(self):

        register_user(
            self.username,
            self.email,
            self.password
        )

        success, message = register_user(
            f"another_{self.username}",
            self.email,
            self.password
        )

        self.assertFalse(success)
        self.assertIn("already exists", message)

    def test_short_password(self):

        success, message = register_user(
            self.username,
            self.email,
            "123"
        )

        self.assertFalse(success)
        self.assertIn("at least 8 characters", message)

    def test_correct_login(self):

        register_user(
            self.username,
            self.email,
            self.password
        )

        success, user, message = login_user(
            self.username,
            self.password
        )

        self.assertTrue(success)
        self.assertEqual(user["username"], self.username)
        self.assertEqual(message, "Login successful!")

    def test_wrong_login_password(self):

        register_user(
            self.username,
            self.email,
            self.password
        )

        success, user, message = login_user(
            self.username,
            "WrongPassword123"
        )

        self.assertFalse(success)
        self.assertIsNone(user)
        self.assertEqual(message, "Invalid username or password.")

    def test_nonexistent_user_login(self):

        success, user, message = login_user(
            self.username,
            self.password
        )

        self.assertFalse(success)
        self.assertIsNone(user)


if __name__ == "__main__":
    unittest.main()
