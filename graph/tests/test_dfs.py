"""Tes untuk dfs (Depth-First Search)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from dfs import dfs


def test_dfs():
    assert dfs({0:[1,2],1:[2]}, 0) == [0,1,2]
