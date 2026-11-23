"""Tes untuk list_reverse (Reverse Linked List)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from list_reverse import list_reverse


def test_list_reverse():
    assert list_reverse(None) is None
