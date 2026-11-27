"""Jalur Terpendek (Bobot Sama) — implementasi Python."""


def shortest_path_bfs(*args, **kwargs):
    from collections import deque
    g, s, t = args
    dist = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for v in g.get(u, []):
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    return dist.get(t, -1)
