"""Tes untuk bfs (Breadth-First Search)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from bfs import bfs


def test_bfs():
    assert bfs({0:[1,2],1:[2]}, 0) == [0,1,2]
