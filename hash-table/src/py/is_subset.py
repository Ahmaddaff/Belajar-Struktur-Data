"""Subset Check — implementasi Python."""


def is_subset(*args, **kwargs):
    from collections import Counter
    a, b = args
    ca, cb = Counter(a), Counter(b)
    return all(ca[k] <= cb[k] for k in ca)
