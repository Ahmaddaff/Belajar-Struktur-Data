"""Tes untuk tree_count (Jumlah Node)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from tree_count import tree_count


def test_tree_count():
    assert tree_count(None) == 0
