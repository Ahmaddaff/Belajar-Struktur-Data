"""Topological Sort (Kahn) — implementasi Python."""


def topo_sort(*args, **kwargs):
    from collections import deque
    g = args[0]
    indeg = {u: 0 for u in g}
    for u in g:
        for v in g[u]: indeg[v] = indeg.get(v, 0) + 1
    q = deque([u for u, d in indeg.items() if d == 0]); out = []
    while q:
        u = q.popleft(); out.append(u)
        for v in g.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return out
