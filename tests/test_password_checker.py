import unittest

from password_checker import check_strength, estimated_entropy


class PasswordStrengthTests(unittest.TestCase):
    def test_empty_password(self):
        strength, suggestions = check_strength("")
        self.assertEqual(strength, "Not set")
        self.assertTrue(suggestions)

    def test_common_password_is_weak(self):
        strength, suggestions = check_strength("password")
        self.assertEqual(strength, "Weak")
        self.assertIn("Avoid common passwords.", suggestions)

    def test_short_password_is_weak(self):
        strength, _ = check_strength("Ab1!")
        self.assertEqual(strength, "Weak")

    def test_mixed_long_password_is_strong(self):
        strength, _ = check_strength("Secure#Password2026")
        self.assertIn(strength, {"Strong", "Very Strong"})

    def test_entropy_increases_with_password_length(self):
        short = estimated_entropy("Ab1!")
        long = estimated_entropy("Ab1!Cdef2345!")
        self.assertGreater(long, short)


if __name__ == "__main__":
    unittest.main()
