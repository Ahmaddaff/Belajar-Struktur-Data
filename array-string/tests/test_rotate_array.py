"""Tes untuk rotate_array (Rotate Array)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from rotate_array import rotate_array


def test_rotate_array():
    assert rotate_array([1,2,3,4,5], 2) == [4,5,1,2,3]
