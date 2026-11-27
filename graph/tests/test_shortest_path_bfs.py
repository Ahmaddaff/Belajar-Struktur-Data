"""Tes untuk shortest_path_bfs (Jalur Terpendek (Bobot Sama))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from shortest_path_bfs import shortest_path_bfs


def test_shortest_path_bfs():
    assert shortest_path_bfs({0:[1],1:[2]}, 0, 2) == 2
