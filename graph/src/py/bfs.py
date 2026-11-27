"""Breadth-First Search — implementasi Python."""


def bfs(*args, **kwargs):
    from collections import deque
    g, start = args
    seen, order, q = {start}, [], deque([start])
    while q:
        u = q.popleft(); order.append(u)
        for v in g.get(u, []):
            if v not in seen: seen.add(v); q.append(v)
    return order
