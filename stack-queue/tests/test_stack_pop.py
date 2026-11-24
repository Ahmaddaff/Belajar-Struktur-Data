"""Tes untuk stack_pop (Pop dari Stack)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from stack_pop import stack_pop


def test_stack_pop():
    assert stack_pop([1,2]) == 2
