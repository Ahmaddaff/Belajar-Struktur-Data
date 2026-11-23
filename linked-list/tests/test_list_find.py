"""Tes untuk list_find (Cari Nilai)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from list_find import list_find


def test_list_find():
    assert list_find(None, 3) == -1
