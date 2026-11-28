"""Insertion Sort — implementasi Python."""


def insertion_sort(*args, **kwargs):
    arr = list(args[0])
    for i in range(1, len(arr)):
        key, j = arr[i], i - 1
        while j >= 0 and arr[j] > key: arr[j+1] = arr[j]; j -= 1
        arr[j+1] = key
    return arr
