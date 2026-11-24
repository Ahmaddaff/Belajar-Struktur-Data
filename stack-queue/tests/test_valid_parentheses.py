"""Tes untuk valid_parentheses (Valid Parentheses)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from valid_parentheses import valid_parentheses


def test_valid_parentheses():
    assert valid_parentheses('()[]{}') == True
