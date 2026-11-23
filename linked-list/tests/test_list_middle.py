"""Tes untuk list_middle (Middle Node (Fast & Slow))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from list_middle import list_middle


def test_list_middle():
    assert list_middle(None) is None
