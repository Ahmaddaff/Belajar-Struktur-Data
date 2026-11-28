"""Tes untuk binary_search (Binary Search)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from binary_search import binary_search


def test_binary_search():
    assert binary_search([1,3,5,7], 5) == 2
