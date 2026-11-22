"""Rotate Array — implementasi Python."""


def rotate_array(*args, **kwargs):
    nums, k = args
    n = len(nums)
    if n == 0: return nums
    k %= n
    nums[:] = nums[-k:] + nums[:-k] if k else nums
    return nums
