def reverse(s):
    return s[::-1]


def is_palindrome(s):
    normalized = s.lower().replace(" ", "")
    return normalized == normalized[::-1]


def title_case(s):
    return " ".join(word.capitalize() for word in s.split())
