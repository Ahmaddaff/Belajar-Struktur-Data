"""Cek Array Terurut — implementasi Python."""


def is_sorted(*args, **kwargs):
    arr = args[0]
    return all(arr[i] <= arr[i+1] for i in range(len(arr)-1))
