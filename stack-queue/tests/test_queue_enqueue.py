"""Tes untuk queue_enqueue (Enqueue)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from queue_enqueue import queue_enqueue


def test_queue_enqueue():
    assert queue_enqueue([], 3) == [3]
