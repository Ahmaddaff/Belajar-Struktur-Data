"""Tes untuk group_anagrams (Group Anagrams)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src' / 'py'))
from group_anagrams import group_anagrams


def test_group_anagrams():
    assert len(group_anagrams(['eat','tea','tan'])) == 2
