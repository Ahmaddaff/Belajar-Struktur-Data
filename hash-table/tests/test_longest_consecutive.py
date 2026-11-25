"""Tes untuk longest_consecutive (Longest Consecutive Sequence)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from longest_consecutive import longest_consecutive


def test_longest_consecutive():
    assert longest_consecutive([100,4,200,1,3,2]) == 4
