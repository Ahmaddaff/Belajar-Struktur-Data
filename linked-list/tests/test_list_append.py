"""Tes untuk list_append (Append Node)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from list_append import list_append


def test_list_append():
    assert list_append(None, 5).val == 5
