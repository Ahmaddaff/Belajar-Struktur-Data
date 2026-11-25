"""First Unique Character — implementasi Python."""


def first_unique(*args, **kwargs):
    from collections import Counter
    s = args[0]; c = Counter(s)
    for i, ch in enumerate(s):
        if c[ch] == 1: return i
    return -1
