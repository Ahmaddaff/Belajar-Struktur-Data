"""Dequeue — implementasi Python."""


def queue_dequeue(*args, **kwargs):
    from collections import deque
    q = deque(args[0])
    return (q.popleft(), list(q)) if q else (None, [])
