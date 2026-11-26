"""Tes untuk preorder (Traversal Preorder)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from preorder import preorder


def test_preorder():
    assert preorder(None) == []
