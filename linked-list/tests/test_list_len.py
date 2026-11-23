"""Tes untuk list_len (Panjang Linked List)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from list_len import list_len


def test_list_len():
    assert list_len(None) == 0
