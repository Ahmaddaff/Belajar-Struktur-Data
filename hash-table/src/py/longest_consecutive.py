"""Longest Consecutive Sequence — implementasi Python."""


def longest_consecutive(*args, **kwargs):
    nums = set(args[0]); best = 0
    for x in nums:
        if x-1 not in nums:
            y = x
            while y in nums: y += 1
            best = max(best, y - x)
    return best
