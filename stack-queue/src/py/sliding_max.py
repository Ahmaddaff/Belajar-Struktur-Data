"""Sliding Window Maximum — implementasi Python."""


def sliding_max(*args, **kwargs):
    from collections import deque
    nums, k = args
    q, out = deque(), []
    for i, v in enumerate(nums):
        while q and nums[q[-1]] <= v: q.pop()
        q.append(i)
        if q[0] <= i - k: q.popleft()
        if i >= k - 1: out.append(nums[q[0]])
    return out
