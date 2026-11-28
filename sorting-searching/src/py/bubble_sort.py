"""Bubble Sort — implementasi Python."""


def bubble_sort(*args, **kwargs):
    arr = list(args[0])
    n = len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
