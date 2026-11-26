"""Tes untuk inorder (Traversal Inorder)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from inorder import inorder


def test_inorder():
    assert inorder(None) == []
