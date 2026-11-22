"""Tes untuk max_subarray (Maximum Subarray (Kadane))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from max_subarray import max_subarray


def test_max_subarray():
    assert max_subarray([-2,1,-3,4,-1,2,1,-5,4]) == 6
