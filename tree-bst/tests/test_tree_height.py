"""Tes untuk tree_height (Tinggi Pohon)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from tree_height import tree_height


def test_tree_height():
    assert tree_height(None) == 0
