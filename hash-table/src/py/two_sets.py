"""Two Sets (Disjoint) — implementasi Python."""


def two_sets(*args, **kwargs):
    from collections import Counter
    arr = args[0]; seen = set()
    for x in arr:
        if x in seen: seen.remove(x)
        else: seen.add(x)
    return sorted(seen)
