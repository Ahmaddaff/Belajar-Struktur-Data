"""Range Sum Query (Prefix Sum) — implementasi Python."""


def prefix_sum(*args, **kwargs):
    nums, l, r = args
    pref = [0]
    for v in nums: pref.append(pref[-1] + v)
    return pref[r+1] - pref[l]
