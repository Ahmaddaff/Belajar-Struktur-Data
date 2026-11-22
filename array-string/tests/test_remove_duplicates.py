"""Tes untuk remove_duplicates (Remove Duplicates Sorted)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from remove_duplicates import remove_duplicates


def test_remove_duplicates():
    assert remove_duplicates([1,1,2]) == 2
