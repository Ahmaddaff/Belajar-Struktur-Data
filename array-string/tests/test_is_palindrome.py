"""Tes untuk is_palindrome (Valid Palindrome)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from is_palindrome import is_palindrome


def test_is_palindrome():
    assert is_palindrome('A man, a plan, a canal: Panama') == True
