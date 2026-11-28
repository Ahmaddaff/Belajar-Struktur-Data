"""Lower Bound — implementasi Python."""


def lower_bound(*args, **kwargs):
    arr, target = args
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target: lo = mid + 1
        else: hi = mid
    return lo
