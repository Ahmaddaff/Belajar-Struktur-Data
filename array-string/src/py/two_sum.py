"""Two Sum — implementasi Python."""


def two_sum(*args, **kwargs):
    nums, target = args
    seen = {}
    for i, v in enumerate(nums):
        if target - v in seen:
            return [seen[target - v], i]
        seen[v] = i
    return []
