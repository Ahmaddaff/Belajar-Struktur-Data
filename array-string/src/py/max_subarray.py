"""Maximum Subarray (Kadane) — implementasi Python."""


def max_subarray(*args, **kwargs):
    nums = args[0]
    if not nums: return 0
    best = cur = nums[0]
    for v in nums[1:]:
        cur = max(v, cur + v)
        best = max(best, cur)
    return best
