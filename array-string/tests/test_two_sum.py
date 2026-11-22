"""Tes untuk two_sum (Two Sum)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from two_sum import two_sum


def test_two_sum():
    assert two_sum([2,7,11,15], 9) == [0,1]
