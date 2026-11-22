"""Merge Intervals — implementasi Python."""


def merge_intervals(*args, **kwargs):
    iv = sorted(args[0])
    out = []
    for s, e in iv:
        if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
        else: out.append([s, e])
    return out
