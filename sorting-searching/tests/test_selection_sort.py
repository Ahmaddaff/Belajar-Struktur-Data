"""Tes untuk selection_sort (Selection Sort)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from selection_sort import selection_sort


def test_selection_sort():
    assert selection_sort([3,1,2]) == [1,2,3]
