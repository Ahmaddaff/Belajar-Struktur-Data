"""Tes untuk is_subset (Subset Check)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from is_subset import is_subset


def test_is_subset():
    assert is_subset([1,2],[1,2,3]) == True
