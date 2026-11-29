import os
import tempfile
import unittest
from unittest.mock import patch

import database


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = os.path.join(self.temp_dir.name, "test.db")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_password_hash_is_salted_and_not_plain_text(self):
        first = database.hash_password("TestPassword123")
        second = database.hash_password("TestPassword123")
        self.assertNotEqual(first, second)
        self.assertNotIn("TestPassword123", first)
        self.assertTrue(database.verify_password("TestPassword123", first))
        self.assertFalse(database.verify_password("wrong-password", first))

    def test_create_and_authenticate_user(self):
        with patch.object(database, "DATABASE_PATH", self.database_path):
            database.init_db()
            self.assertTrue(database.create_user("student1", "Password123"))
            self.assertFalse(database.create_user("student1", "Password123"))
            self.assertTrue(database.authenticate_user("student1", "Password123"))
            self.assertFalse(database.authenticate_user("student1", "wrong"))


if __name__ == "__main__":
    unittest.main()
