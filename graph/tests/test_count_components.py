"""Tes untuk count_components (Jumlah Komponen Terhubung)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from count_components import count_components


def test_count_components():
    assert count_components({0:[1],1:[0],2:[]}) == 2
