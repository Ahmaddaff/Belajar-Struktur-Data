"""Tes untuk has_cycle_undirected (Deteksi Siklus (Undirected))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from has_cycle_undirected import has_cycle_undirected


def test_has_cycle_undirected():
    assert has_cycle_undirected({0:[1],1:[0]}) == False
