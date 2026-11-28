"""Tes untuk merge_sort (Merge Sort)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from merge_sort import merge_sort


def test_merge_sort():
    assert merge_sort([3,1,2]) == [1,2,3]
