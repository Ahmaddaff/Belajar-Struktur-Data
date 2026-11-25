"""Group Anagrams — implementasi Python."""


def group_anagrams(*args, **kwargs):
    from collections import defaultdict
    g = defaultdict(list)
    for w in args[0]: g[''.join(sorted(w))].append(w)
    return sorted(map(sorted, g.values()))
