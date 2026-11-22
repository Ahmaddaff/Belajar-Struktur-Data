"""Valid Palindrome — implementasi Python."""


def is_palindrome(*args, **kwargs):
    import re
    s = re.sub(r'[^a-z0-9]', '', args[0].lower())
    return s == s[::-1]
