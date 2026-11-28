"""Quick Sort — implementasi Python."""


def quick_sort(*args, **kwargs):
    arr = list(args[0])
    if len(arr) <= 1: return arr
    p = arr[len(arr)//2]
    left = [x for x in arr if x < p]
    mid = [x for x in arr if x == p]
    right = [x for x in arr if x > p]
    return quick_sort(left) + mid + quick_sort(right)
