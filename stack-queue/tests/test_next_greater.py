"""Tes untuk next_greater (Next Greater Element)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from next_greater import next_greater


def test_next_greater():
    assert next_greater([4,5,2,25]) == [5,25,25,-1]
