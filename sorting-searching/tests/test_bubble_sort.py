"""Tes untuk bubble_sort (Bubble Sort)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from bubble_sort import bubble_sort


def test_bubble_sort():
    assert bubble_sort([3,1,2]) == [1,2,3]
