"""Tes untuk postorder (Traversal Postorder)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from postorder import postorder


def test_postorder():
    assert postorder(None) == []
