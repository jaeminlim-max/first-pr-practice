import unittest

from string_utils import reverse, is_palindrome, title_case


class StringUtilsTest(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(reverse("abc"), "cba")

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))
        self.assertFalse(is_palindrome("hello"))


if __name__ == "__main__":
    unittest.main()
