"""Derajat Tiap Vertex — implementasi Python."""


def degree(*args, **kwargs):
    g = args[0]
    deg = {u: 0 for u in g}
    for u, adj in g.items():
        deg[u] += len(adj)
        for v in adj: deg[v] = deg.get(v, 0) + 1
    return deg
