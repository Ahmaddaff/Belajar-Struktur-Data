"""Tes untuk stack_push (Push ke Stack)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from stack_push import stack_push


def test_stack_push():
    assert stack_push([], 1) == [1]
