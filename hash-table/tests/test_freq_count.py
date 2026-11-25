"""Tes untuk freq_count (Frekuensi Kemunculan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from freq_count import freq_count


def test_freq_count():
    assert freq_count([1,2,2,3]) == {1:1,2:2,3:1}
