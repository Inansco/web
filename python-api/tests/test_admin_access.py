import os
import unittest
from types import SimpleNamespace

os.environ["SECRET_KEY"] = "test-only-secret-key-with-at-least-32-characters"
os.environ["DATABASE_URL"] = "sqlite://"

from fastapi import HTTPException
from main import get_admin_user


class AdminAuthorizationTests(unittest.TestCase):
    def test_customer_cannot_access_admin_booking_list(self):
        customer = SimpleNamespace(role="customer")
        with self.assertRaises(HTTPException) as context:
            get_admin_user(customer)
        self.assertEqual(context.exception.status_code, 403)

    def test_admin_can_access_admin_booking_list(self):
        administrator = SimpleNamespace(role="admin")
        self.assertIs(get_admin_user(administrator), administrator)


if __name__ == "__main__":
    unittest.main()
