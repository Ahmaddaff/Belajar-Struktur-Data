"""Tes untuk first_unique (First Unique Character)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from first_unique import first_unique


def test_first_unique():
    assert first_unique('leetcode') == 0
