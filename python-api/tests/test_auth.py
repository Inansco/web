import os
import unittest

os.environ["SECRET_KEY"] = "test-only-secret-key-with-at-least-32-characters"

from auth import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


class AuthenticationTests(unittest.TestCase):
    def test_password_hash_is_not_plain_text(self):
        hashed = hash_password("correct-horse-battery")
        self.assertNotEqual(hashed, "correct-horse-battery")
        self.assertTrue(verify_password("correct-horse-battery", hashed))

    def test_wrong_password_is_rejected(self):
        hashed = hash_password("correct-horse-battery")
        self.assertFalse(verify_password("wrong-password", hashed))

    def test_password_over_bcrypt_byte_limit_is_rejected(self):
        self.assertFalse(verify_password("é" * 37, hash_password("valid-password")))

    def test_access_token_round_trip(self):
        token = create_access_token(42)
        self.assertEqual(decode_access_token(token), 42)

    def test_invalid_token_is_rejected(self):
        self.assertIsNone(decode_access_token("not-a-valid-token"))


if __name__ == "__main__":
    unittest.main()
