"""Longest Substring Without Repeating — implementasi Python."""


def longest_unique(*args, **kwargs):
    s = args[0]
    last, start, best = {}, 0, 0
    for i, c in enumerate(s):
        if c in last: start = max(start, last[c] + 1)
        last[c] = i; best = max(best, i - start + 1)
    return best
