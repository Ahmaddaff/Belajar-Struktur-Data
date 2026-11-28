"""Tes untuk insertion_sort (Insertion Sort)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from insertion_sort import insertion_sort


def test_insertion_sort():
    assert insertion_sort([3,1,2]) == [1,2,3]
