"""Merge Sort — implementasi Python."""


def merge_sort(*args, **kwargs):
    arr = list(args[0])
    if len(arr) <= 1: return arr
    m = len(arr) // 2
    a, b = merge_sort(arr[:m]), merge_sort(arr[m:])
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]: out.append(a[i]); i += 1
        else: out.append(b[j]); j += 1
    return out + a[i:] + b[j:]
