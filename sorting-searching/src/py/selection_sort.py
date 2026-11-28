"""Selection Sort — implementasi Python."""


def selection_sort(*args, **kwargs):
    arr = list(args[0])
    n = len(arr)
    for i in range(n):
        m = min(range(i, n), key=lambda k: arr[k])
        arr[i], arr[m] = arr[m], arr[i]
    return arr
